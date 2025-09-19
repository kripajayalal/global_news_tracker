# Global News Topic Tracker (Prototype)

## What it does
- Scrapes headlines from Google News (via `GoogleNews` package).
- Encodes and clusters recent articles into topics (sentence-transformers + HDBSCAN/KMeans).
- Summarizes each topic using either OpenAI (if `OPENAI_API_KEY` is provided) or HuggingFace summarization pipeline.
- Exposes a FastAPI backend and a Streamlit frontend.

## Setup (local)
1. Clone repo / create project dir.
2. Create a virtualenv:
   ```bash
   python -m venv .venv
   source .venv/bin/activate   # Windows: .venv\Scripts\activate
   pip install -r requirements.txt
