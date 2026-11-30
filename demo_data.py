"""Canned demo data for the Document Intelligence Pipeline.

In DEMO mode the app uses these pre-computed extractions so the full UI
runs with no API keys and no model downloads. In LIVE mode (set
OPENAI_API_KEY and DEMO_MODE=0) the same interface calls a real
vision/LLM extractor — see extractor.py.
"""

SAMPLE_DOCS = {
    "Golden Plastics — Tax Invoice": {
        "doc_type": "Tax Invoice (GST)",
        "doc_type_conf": 0.99,
        "preview_lines": [
            ("GOLDEN PLASTICS", "title"),
            ("PACK. SMART. BETTER.", "subtitle"),
            ("Tax Invoice", "h"),
            ("Invoice No:  GP/2026/1187", "kv"),
            ("Date:  18 Nov 2026", "kv"),
            ("Buyer:  Sri Balaji Foods, Madurai", "kv"),
            ("GSTIN:  33ABCDE1234F1Z5", "kv"),
            ("Item: IML Thin-wall Container 500ml x 20000", "li"),
            ("HSN: 3923  Rate: 2.35  Taxable: 47,000.00", "li"),
            ("CGST 9%: 4,230.00   SGST 9%: 4,230.00", "li"),
            ("Grand Total:  Rs. 55,460.00", "total"),
        ],
        "fields": [
            ("Invoice Number", "GP/2026/1187", 0.99),
            ("Invoice Date", "2026-11-18", 0.98),
            ("Seller", "Golden Plastics", 0.99),
            ("Buyer", "Sri Balaji Foods, Madurai", 0.96),
            ("Buyer GSTIN", "33ABCDE1234F1Z5", 0.97),
            ("Line Item", "IML Thin-wall Container 500ml", 0.94),
            ("Quantity", "20000", 0.98),
            ("HSN Code", "3923", 0.99),
            ("Taxable Value", "47000.00", 0.97),
            ("CGST", "4230.00", 0.95),
            ("SGST", "4230.00", 0.95),
            ("Grand Total", "55460.00", 0.98),
        ],
        "validations": [
            ("GSTIN format valid", True),
            ("CGST + SGST = 18% of taxable", True),
            ("Line totals reconcile to grand total", True),
            ("HSN code in catalogue (3923)", True),
        ],
    },
    "Purchase Order — Kairos Robotics": {
        "doc_type": "Purchase Order",
        "doc_type_conf": 0.97,
        "preview_lines": [
            ("KAIROS ROBOTICS", "title"),
            ("Purchase Order", "h"),
            ("PO No:  KR-PO-0442", "kv"),
            ("Date:  12 Nov 2026", "kv"),
            ("Vendor:  Sumitomo Demag Spares", "kv"),
            ("Deliver to:  Coimbatore Plant", "kv"),
            ("Item: Servo motor 400W (take-out axis)", "li"),
            ("Qty: 6   Unit: 18,500.00", "li"),
            ("Item: Linear guide rail 1.2m", "li"),
            ("Qty: 4   Unit: 7,200.00", "li"),
            ("Total:  Rs. 139,800.00", "total"),
        ],
        "fields": [
            ("PO Number", "KR-PO-0442", 0.98),
            ("PO Date", "2026-11-12", 0.97),
            ("Vendor", "Sumitomo Demag Spares", 0.93),
            ("Deliver To", "Coimbatore Plant", 0.95),
            ("Line 1", "Servo motor 400W", 0.91),
            ("Line 1 Qty", "6", 0.98),
            ("Line 2", "Linear guide rail 1.2m", 0.90),
            ("Line 2 Qty", "4", 0.97),
            ("Order Total", "139800.00", 0.96),
        ],
        "validations": [
            ("PO number matches format KR-PO-####", True),
            ("All line items have qty and unit price", True),
            ("Sum of lines = order total", True),
            ("Vendor in approved list", False),
        ],
    },
    "Delivery Challan (handwritten)": {
        "doc_type": "Delivery Challan",
        "doc_type_conf": 0.88,
        "preview_lines": [
            ("DELIVERY CHALLAN", "h"),
            ("(handwritten form — lower OCR confidence)", "subtitle"),
            ("Challan No:  DC-9931", "kv"),
            ("Date:  15/11/26", "kv"),
            ("To:  Annapoorna Caterers", "kv"),
            ("Goods: 750ml containers - 12 boxes", "li"),
            ("Goods: Lids 750ml - 12 boxes", "li"),
            ("Vehicle:  TN 59 AB 4471", "kv"),
            ("Received by: ____________", "li"),
        ],
        "fields": [
            ("Challan Number", "DC-9931", 0.84),
            ("Date", "2026-11-15", 0.79),
            ("Consignee", "Annapoorna Caterers", 0.81),
            ("Goods 1", "750ml containers - 12 boxes", 0.76),
            ("Goods 2", "Lids 750ml - 12 boxes", 0.72),
            ("Vehicle Number", "TN 59 AB 4471", 0.83),
        ],
        "validations": [
            ("Challan number present", True),
            ("Date parseable", True),
            ("Vehicle number format valid", True),
            ("All fields above confidence threshold (0.80)", False),
        ],
    },
}

# Batch-processing demo table
BATCH_ROWS = [
    ("GP-2026-1187.pdf", "Tax Invoice", 0.98, "Extracted", "2.1s"),
    ("KR-PO-0442.pdf", "Purchase Order", 0.95, "Extracted", "1.8s"),
    ("DC-9931.jpg", "Delivery Challan", 0.79, "Needs review", "2.6s"),
    ("GP-2026-1188.pdf", "Tax Invoice", 0.97, "Extracted", "2.0s"),
    ("INV-SBF-55.pdf", "Tax Invoice", 0.99, "Extracted", "1.9s"),
    ("challan_scan_04.jpg", "Delivery Challan", 0.68, "Needs review", "3.0s"),
    ("KR-PO-0443.pdf", "Purchase Order", 0.96, "Extracted", "1.7s"),
    ("unknown_fax.tif", "Unclassified", 0.41, "Failed", "3.4s"),
]

PIPELINE_STAGES = [
    ("Ingest", "Accept PDF / image / scan, normalise to pages", "done"),
    ("OCR", "Text + layout extraction (bounding boxes, tables)", "done"),
    ("Classify", "Route to the right document type / schema", "done"),
    ("Extract", "Pull structured fields per the type's schema", "done"),
    ("Validate", "Business rules, formats, cross-field checks", "done"),
    ("Export", "Emit validated JSON to the ERP / database", "done"),
]
