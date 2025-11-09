"""
model_compare.py - Compare outputs from different AI models.
"""

import os
from typing import Dict, Optional

OPENAI_KEY = os.environ.get("OPENAI_API_KEY")

if OPENAI_KEY:
    import openai
    openai.api_key = OPENAI_KEY


def _call_openai_model(prompt: str, model: str = "gpt-3.5-turbo") -> str:
    """Call OpenAI model with a prompt and return response text."""
    resp = openai.ChatCompletion.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        max_tokens=256,
        temperature=0.2,
    )
    return resp["choices"][0]["message"]["content"].strip()


def _fallback_local(prompt: str, model_name: str = "gpt2") -> str:
    """Fallback using local Hugging Face model if OpenAI is unavailable."""
    try:
        from transformers import pipeline
    except Exception:
        return f"[fallback unavailable: missing transformers] for model {model_name}"

    gen = pipeline("text-generation", model=model_name, max_length=150)
    out = gen(prompt, do_sample=False)[0]["generated_text"]
    return out


def compare_models(prompt: str, providers: Optional[Dict[str, str]] = None) -> Dict[str, str]:
    """
    Compare multiple models' responses to the same prompt.

    Args:
        prompt: input text prompt
        providers: dict {label: model_name}, e.g. {"openai_gpt35": "gpt-3.5-turbo"}

    Returns:
        dict mapping label -> model response text
    """
    if not providers or not isinstance(providers, dict):
        providers = {"openai_gpt35": "gpt-3.5-turbo", "openai_gpt4": "gpt-4"}

    outputs = {}
    for label, model in providers.items():
        try:
            if OPENAI_KEY and model.startswith("gpt"):
                outputs[label] = _call_openai_model(prompt, model=model)
            else:
                outputs[label] = _fallback_local(prompt, model_name=model)
        except Exception as e:
            outputs[label] = f"[error calling {label}: {e}]"
    return outputs
