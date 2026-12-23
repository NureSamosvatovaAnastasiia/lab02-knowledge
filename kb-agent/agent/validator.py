
from .errors import DecisionError

ALLOWED_ACTIONS: dict[str, set[str]] = {
    "search_knowledge": {"query"},
    "read_note": {"path"},
    "finish": {"answer"},
}
OPTIONAL_ARGS: dict[str, set[str]] = {"search_knowledge": {"tag"}}


def validate_decision(decision: dict) -> None:
    action = decision.get("action")
    if not isinstance(action, str) or action not in ALLOWED_ACTIONS:
        raise DecisionError(f"unknown action: {action!r}")

    arguments = decision.get("arguments")
    if not isinstance(arguments, dict):
        raise DecisionError("arguments must be a JSON object")

    required = ALLOWED_ACTIONS[action]
    missing = required - arguments.keys()
    if missing:
        raise DecisionError(f"missing arguments for {action}: {sorted(missing)}")

    extra = arguments.keys() - required - OPTIONAL_ARGS.get(action, set())
    if extra:
        raise DecisionError(f"unexpected arguments for {action}: {sorted(extra)}")

    for key in arguments:
        value = arguments[key]
        if not isinstance(value, str) or not value.strip():
            raise DecisionError(f"argument {key!r} must be a non-empty string")
