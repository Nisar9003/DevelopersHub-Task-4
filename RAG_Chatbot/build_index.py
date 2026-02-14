import os
from langchain_community.document_loaders import DirectoryLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

def create_vector_store():

    print("Loading documents...")

    loader = DirectoryLoader("data/")
    documents = loader.load()

    print("Splitting documents into chunks...")

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )

    docs = text_splitter.split_documents(documents)

    print("Creating embeddings...")

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    print("Building FAISS vector store...")

    vectorstore = FAISS.from_documents(docs, embeddings)

    vectorstore.save_local("vectorstore")

    print("Vector store created successfully!")

if __name__ == "__main__":
    create_vector_store()
