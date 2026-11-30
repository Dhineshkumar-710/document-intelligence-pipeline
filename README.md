# 📄 Document Intelligence Pipeline

Turn business documents — invoices, purchase orders, delivery challans — into
**validated, structured data** ready for an ERP or database. Classify each
document, extract fields with per-field **confidence**, run **business-rule
validation**, and route low-confidence items to human review instead of
straight-through processing.

Built as an Intelligent Document Processing (IDP) demo with a clean Streamlit
UI. It runs **fully offline in demo mode** (no API keys, no model downloads)
and swaps to a real OCR + vision-LLM backend behind the same interface.

![Extract](screenshots/01_extract.png)

---

## What it does

- **Classify** a document into a type (Tax Invoice, Purchase Order, Delivery Challan…)
- **Extract** the fields defined by that type's schema, each with a confidence score
- **Validate** against business rules (GSTIN format, tax maths reconciles, line totals sum, vendor in approved list…)
- **Export** a clean JSON payload for downstream systems
- **Batch** process a folder, with low-confidence documents routed to review

### The pipeline

![Pipeline](screenshots/02_pipeline.png)

```
Ingest → OCR → Classify → Extract → Validate → Export
```

Every stage is swappable: OCR can be Tesseract or a cloud OCR; extraction can be
a vision-LLM or a layout model; validation is your own business rules. The
orchestration and the per-type schemas stay the same.

### Batch run

![Batch](screenshots/03_batch.png)

---

## Run it

```bash
pip install -r requirements.txt
streamlit run app.py
```

Open http://localhost:8501. It starts in **demo mode** with canned extractions
for the sample documents.

### Going live

The extraction backend is isolated in [`extractor.py`](extractor.py). Demo mode
returns pre-computed results; live mode is where you wire a real pipeline:

1. **OCR** the page (Tesseract, or a cloud OCR) to get text + layout.
2. Call a **vision-capable LLM** with the page image and a schema prompt.
3. **Parse + validate** the JSON it returns.

```bash
export DEMO_MODE=0
export OPENAI_API_KEY=sk-...
streamlit run app.py
```

The UI never changes — only the backend behind `extract()`.

---

## Project layout

```
document-intelligence-pipeline/
├── app.py            # Streamlit UI (Extract / Pipeline / Batch)
├── extractor.py      # backend: demo lookup, or live OCR+LLM (same signature)
├── demo_data.py      # canned documents, extractions, validations
├── requirements.txt
├── .streamlit/
│   └── config.toml   # theme
└── screenshots/
```

## Why it matters

Most real-world business data arrives as documents, not clean API feeds.
A document-intelligence pipeline that classifies, extracts *with confidence*,
validates against real business rules, and knows when to ask a human is the
difference between a demo and something you can actually put in front of an
accounts or operations team.

---

*Part of an applied LLM / AI engineering portfolio. Demo data is illustrative.*
