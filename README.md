# Financial Document Q&A Assistant — Prototype

This is a local prototype of a "Financial Document Q&A Assistant" built with Streamlit and a simple TF-IDF retrieval backend.
It **does not** use external LLM APIs. For a production-grade system, integrate embeddings + vector DB and a generative LLM for responses.

## What is included
- `app.py` — Streamlit application (web UI)
- `qa.py` — Document ingestion & TF-IDF retrieval logic
- `requirements.txt` — Python dependencies
- `README.md` — this file

## How it works
1. Upload PDF and Excel files via the sidebar.
2. The app extracts text (PyPDF2 for PDFs, pandas/openpyxl for Excel) and indexes passages with TF-IDF.
3. Ask natural-language questions — the app retrieves the most relevant passages and shows them as answers with source chunks.

## How to run locally (recommended)
1. Create and activate a Python virtual environment (Python 3.9+ recommended).
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run Streamlit:
   ```bash
   streamlit run app.py
   ```
4. Open the local URL shown in the terminal (usually http://localhost:8501).

## Notes & Next steps (suggestions for improvements)
- Replace TF-IDF with semantic embeddings (OpenAI/other) + vector DB (Weaviate, Pinecone, Milvus).
- Use an LLM to generate concise answers (and hallucination control) rather than returning raw passages.
- Add structured table extraction (for numeric queries) and numeric answer synthesis (e.g., "What is revenue in 2024?").
- Add authentication & storage for user uploads.

## Contact
This is a prototype. Tell me what you want improved (UI, numeric extraction, LLM integration, deployment), and I'll implement it.