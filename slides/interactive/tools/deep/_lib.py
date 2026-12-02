"""Shared helpers for MLSE deep-teaching decks."""

from __future__ import annotations

from typing import Any


def box(kind: str, title: str, body: str) -> str:
    return f'<aside class="box {kind}"><p class="box-title">{title}</p>{body}</aside>'


def p(text: str) -> str:
    return f"<p>{text}</p>"


def micro_quiz_host(
    intro: str,
    check: str,
    warmup: str,
    what_breaks: str,
    mindset: str,
) -> str:
    """SPML-style micro-quiz host prose (quiz JSON choices are separate)."""
    return (
        p(intro)
        + box("think", "Check yourself", f"<p>{check}</p>")
        + box("example", "Warm-up before you click", f"<p>{warmup}</p>")
        + box("watch", "What breaks if…", f"<p>{what_breaks}</p>")
        + box("practice", "Quiz mindset", f"<p>{mindset}</p>")
    )


def slide(
    title: str,
    html: str,
    sources: list[dict] | None = None,
    videos: list[dict] | None = None,
    quiz: list[dict] | None = None,
) -> dict[str, Any]:
    out: dict[str, Any] = {
        "title": title,
        "html": html,
        "sources": sources or [],
        "videos": videos or [],
    }
    if quiz is not None:
        out["quiz"] = quiz
    return out


def deck(deck_id: str, title: str, slides: list[dict]) -> dict[str, Any]:
    return {"id": deck_id, "title": title, "slides": slides}


# ── shared sources ─────────────────────────────────────────────────────────

L1 = {
    "label": "Lecture 1 · Introduction (PDF)",
    "href": "../01-Introduction.pdf",
    "kind": "local",
}
L2 = {
    "label": "Lecture 2 · ML system life cycle (PDF)",
    "href": "../02_ML_System_Development_Life_Cycle.pdf",
    "kind": "local",
}
SCULLEY = {
    "label": "Sculley et al. Hidden Technical Debt (NeurIPS 2015)",
    "href": "https://proceedings.neurips.cc/paper_files/paper/2015/file/86df7dcfd896fcaf2674f757a2463eba-Paper.pdf",
    "kind": "paper",
}
RULES = {
    "label": "Google Rules of ML",
    "href": "https://developers.google.com/machine-learning/guides/rules-of-ml",
    "kind": "paper",
}
HUYEN = {
    "label": "Chip Huyen — Designing Machine Learning Systems",
    "href": "https://www.oreilly.com/library/view/designing-machine-learning/9781098107956/",
    "kind": "paper",
}
CRISP = {
    "label": "CRISP-ML(Q) overview",
    "href": "https://ml-ops.org/content/crisp-ml",
    "kind": "paper",
}
MLOPS = {
    "label": "Google Cloud — MLOps CD/CT pipelines",
    "href": "https://cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning",
    "kind": "paper",
}
SRE_SLO = {
    "label": "Google SRE — Service Level Objectives",
    "href": "https://sre.google/sre-book/service-level-objectives/",
    "kind": "paper",
}
SRE_MON = {
    "label": "Google SRE — Monitoring Distributed Systems",
    "href": "https://sre.google/sre-book/monitoring-distributed-systems/",
    "kind": "paper",
}
SRE_CANARY = {
    "label": "Google SRE Workbook — Canarying Releases",
    "href": "https://sre.google/workbook/canarying-releases/",
    "kind": "paper",
}
SRE_REL = {
    "label": "Google SRE — Release Engineering",
    "href": "https://sre.google/sre-book/release-engineering/",
    "kind": "paper",
}
SRE_MLOPS = {
    "label": "Applying SRE principles to MLOps pipelines",
    "href": "https://cloud.google.com/blog/products/devops-sre/applying-sre-principles-to-your-mlops-pipelines",
    "kind": "paper",
}
ML_MON = {
    "label": "Google ML crash course — Production monitoring",
    "href": "https://developers.google.com/machine-learning/crash-course/production-ml-systems/monitoring",
    "kind": "paper",
}
BRIEF = {
    "label": "Brief Guide to Running ML in Production (Google)",
    "href": "https://research.google/pubs/a-brief-guide-to-running-ml-systems-in-production/",
    "kind": "paper",
}
KAPLAN = {
    "label": "Kaplan et al. Scaling Laws for Neural Language Models (2020)",
    "href": "https://arxiv.org/abs/2001.08361",
    "kind": "paper",
}
DETTMERS = {
    "label": "Dettmers et al. LLM.int8() (2022)",
    "href": "https://arxiv.org/abs/2208.07339",
    "kind": "paper",
}
COURSE_SITE = {
    "label": "Official MLSE course site",
    "href": "https://sut-ce-courses.github.io/mlse/",
    "kind": "paper",
}
INTERACTIVE_README = {
    "label": "MLSE interactive README",
    "href": "../README.md",
    "kind": "local",
}
DEEP_TEACH = {
    "label": "Deep teaching bar (Student Walkthrough)",
    "href": "../../../../_shared/student-walkthrough/DEEP_TEACHING.md",
    "kind": "local",
}
SRE_TOC = {
    "label": "Google SRE book — table of contents",
    "href": "https://sre.google/sre-book/table-of-contents/",
    "kind": "paper",
}
