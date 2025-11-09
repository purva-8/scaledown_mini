"""
pipeline_tools.py - A small multi-stage reasoning/refinement pipeline.
Uses model_compare.compare_models to generate + self-correct + summarize.
"""

from typing import Dict
from .model_compare import compare_models

# Map internal labels to actual OpenAI model names
MODEL_MAP = {
    "openai_gpt35": "gpt-3.5-turbo",
    "openai_gpt4": "gpt-4"
}

def refine_pipeline(prompt: str, model_label: str = "openai_gpt35") -> Dict[str, str]:
    """
    Run a 3-stage pipeline:
      1) Generate initial answer
      2) Self-critique and correct
      3) Summarize/compress final answer

    Args:
        prompt: input text prompt
        model_label: which model to use (openai_gpt35 or openai_gpt4)

    Returns:
        dict with keys: 'initial', 'corrected', 'summary'
    """
    model_name = MODEL_MAP.get(model_label, "gpt-3.5-turbo")

    # Stage 1: generate
    resp = compare_models(prompt, providers={model_label: model_name})
    initial = resp.get(model_label, "")

    # Stage 2: self-correct (ask model to critique its answer)
    critique_prompt = f"Please critique and fix any issues in the following answer. Answer:\n\n{initial}\n\nIf nothing to fix, write 'OK'."
    critique = compare_models(critique_prompt, providers={model_label: model_name}).get(model_label, "")

    # Stage 3: summarize/compress
    summary_prompt = f"Summarize the following final answer into 2-3 sentences:\n\n{critique}"
    summary = compare_models(summary_prompt, providers={model_label: model_name}).get(model_label, "")

    return {"initial": initial, "corrected": critique, "summary": summary}
