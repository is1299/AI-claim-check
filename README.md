# ClaimCheck AI

## Local Hallucination Risk Analyzer for AI-Generated Text

ClaimCheck AI is a lightweight trustworthy AI application that analyzes AI-generated responses for potentially unreliable, hallucinated, or unverifiable claims using local large language models.

The project explores practical approaches for evaluating factual consistency, claim reliability, and uncertainty-aware AI responses without relying on external APIs.

---

## Demo

![ClaimCheck AI Demo](assets/screenshot_of_app.png)

---

## Overview

Large language models can generate highly confident but factually incorrect information. ClaimCheck AI investigates lightweight methods for identifying potentially hallucinated claims and encouraging safer, more cautious AI-generated responses.

The application allows users to:

- Paste AI-generated text
- Extract factual claims
- Estimate hallucination risk
- Identify potentially unreliable statements
- Generate safer rewritten responses

---

## Features

- Local inference using open-source LLMs
- Hallucination risk analysis
- Factual claim extraction
- Confidence-aware response rewriting
- Lightweight Streamlit interface
- Offline execution without paid APIs

---

## Example Workflow

```text
User Input
    ↓
Claim Extraction
    ↓
Hallucination Risk Analysis
    ↓
Risk Explanation
    ↓
Safer Rewrite Generation
```

---

## Example Analysis

### Input

```text
Paris is the capital of Germany and was founded in 2020.
```

---

### Extracted Claims

| Claim | Risk Level | Reason |
|---|---|---|
| Paris is the capital of Germany | High | Paris is the capital of France, not Germany |
| Paris was founded in 2020 | High | Paris has existed for centuries and was not founded in 2020 |

---

### Safer Rewrite

> Paris is the capital of France and has a long documented history dating back many centuries.

---

### Notes

This example demonstrates how the system identifies potentially unreliable factual claims and encourages uncertainty-aware rewriting.

---

## Why This Project Matters

As large language models become increasingly integrated into real-world systems, evaluating factual reliability and hallucination risk becomes critical.

This project explores practical trustworthy AI workflows focused on:

- Reliability assessment
- Factual consistency
- AI uncertainty awareness
- Safer language generation
- Human-AI verification workflows

---

## Tech Stack

- Python
- Streamlit
- Hugging Face Transformers
- PyTorch
- FLAN-T5
- Trustworthy AI / LLM Evaluation

---

## Models Used

- google/flan-t5-small
- google/flan-t5-base

---

## Project Structure

```text
claimcheck-ai/
│
├── app.py
├── README.md
├── requirements.txt
├── .gitignore
│
├── assets/
│   └── screenshot.png
│
└── src/
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/is1299/claimcheck-ai.git
cd claimcheck-ai
```

Create environment:

```bash
conda create -n claimcheck python=3.11
conda activate claimcheck
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Run the App

```bash
streamlit run app.py
```

---

## Future Work

- Retrieval-augmented verification (RAG)
- Wikipedia / Semantic Scholar evidence lookup
- Citation grounding
- Claim highlighting in generated text
- Confidence calibration analysis
- Multi-model hallucination comparison

---

## Known Limitations

- Lightweight local language models may still produce incorrect evaluations
- Hallucination detection remains an open research problem
- Risk estimates are heuristic and not guaranteed factual verification
- Smaller local models may generate inconsistent reasoning on complex claims

---

## Next Steps

- Integrate retrieval-augmented verification (RAG) for evidence-based claim validation
- Add Wikipedia and Semantic Scholar evidence retrieval
- Highlight unsupported claims directly within generated text
- Compare hallucination behavior across multiple open-source LLMs
- Add confidence calibration and uncertainty scoring
- Improve reasoning quality using larger instruction-tuned local models
- Build a real-time conversational verification assistant
- Add support for document and PDF-based claim verification

## License

This project is licensed under the MIT License.