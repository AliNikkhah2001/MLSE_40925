# -*- coding: utf-8 -*-
"""Tiny helpers shared by the walkthrough content modules (wt_a/wt_b/wt_c)."""


def S(text: str, why: str = "") -> dict:
    """One derivation step plus its italic *why* aside."""
    return {"text": text, "why": why}


def PART(pid, title, question, asking, example, steps, corner, final) -> dict:
    return {
        "id": pid,
        "title": title,
        "question": question,
        "asking": asking,
        "example": example,
        "steps": steps,
        "corner": corner,
        "final": final,
    }
