import streamlit as st
import base64

def show_pdf(pdf_bytes):
    """
    Display a PDF in Streamlit (Hugging Face safe version)
    Accepts ONLY raw bytes.
    """

    try:
        base64_pdf = base64.b64encode(pdf_bytes).decode("utf-8")

        pdf_display = f"""
        <iframe
            src="data:application/pdf;base64,{base64_pdf}"
            width="100%"
            height="800"
            type="application/pdf">
        </iframe>
        """

        st.markdown(pdf_display, unsafe_allow_html=True)

    except Exception as e:
        st.error(f"Unable to display PDF: {e}")