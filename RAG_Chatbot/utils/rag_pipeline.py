import os
from pathlib import Path
from dotenv import load_dotenv, find_dotenv
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_groq import ChatGroq
from langchain.memory import ConversationBufferMemory
from langchain.chains import ConversationalRetrievalChain

# Try to locate a .env file (search common locations and project root)
env_path = find_dotenv()
if not env_path:
    project_root = Path(__file__).resolve().parents[1]
    env_path = str(project_root / ".env")

load_dotenv(env_path)


def load_rag_chain():
    # Load embeddings
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    # Load saved FAISS index
    vectorstore = FAISS.load_local(
        "vectorstore",
        embeddings,
        allow_dangerous_deserialization=True
    )

    retriever = vectorstore.as_retriever(search_kwargs={"k": 3})

    memory = ConversationBufferMemory(
        memory_key="chat_history",
        return_messages=True
    )

    # Use Groq for fast LLM inference (Cloud-based, free API key)
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise RuntimeError(
            "GROQ_API_KEY not set. Add it to your .env file: GROQ_API_KEY=<your_key>\n" +
            "Get a free key at: https://console.groq.com/keys"
        )

    llm = ChatGroq(
        model="llama-3.1-8b-instant",  # Smaller, faster, always available
        temperature=0,
        groq_api_key=api_key
    )

    chain = ConversationalRetrievalChain.from_llm(
        llm=llm,
        retriever=retriever,
        memory=memory
    )

    return chain
