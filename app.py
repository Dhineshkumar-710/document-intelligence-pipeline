"""Document Intelligence Pipeline — Streamlit demo.

Upload or pick a business document → classify it → extract structured
fields with confidence → validate against business rules → export JSON.

Runs fully offline in DEMO mode (canned extractions). Set DEMO_MODE=0 and
an OPENAI_API_KEY to wire a real OCR + vision-LLM backend behind the same UI.
"""
import os
import json
import streamlit as st
import extractor

st.set_page_config(
    page_title="Document Intelligence Pipeline",
    page_icon="📄",
    layout="wide",
)

DEMO = os.getenv("DEMO_MODE", "1") != "0"

# ---------------------------------------------------------------- styling
st.markdown(
    """
    <style>
      header[data-testid="stHeader"] {display:none;}
      .block-container {padding-top: 2rem; max-width: 1300px;}
      .hero {font-size: 2.0rem; font-weight: 800; letter-spacing:-.02em; margin-bottom:.1rem;}
      .hero span {color:#2563eb;}
      .sub {color:#64748b; font-size:1.02rem; margin-bottom:1.1rem;}
      .pill {display:inline-block; padding:.18rem .6rem; border-radius:999px;
             font-size:.72rem; font-weight:700; background:#eff6ff; color:#2563eb;}
      .docpaper {background:#fff; border:1px solid #e2e8f0; border-radius:12px;
             padding:1.4rem 1.6rem; box-shadow:0 1px 2px rgba(0,0,0,.04);}
      .docpaper .t {font-weight:800; font-size:1.2rem;}
      .docpaper .st {color:#94a3b8; font-size:.8rem; margin-bottom:.5rem;}
      .docpaper .h {font-weight:700; margin:.5rem 0 .3rem; text-transform:uppercase; font-size:.8rem; letter-spacing:.08em; color:#475569;}
      .docpaper .kv {font-family:ui-monospace,monospace; font-size:.86rem; color:#334155;}
      .docpaper .li {font-size:.84rem; color:#475569;}
      .docpaper .total {font-weight:800; font-size:1.0rem; margin-top:.5rem; border-top:1px dashed #cbd5e1; padding-top:.5rem;}
      .fieldrow {display:flex; align-items:center; gap:.6rem; padding:.35rem 0; border-bottom:1px solid #f1f5f9;}
      .fieldname {width:150px; color:#64748b; font-size:.82rem;}
      .fieldval {flex:1; font-weight:600; font-size:.9rem;}
      .bar {width:110px; height:7px; background:#e2e8f0; border-radius:5px; overflow:hidden;}
      .bar > i {display:block; height:100%;}
      .confnum {width:42px; text-align:right; font-size:.78rem; font-weight:700;}
      .stagecard {background:#f8fafc; border:1px solid #e2e8f0; border-radius:10px; padding:.7rem .9rem;}
      .stageno {display:inline-flex; width:22px; height:22px; border-radius:50%; background:#2563eb; color:#fff;
             align-items:center; justify-content:center; font-size:.72rem; font-weight:700; margin-right:.4rem;}
    </style>
    """,
    unsafe_allow_html=True,
)


def conf_color(c):
    if c >= 0.90:
        return "#16a34a"
    if c >= 0.80:
        return "#ca8a04"
    return "#dc2626"


# ---------------------------------------------------------------- header
mode_pill = "DEMO MODE · canned extractions" if DEMO else "LIVE · OCR + vision-LLM"
st.markdown('<div class="hero">Document Intelligence <span>Pipeline</span></div>', unsafe_allow_html=True)
st.markdown(
    f'<div class="sub">Turn invoices, POs and challans into validated structured data. '
    f'<span class="pill">{mode_pill}</span></div>',
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------- sidebar
with st.sidebar:
    st.markdown("### 📄 Document")
    doc_key = st.selectbox("Choose a sample", extractor.list_samples())
    st.file_uploader("…or upload your own", type=["pdf", "png", "jpg", "jpeg", "tif"],
                     help="In demo mode, pick a sample above. Uploading is enabled in live mode.")
    st.markdown("---")
    st.markdown("**Extraction schema**")
    st.caption("Fields are defined per document type. The classifier routes "
               "each document to the right schema before extraction.")
    st.markdown("---")
    st.caption("Backend: DEMO" if DEMO else "Backend: LIVE (OpenAI)")

result = extractor.extract(doc_key)

# ---------------------------------------------------------------- metrics
avg_conf = sum(f[2] for f in result["fields"]) / len(result["fields"])
passed = sum(1 for _, ok in result["validations"] if ok)
c1, c2, c3, c4 = st.columns(4)
c1.metric("Document type", result["doc_type"], f'{result["doc_type_conf"]*100:.0f}% conf')
c2.metric("Fields extracted", len(result["fields"]))
c3.metric("Avg. confidence", f"{avg_conf*100:.1f}%")
c4.metric("Validations passed", f"{passed}/{len(result['validations'])}")

st.markdown("")
tab1, tab2, tab3 = st.tabs(["🔍  Extract", "🧩  Pipeline", "📚  Batch"])

# ---------------------------------------------------------------- Extract
with tab1:
    left, right = st.columns([1, 1.15], gap="large")
    with left:
        st.markdown("##### Source document")
        rows = "".join(
            f'<div class="{cls}">{txt}</div>'
            if cls in ("kv", "li", "total")
            else f'<div class="{cls if cls in ("t","st","h") else "kv"}">{txt}</div>'
            for txt, cls in result["preview_lines"]
        )
        # map helper classes
        html_rows = ""
        for txt, cls in result["preview_lines"]:
            klass = {"title": "t", "subtitle": "st", "h": "h", "kv": "kv",
                     "li": "li", "total": "total"}.get(cls, "kv")
            html_rows += f'<div class="{klass}">{txt}</div>'
        st.markdown(f'<div class="docpaper">{html_rows}</div>', unsafe_allow_html=True)

    with right:
        st.markdown("##### Extracted fields")
        for name, val, conf in result["fields"]:
            col = conf_color(conf)
            st.markdown(
                f'<div class="fieldrow">'
                f'<div class="fieldname">{name}</div>'
                f'<div class="fieldval">{val}</div>'
                f'<div class="bar"><i style="width:{conf*100:.0f}%;background:{col}"></i></div>'
                f'<div class="confnum" style="color:{col}">{conf*100:.0f}%</div>'
                f'</div>',
                unsafe_allow_html=True,
            )
        st.markdown("")
        st.markdown("##### Validation")
        for rule, ok in result["validations"]:
            st.markdown(("✅ " if ok else "⚠️ ") + rule)

    with st.expander("Structured JSON output (what gets written to the ERP)"):
        payload = {
            "document_type": result["doc_type"],
            "fields": {n: v for n, v, _ in result["fields"]},
            "confidence": {n: round(c, 2) for n, _, c in result["fields"]},
            "validations": {r: ok for r, ok in result["validations"]},
        }
        st.code(json.dumps(payload, indent=2), language="json")

# ---------------------------------------------------------------- Pipeline
with tab2:
    st.markdown("##### How a document flows through the pipeline")
    cols = st.columns(len(extractor.pipeline_stages()))
    for i, (name, desc, _) in enumerate(extractor.pipeline_stages()):
        with cols[i]:
            st.markdown(
                f'<div class="stagecard"><div><span class="stageno">{i+1}</span>'
                f'<b>{name}</b></div><div style="color:#64748b;font-size:.78rem;margin-top:.4rem">{desc}</div></div>',
                unsafe_allow_html=True,
            )
    st.markdown("")
    st.info("Each stage is swappable. OCR can be Tesseract or a cloud OCR; "
            "extraction can be a vision-LLM or a layout model; validation is "
            "your business rules. The orchestration and schemas stay the same.")
    st.markdown("##### Per-type schemas")
    st.caption("The classifier picks a schema; extraction fills it; validation checks it.")
    st.json({
        "Tax Invoice": ["invoice_number", "invoice_date", "buyer", "buyer_gstin",
                        "line_items[]", "taxable_value", "cgst", "sgst", "grand_total"],
        "Purchase Order": ["po_number", "po_date", "vendor", "deliver_to",
                           "line_items[]", "order_total"],
        "Delivery Challan": ["challan_number", "date", "consignee", "goods[]", "vehicle_number"],
    }, expanded=False)

# ---------------------------------------------------------------- Batch
with tab3:
    st.markdown("##### Batch processing run")
    st.caption("A folder of mixed documents processed in one pass. Low-confidence "
               "items are routed to human review instead of straight-through.")
    import pandas as pd
    rows = extractor.batch_rows()
    df = pd.DataFrame(rows, columns=["File", "Detected type", "Confidence", "Status", "Latency"])
    df["Confidence"] = (df["Confidence"] * 100).round(0).astype(int).astype(str) + "%"
    st.dataframe(df, use_container_width=True, hide_index=True)
    done = sum(1 for r in rows if r[3] == "Extracted")
    review = sum(1 for r in rows if r[3] == "Needs review")
    failed = sum(1 for r in rows if r[3] == "Failed")
    b1, b2, b3 = st.columns(3)
    b1.metric("Straight-through", done)
    b2.metric("Routed to review", review)
    b3.metric("Failed / unclassified", failed)
