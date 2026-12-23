import json
from pathlib import Path

from kb import config
from kb.tools import build_tools


def evaluate(store, cases, k: int, max_distance: float) -> dict:
    rows = []
    for case in cases:
        hits = store.search(case["query"], k)
        paths = list(dict.fromkeys(h["path"] for h in hits))  # ранг рахуємо за нотатками
        rank = next((i for i, p in enumerate(paths, 1) if p in case["expected"]), None)
        rows.append({"query": case["query"], "expected": case["expected"], "rank": rank,
                     "dist": hits[0]["distance"] if hits else None})
    inside = [r for r in rows if r["expected"]]
    return {
        "rows": rows,
        "hit": sum(r["rank"] is not None for r in inside) / len(inside),
        "mrr": sum(1 / r["rank"] for r in inside if r["rank"]) / len(inside),
        "false_accepts": sum(not r["expected"] and r["dist"] <= max_distance for r in rows),
    }


if __name__ == "__main__":
    cases = json.loads(Path("eval/retrieval_set.json").read_text(encoding="utf-8"))
    r = evaluate(build_tools().store, cases, config.TOP_K, config.MAX_DISTANCE)
    print("| Запит | Тип | Ранг | Найкраща відстань | Нижче порогу? |\n|---|---|---|---|---|")
    for row in r["rows"]:
        kind = "у базі" if row["expected"] else "поза базою"
        below = "так" if row["dist"] <= config.MAX_DISTANCE else "ні"
        print(f"| {row['query']} | {kind} | {row['rank'] or '—'} | {row['dist']:.3f} | {below} |")
    print(f"\nhit@{config.TOP_K} = {r['hit']:.2f}, MRR = {r['mrr']:.2f}, "
          f"out-of-scope accepted at {config.MAX_DISTANCE}: {r['false_accepts']}")
