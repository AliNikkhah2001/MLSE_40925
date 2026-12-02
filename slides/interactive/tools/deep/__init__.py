"""Deep-teaching deck builders for MLSE priority modules."""
from __future__ import annotations

PRIORITY_BUILDERS = {}

def _load():
    from . import (
        d00_session,
        d01a_why_systems,
        d01b_systems_design,
        d01c_genai_scale_cost,
        d01d_research_vs_production,
        d01e_code_data_efficiency,
        d02a_iterative_lifecycle,
        d02b_data_centric,
        d02c_mlops,
        d03_data_labeling_quality,
        d04_train_eval_monitor,
        d05_deploy_serve_feedback,
        d06_practice_further,
    )
    return {
        "00-session": d00_session.build,
        "01a-why-systems": d01a_why_systems.build,
        "01b-systems-design": d01b_systems_design.build,
        "01c-genai-scale-cost": d01c_genai_scale_cost.build,
        "01d-research-vs-production": d01d_research_vs_production.build,
        "01e-code-data-efficiency": d01e_code_data_efficiency.build,
        "02a-iterative-lifecycle": d02a_iterative_lifecycle.build,
        "02b-data-centric": d02b_data_centric.build,
        "02c-mlops": d02c_mlops.build,
        "03-data-labeling-quality": d03_data_labeling_quality.build,
        "04-train-eval-monitor": d04_train_eval_monitor.build,
        "05-deploy-serve-feedback": d05_deploy_serve_feedback.build,
        "06-practice-further": d06_practice_further.build,
    }

def get_builders():
    global PRIORITY_BUILDERS
    if not PRIORITY_BUILDERS:
        PRIORITY_BUILDERS = _load()
    return PRIORITY_BUILDERS
