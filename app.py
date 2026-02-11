import streamlit as st
import tempfile
import os

from rag.gemini_client import get_gemini_client
from rag.file_store import create_store, upload_pdf
from rag.rag_chat import ask_question

st.set_page_config(page_title="Google Gemini RAG", layout="wide")

st.title("🚀 Google file search tool")

# Initialize client
client = get_gemini_client()

if "store_name" not in st.session_state:
    st.session_state.store_name = None

# ------------------------------
# Upload Section
# ------------------------------
uploaded_file = st.file_uploader("Upload PDF", type=["pdf"])

if uploaded_file:
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
        tmp.write(uploaded_file.read())
        tmp_path = tmp.name

    st.info("Creating file store...")
    store = create_store(client)
    st.session_state.store_name = store.name

    st.info("Uploading document...")
    upload_pdf(client, store.name, tmp_path)

    st.success("Document uploaded successfully!")

# ------------------------------
# Chat Section
# ------------------------------
if st.session_state.store_name:
    question = st.text_input("Ask a question from the document")

    if st.button("Ask") and question:
        with st.spinner("Thinking..."):
            answer, sources = ask_question(
                client,
                st.session_state.store_name,
                question
            )

        st.subheader("Answer")
        st.write(answer)

        if sources:
            st.subheader("Sources")
            for s in sources:
                st.write(f"- {s}")
