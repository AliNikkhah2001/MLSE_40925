"""Ensure non-rich slides meet the ≥120 prose-word deep-teaching density bar.

Uses *unique* per-slide Master’s walkthrough expansions — never the old shared
BANK “Walking it slower” / “Why linger here” padding that failed walkthrough_voice.
"""

from __future__ import annotations

import re
from typing import Any

from ._unique_walkthroughs import UNIQUE_WALKTHROUGHS


def words(html: str) -> int:
    text = re.sub(r"<[^>]+>", " ", html)
    text = re.sub(r"\\\[.*?\\\]", " ", text, flags=re.S)
    text = re.sub(r"\\\(.*?\\\)", " ", text, flags=re.S)
    return len(re.findall(r"[A-Za-z]{2,}", text))


def is_rich(slide: dict[str, Any]) -> bool:
    body = slide.get("html", "")
    return (
        "playground" in body.lower()
        or "<svg" in body.lower()
        or 'figure class="media"' in body
        or bool(slide.get("quiz"))
    )


def ensure_density(deck: dict[str, Any]) -> dict[str, Any]:
    """Append unique walkthrough prose to short non-rich slides; never shared BANK."""
    deck_id = deck["id"]
    for slide in deck["slides"]:
        if is_rich(slide):
            continue
        if words(slide["html"]) >= 120:
            continue
        key = (deck_id, slide["title"])
        extra = UNIQUE_WALKTHROUGHS.get(key)
        if not extra:
            raise KeyError(
                f"Missing unique walkthrough for short slide {key!r} "
                f"(words={words(slide['html'])}). Add it to _unique_walkthroughs.py."
            )
        # Strip any legacy identical BANK asides if a rebuild re-reads old HTML.
        html = slide["html"]
        html = re.sub(
            r'<aside class="box think"><p class="box-title">Walking it slower</p>.*?</aside>',
            "",
            html,
            flags=re.S,
        )
        html = re.sub(
            r'<aside class="box intuition"><p class="box-title">Why linger here</p>.*?</aside>',
            "",
            html,
            flags=re.S,
        )
        slide["html"] = html + extra
        if words(slide["html"]) < 120:
            raise RuntimeError(
                f"Unique walkthrough for {key!r} still leaves slide under 120 words "
                f"(now {words(slide['html'])})."
            )
    return deck
