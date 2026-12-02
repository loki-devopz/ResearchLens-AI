# ResearchLens AI

Local-first research paper analyzer built with Python 3.11 and Streamlit. It extracts academic PDF text and metadata, stores papers in SQLite, provides basic NLP statistics and retrieves passages with source page references.

## Current working baseline
- Multiple PDF upload and validation with PyMuPDF
- Page-aware text extraction and PDF metadata
- SQLite paper library
- Text cleaning, chunking, keywords and document statistics
- TF-IDF cosine passage retrieval
- Evidence-first Q&A that displays source excerpts and page references
- Basic paper text comparison

## Windows PowerShell setup
```powershell
py -3.11 --version
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```
If activation is blocked: `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`, then activate again.

Open the local Streamlit URL, usually http://localhost:8501.

## Optional model dependencies
Install `pip install -r requirements-ml.txt` only when ready for sentence embeddings and ML extensions. Model weights download on first use; begin on CPU and check model-card licenses. `requirements-genai.txt` provides optional OpenAI/Transformers packages. External APIs must only receive papers with the user's informed consent.

## Tests
`pytest -q`

## Structure
```text
ResearchLens-AI/
├── app.py, requirements*.txt, README.md, .env.example
├── data/{raw,processed,sample_papers,datasets}/
├── models/{trained,pretrained}/
├── vector_store/ outputs/{reports,charts}/
├── src/{document_processing,data_processing,machine_learning,deep_learning,nlp,transformers,embeddings,retrieval,genai,comparison,evaluation,database,utils}/
└── tests/
```

## Honest limitations
The current search is a TF-IDF lexical baseline, not transformer semantic search. The Q&A mode is extractive and does not generate an LLM synthesis. No trained classifier is bundled because credible classification requires a representative labeled dataset and held-out evaluation. OCR for scanned PDFs, topic discovery, transformer summarization, NER and structured comparison are extension milestones. Do not report model metrics without evaluating an appropriate dataset.

## GitHub description
Local-first AI research paper analyzer with PDF extraction, NLP insights, searchable evidence passages and page-level references.

Topics: `research-paper-analysis`, `nlp`, `rag`, `streamlit`, `python`, `machine-learning`, `semantic-search`, `pdf-processing`.

## Resume description
Built a modular Streamlit research-paper analysis application with multi-PDF ingestion, page-aware extraction, SQLite persistence, NLP statistics and TF-IDF passage retrieval with evidence-linked question answering.

## Interview prompts
1. Why retain page metadata? To make retrieved evidence traceable to the source PDF.
2. TF-IDF vs transformer embeddings? TF-IDF uses term weighting; transformer embeddings encode contextual representations.
3. What is RAG? Retrieving relevant context before generating a response.
4. Why OCR? Scanned PDFs contain page images rather than selectable text.
5. Why evaluate retrieval? Fluent answers may still rely on irrelevant passages; Precision@K and Recall@K measure retrieval relevance.
