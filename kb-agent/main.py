import argparse
import json
import time
from datetime import datetime
from pathlib import Path

from agent.loop import run_agent
from agent.reasoning import USAGE
from baseline import oneshot, rag
from kb.tools import build_tools

parser = argparse.ArgumentParser()
parser.add_argument("question")
parser.add_argument("--mode", choices=["agent", "rag", "oneshot"], default="agent")
args = parser.parse_args()

tools = None if args.mode == "oneshot" else build_tools()
started = time.perf_counter()
observations, llm_calls, stop_reason, trace = [], 1, "single_call", []
if args.mode == "oneshot":
    answer = oneshot(args.question)
elif args.mode == "rag":
    answer, context = rag(args.question, tools)
    observations = [context]
else:
    state = run_agent(args.question, tools=tools)
    answer, observations, trace = state.final_answer, [r["observation"] for r in state.trace if r["observation"]], state.trace
    llm_calls, stop_reason = state.llm_calls, state.stop_reason

result = {
    "question": args.question, "mode": args.mode, "answer": answer,
    "observations": observations, "trace": trace, "llm_calls": llm_calls,
    "embedding_calls": tools.store.embedder.calls if tools else 0,
    "tokens": USAGE["total_tokens"], "stop_reason": stop_reason,
    "seconds": round(time.perf_counter() - started, 2),
}
Path("traces").mkdir(exist_ok=True)
path = Path("traces") / f"trace_{args.mode}_{datetime.now():%Y%m%d_%H%M%S}.json"
path.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"\nFINAL ANSWER: {answer}\n")
print(f"[{args.mode}] LLM calls: {llm_calls}, embedding calls: {result['embedding_calls']}, "
      f"tokens: {result['tokens']}, stop: {stop_reason}, time: {result['seconds']} s")
print(f"trace saved: {path}")
