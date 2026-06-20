import streamlit as st
import pandas as pd
from src.ocr_engine import InvoiceOCR
from src.ner_parser import InvoiceNERParser
from src.utils import format_invoice_output, generate_summary_report

st.set_page_config(page_title="AI Invoice Automation", layout="wide")

st.title("🧾 AI Invoice Automation")
st.markdown("*Extract, parse, and process invoices automatically*")

ocr = InvoiceOCR()
parser = InvoiceNERParser()

col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("📄 Upload Invoice")
    uploaded_file = st.file_uploader("Choose an image or PDF", type=['png', 'jpg', 'jpeg', 'pdf'])
    
    if uploaded_file:
        st.image(uploaded_file, caption="Uploaded Invoice", use_column_width=True)

with col2:
    st.subheader("📝 Extracted Data")
    
    if uploaded_file:
        with st.spinner("Processing invoice..."):
            text = ocr.extract_text_from_image(uploaded_file)
            parsed_data = ocr.parse_invoice(text)
            validations = parser.validate_invoice(parsed_data)
            
            output = format_invoice_output(parsed_data, validations)
            st.code(output, language=None)
    else:
        st.info("Upload an invoice to extract data")

st.divider()

st.subheader("📊 Sample Invoices")

sample_invoices = [
    {
        'vendor': 'ABC Technologies Pvt Ltd',
        'invoice_number': 'INV-2026-001',
        'date': '2026-06-15',
        'amount': 96760.00,
        'status': '✅ Processed'
    },
    {
        'vendor': 'XYZ Solutions Inc',
        'invoice_number': 'INV-2026-002',
        'date': '2026-06-18',
        'amount': 45250.00,
        'status': '✅ Processed'
    },
    {
        'vendor': 'Digital Services LLC',
        'invoice_number': 'INV-2026-003',
        'date': '2026-06-20',
        'amount': 125000.00,
        'status': '✅ Processed'
    }
]

st.dataframe(pd.DataFrame(sample_invoices))

report = generate_summary_report(sample_invoices)
st.code(report, language=None)

st.divider()

st.subheader("📤 Export Options")
col1, col2, col3 = st.columns(3)
col1.button("📄 Export as CSV")
col2.button("📊 Export as Excel")
col3.button("📋 Export as JSON")
