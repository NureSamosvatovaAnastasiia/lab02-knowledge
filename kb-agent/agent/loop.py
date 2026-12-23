
import time
from collections.abc import Callable

from kb.tools import build_tools

from .errors import DecisionError, LLMError
from .reasoning import get_decision
from .state import AgentState
from .validator import validate_decision

MAX_STEPS = 8  # 3 пошуки + read_note + finish = 5, решта у запасі
MAX_LLM_CALLS = 10  # враховує також повторні виклики після збоїв API
MAX_RETRIES = 2 
RETRY_DELAY = 20.0 
MAX_OBSERVATION_CHARS = 6000

DecideFn = Callable[[str, list[str], int, int], dict]


def execute_action(decision: dict, state: AgentState, tools=None) -> str | None:
    action = decision["action"]
    args = decision["arguments"]
    if action == "search_knowledge":
        return (tools or build_tools()).search_knowledge(args["query"], args.get("tag", ""))
    if action == "read_note":
        return (tools or build_tools()).read_note(args["path"])
    if action == "finish":
        state.final_answer = args["answer"]
        state.finished = True
        state.stop_reason = "finish"
        return None
    raise DecisionError(f"no handler for action {action!r}")


def stop(state: AgentState, reason: str, message: str) -> None:
    state.finished = True
    state.stop_reason = reason
    state.final_answer = f"Агент зупинився: {message}"


def print_step(record: dict) -> None:
    print(f"\nSTEP {record['step']}")
    print(f"  ACTION:      {record['action']} {record['arguments'] or ''}")
    if record.get("decision_summary"):
        print(f"  DECISION:    {record['decision_summary']}")
    if record["observation"] is not None:
        text = record["observation"]
        print(f"  OBSERVATION: {text[:200]}... ({len(text)} chars)")


def run_agent(
    goal: str,
    decide: DecideFn = get_decision,
    max_steps: int = MAX_STEPS,
    max_llm_calls: int = MAX_LLM_CALLS,
    retry_delay: float = RETRY_DELAY,
    tools=None,
) -> AgentState:
    state = AgentState(goal=goal)

    while not state.finished:
        if state.step >= max_steps:
            stop(state, "max_steps", f"вичерпано ліміт кроків ({max_steps}).")
            break
        if state.llm_calls >= max_llm_calls:
            stop(state, "max_llm_calls", f"вичерпано ліміт викликів LLM ({max_llm_calls}).")
            break

        state.step += 1
        record: dict = {"step": state.step}
        decision: dict | None = None
        started = time.perf_counter()
        try:
            retries = 0
            while True:
                state.llm_calls += 1 
                try:
                    decision = decide(state.goal, state.observations, state.step, max_steps)
                    break
                except LLMError as exc:
                    if (
                        not exc.transient
                        or retries >= MAX_RETRIES
                        or state.llm_calls >= max_llm_calls
                    ):
                        raise
                    retries += 1
                    print(f"\n  {exc}; повтор через {retry_delay:.0f} с")
                    time.sleep(retry_delay)
            validate_decision(decision) 
            observation = execute_action(decision, state, tools)  # ACT
            record.update(
                action=decision["action"],
                arguments=decision["arguments"],
                decision_summary=decision.get("decision_summary", ""),
            )
        except DecisionError as exc:
            observation = f"ERROR: {exc}"
            record.update(
                action="rejected", arguments=None, decision_summary="", rejected=decision
            )
        except LLMError as exc:
            observation = f"ERROR: {exc}"
            record.update(action="llm_error", arguments=None, decision_summary="")
            stop(state, "llm_error", str(exc))

        except Exception as exc:  
            observation = f"ERROR: {type(exc).__name__}: {exc}"
            record.update(action="tool_error", arguments=None, decision_summary="")
            stop(state, "tool_error", str(exc))

        record["observation"] = observation
        record["seconds"] = round(time.perf_counter() - started, 2)
        state.trace.append(record)
        if observation is not None:
            state.observations.append(observation[:MAX_OBSERVATION_CHARS]) 
        print_step(record)

    return state
