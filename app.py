import streamlit as st
import os
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_classic.chains.summarize import load_summarize_chain
from langchain_core.prompts import ChatPromptTemplate 
from process_app import pdf_loader,chunking,summarization


load_dotenv()
os.environ['OPENAI_API_KEY'] = os.getenv("OPENAI_API_KEY")
submit = 0

st.title("Multi-Document-Summarizer-Chain")


# PDF uploader
pdf = st.file_uploader(
    "Upload a PDF",
    type=["pdf"]
)

# Submit button
if st.button(
    "Ask",
    icon=":material/arrow_upward:",
    type="primary",
    width="stretch"
):

    # Validate inputs
    if pdf is None:
        st.warning("Please upload a PDF.")
    else:
        with st.spinner("Processing..."):

            # Step 1: Load PDF
            docs = pdf_loader(pdf)

            # Step 2: Split documents
            chunks = chunking(docs)

            # Step 3: Summarize documents
            result = summarization(chunks)

            st.write(result)
