
import os
from dotenv import load_dotenv

from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings

load_dotenv()

# Project directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))


# Local embedding model
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2",
    model_kwargs={"device": "cpu"},
    encode_kwargs={"normalize_embeddings": True}
)


def search_documents(query):

    # PDF directory
    pdf_folder = os.path.join(BASE_DIR, "data", "pdfs")

    documents = []

    # Check PDF folder
    if not os.path.exists(pdf_folder):
        return "PDF folder not found."

    # Load PDF documents
    for file in os.listdir(pdf_folder):

        if file.lower().endswith(".pdf"):

            pdf_path = os.path.join(pdf_folder, file)

            loader = PyPDFLoader(pdf_path)
            documents.extend(loader.load())

    # Check documents
    if not documents:
        return "No PDF documents found."

    # Split documents
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=100
    )

    chunks = splitter.split_documents(documents)

    if not chunks:
        return "No readable text found in PDF documents."

    # Create FAISS vector database
    db = FAISS.from_documents(
        chunks,
        embeddings
    )

    # Search relevant content
    results = db.similarity_search(
        query,
        k=3
    )

    # Prepare context
    context = ""

    for doc in results:
        context += doc.page_content + "\n\n"

    return context
