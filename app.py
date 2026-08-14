import streamlit as st
import os
from ingest import process_pdfs
from rag import ask_question

# 1. Page Config sets the tab title and uses a clean, centered layout
st.set_page_config(
    page_title="Financial RAG System",
    page_icon="📈",
    layout="centered"
)

# Ensure the data directory exists
os.makedirs("data", exist_ok=True)

# 2. Header Section
st.title("📈  RAG System for Quarterly Financial Reports")
st.markdown("Upload your quarterly earnings reports and ask questions to get instant, cited answers.")
st.divider() # Adds a clean visual line

# 3. Step 1: Upload Documents
st.subheader("1️⃣ Please Upload Documents")
uploaded_files = st.file_uploader("Select PDF files to index", type="pdf", accept_multiple_files=True)

# Using type="primary" makes the button stand out nicely
if st.button("Index Documents", type="primary"):
    if uploaded_files:
        with st.spinner("Extracting and processing text..."):
            file_paths = []
            for f in uploaded_files:
                file_path = os.path.join("data", f.name)
                with open(file_path, "wb") as buffer:
                    buffer.write(f.getvalue())
                file_paths.append(file_path)
            
            files_processed, chunks_stored = process_pdfs(file_paths)
            st.success(f"✅ Successfully processed {files_processed} files and stored {chunks_stored} text chunks.")
    else:
        st.warning("⚠️ Please upload at least one PDF file first.")

st.divider()

# 4. Step 2: Query the System
st.subheader("2️⃣ Now Ask the Assistant for answers")
question = st.text_input(
    "What would you like to know?", 
    placeholder="e.g.,Give me a three-line summary of the latest quarter for a client email."
)

if st.button("Submit Question"):
    if question:
        with st.spinner("Searching the documents..."):
            result = ask_question(question, top_k=5)
            
            # Display Answer in a visually distinct info box
            st.markdown("### Answer")
            st.info(result["answer"])
            
            # Display Sources cleanly underneath
            st.markdown("### 📚 References")
            unique_sources = {f"📄 {s['file']} (Page {s['page']})" for s in result["sources"]}
            for src in unique_sources:
                st.caption(src)
    else:
        st.warning("⚠️ Please enter a question.")