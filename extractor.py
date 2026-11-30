"""Extraction backend.

DEMO mode (default) returns the canned extraction from demo_data so the UI
runs with zero setup. LIVE mode shows exactly where a real OCR + vision-LLM
extractor plugs in behind the same function signature — the UI never changes.
"""
import os
import demo_data

DEMO_MODE = os.getenv("DEMO_MODE", "1") != "0"


def list_samples():
    return list(demo_data.SAMPLE_DOCS.keys())


def extract(doc_key: str) -> dict:
    """Return a structured extraction for a document.

    In DEMO mode: look up the pre-computed result.
    In LIVE mode: this is where you would
        1. run OCR (e.g. Tesseract / a cloud OCR) to get text + layout, and
        2. call a vision-capable LLM with the page image + a schema prompt,
        3. parse + validate the JSON it returns.
    The return shape is identical, so app.py is unchanged either way.
    """
    if DEMO_MODE:
        return demo_data.SAMPLE_DOCS[doc_key]

    # ---- LIVE mode sketch (requires OPENAI_API_KEY and a page image) ----
    # from openai import OpenAI
    # client = OpenAI()
    # text = run_ocr(page_image)              # your OCR step
    # resp = client.chat.completions.create(  # vision + schema extraction
    #     model="gpt-4o-mini",
    #     messages=[{"role": "user", "content": [
    #         {"type": "text", "text": EXTRACTION_PROMPT + text},
    #         {"type": "image_url", "image_url": {"url": page_image_data_url}},
    #     ]}],
    #     response_format={"type": "json_object"},
    # )
    # return validate(parse_json(resp.choices[0].message.content))
    raise RuntimeError("LIVE mode not configured. Set DEMO_MODE=1 or wire an OCR+LLM backend.")


def batch_rows():
    return demo_data.BATCH_ROWS


def pipeline_stages():
    return demo_data.PIPELINE_STAGES
