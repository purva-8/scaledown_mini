# 🧠 scaledown-mini

A lightweight, modular AI toolkit that demonstrates Python packaging, API design, and simple AI utility integrations.
Built as part of the **ScaleDown AI Toolkit** project challenge.

---

## 🚀 Overview

This package combines multiple AI-focused utilities into a single, installable, and well-structured Python library:

* **Code Compression Module** — Compresses or analyzes Python code snippets for efficient LLM context usage.
* **Audio Compression Module** — Wraps simple audio conversion/compression tools (for models like Whisper).
* **Reasoning Model Comparison Tool** — Compares responses from multiple reasoning models side-by-side.
* **Multi-Stage Pipeline Module** — Runs a 3-stage reasoning + self-correction + summarization flow.

Each module is designed to be simple, reusable, and easy to integrate into any AI workflow.

---

## 🛠️ Installation

Clone the repository and install locally:

```bash
git clone https://github.com/<yourusername>/scaledown-mini.git
cd scaledown-mini
python -m venv .venv
source .venv/bin/activate
pip install -U pip
pip install -r requirements.txt
pip install -e .
```

---

## 🧩 Package Structure

```
scaledown-mini/
│
├── README.md
├── requirements.txt
├── pyproject.toml
├── test_run.py
└── src/
    └── scaledown_mini/
        ├── __init__.py
        ├── code_tools.py
        ├── audio_tools.py
        ├── model_compare.py
        └── pipeline_tools.py
```

---

## 💡 Usage Examples

Below are examples for each of the four core modules.

---

### 1️⃣ Code Compression Module

```python
from scaledown_mini import code_tools

code = "def add(a,b):\n    return a+b"
compressed = code_tools.compress_code(code)
print(compressed)
```

---

### 2️⃣ Audio Compression Module

```python
from scaledown_mini import audio_tools

# Compress or convert an audio file
audio_tools.compress_audio("input.wav", "output.mp3", target_bitrate="64k")
```

---

### 3️⃣ Reasoning Model Comparison Tool

```python
from scaledown_mini import model_compare

# Compare outputs from two reasoning models
results = model_compare.compare_models("Explain recursion in Python")
print(results)
```

---

### 4️⃣ Multi-Stage Reasoning Pipeline

```python
from scaledown_mini import pipeline_tools

out = pipeline_tools.refine_pipeline("Write a short poem about AI")
print(out)
```

---

## 📦 Dependencies

The package relies on a few lightweight libraries:

```
pydub
openai
transformers
```

---

## 🧪 Running Tests

You can quickly verify the package setup using:

```bash
python test_run.py
```

Expected output (sample):

```
✅ Imports successful!
✅ All modules loaded successfully!
```

---


