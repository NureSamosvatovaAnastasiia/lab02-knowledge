import json
import re
import sys

CITE_RE = re.compile(r"\[\[[^\]]+\]\]")
SOURCE_RE = re.compile(r'<(?:fragment|note) source="(\[\[[^\]]+\]\])"')


def check(answer: str, observations: list[str]) -> dict:
    allowed = {s for o in observations for s in SOURCE_RE.findall(o)}
    for o in observations:
        if o.startswith("<note "):
            title = SOURCE_RE.search(o)[1][2:-2]
            allowed |= {f"[[{title}#{h}]]" for h in re.findall(r"^#+\s+(.+?)\s*$", o, re.M)}
    cited = CITE_RE.findall(answer)
    invalid = [c for c in cited if c not in allowed]
    return {"cited": len(cited), "valid": len(cited) - len(invalid), "invalid": invalid,
            "grounded": bool(cited) and not invalid}


if __name__ == "__main__":
    for name in sys.argv[1:]:
        with open(name, encoding="utf-8") as file:
            data = json.load(file)
        print(name, json.dumps(check(data["answer"], data["observations"]), ensure_ascii=False))
