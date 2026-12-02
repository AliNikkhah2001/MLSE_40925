#!/usr/bin/env python3
"""Build deep-teaching priority decks and patch catalog slide counts."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DECKS = ROOT / "decks"
CATALOG = ROOT / "catalog.json"
TOOLS = Path(__file__).resolve().parent

sys.path.insert(0, str(TOOLS))
from deep import get_builders  # noqa: E402
from deep._density import ensure_density, is_rich, words  # noqa: E402


def main() -> None:
    builders = get_builders()
    catalog = json.loads(CATALOG.read_text())
    id_to_count: dict[str, int] = {}
    stats = []

    for deck_id, builder in builders.items():
        d = ensure_density(builder())
        assert d["id"] == deck_id
        path = DECKS / f"{deck_id}.json"
        path.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        bodies = [s.get("html", "") for s in d["slides"]]
        w = words(" ".join(bodies))
        short_strict = [
            i + 1
            for i, s in enumerate(d["slides"])
            if words(s.get("html", "")) < 120 and not is_rich(s)
        ]
        n = len(d["slides"])
        id_to_count[deck_id] = n
        quiz_n = sum(len(s.get("quiz") or []) for s in d["slides"])
        row = {
            "id": deck_id,
            "slides": n,
            "words": w,
            "short_slides": short_strict,
            "quiz_items": quiz_n,
            "has_playground": any("playground" in s.get("html", "").lower() for s in d["slides"]),
            "has_svg": any("<svg" in s.get("html", "") for s in d["slides"]),
        }
        stats.append(row)
        print(
            f"wrote {path.name}: slides={n} words≈{w} quiz={quiz_n} "
            f"short={short_strict or '[]'} playground={row['has_playground']} svg={row['has_svg']}"
        )

    for module in catalog["modules"]:
        for deck in module["decks"]:
            if deck["id"] in id_to_count:
                deck["slides"] = id_to_count[deck["id"]]

    CATALOG.write_text(json.dumps(catalog, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"catalog patched → {CATALOG}")
    out = TOOLS / "deep" / "_last_stats.json"
    out.write_text(json.dumps(stats, indent=2) + "\n")
    print(f"stats → {out}")


if __name__ == "__main__":
    main()
