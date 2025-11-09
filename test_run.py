# test_run.py
# ✅ Quick test to make sure the package loads correctly

import os
from src.scaledown_mini import model_compare, code_tools, audio_tools, pipeline_tools

print("✅ Imports successful!")

# ---- Optional: simple example tests ----
try:
    result = model_compare.compare_models("openai:gpt-4o-mini", "local:distilbert-base-uncased")
    print("\nModel comparison result:\n", result)
except Exception as e:
    print("\n⚠️ Model comparison test skipped or failed:", e)

try:
    print("\nTesting code_tools...")
    snippet = "def add(a, b): return a + b"
    score = code_tools.analyze_code(snippet)
    print("Code analysis score:", score)
except Exception as e:
    print("⚠️ Code tools test skipped or failed:", e)

print("\n✅ All modules loaded successfully!")
