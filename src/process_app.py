
import os
import tempfile

from dotenv import load_dotenv

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

from langchain_openai import ChatOpenAI
from langchain_classic.chains.summarize import load_summarize_chain


# Load environment variables
load_dotenv()

# Initialize LLM
llm_openai = ChatOpenAI(
    model="gpt-6-luna",
    temperature=1
)


# 1. PDF Loader
def pdf_loader(uploaded_file):

    temp_path = None

    try:
        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=".pdf"
        ) as temp_file:

            temp_file.write(uploaded_file.getvalue())
            temp_path = temp_file.name

        loader = PyPDFLoader(temp_path)

        docs = loader.load()

        return docs

    finally:

        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)


# 2. Document Chunking
def chunking(documents):

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=2000,
        chunk_overlap=200
    )

    chunks = text_splitter.split_documents(documents)

    return chunks


# 3. Document Summarization
def summarization(chunks):

    chain = load_summarize_chain(
        llm=llm_openai,
        chain_type="map_reduce"
    )

    result = chain.invoke({
        "input_documents": chunks
    })

    return result["output_text"]
