import streamlit as st
import requests

st.title(
    "Health Insurance Claim Processor"
)

uploaded_file = st.file_uploader(
    "Upload Claim PDF",
    type=["pdf"]
)

if uploaded_file:

    files = {
        "file": uploaded_file.getvalue()
    }

    response = requests.post(
        "http://localhost:8000/process-claim",
        files=files
    )

    st.json(response.json())