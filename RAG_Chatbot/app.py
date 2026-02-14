import streamlit as st
from utils.rag_pipeline import load_rag_chain

st.set_page_config(page_title="Medical RAG Chatbot")

st.title("🩺 Medical Imaging RAG Chatbot")
st.write("Ask questions about MRI and CT scans")

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "chain" not in st.session_state:
    try:
        st.session_state.chain = load_rag_chain()
    except Exception as e:
        error_msg = str(e)
        if "GROQ_API_KEY" in error_msg:
            st.error("⚠️ **Groq API Key Missing**\n\n" +
                    "**Steps to fix:**\n" +
                    "1. Get free API key: https://console.groq.com/keys\n" +
                    "2. Add to .env file: GROQ_API_KEY=your_key\n" +
                    "3. Restart the app")
        else:
            st.error(f"❌ **Error:** {error_msg}")
        st.stop()

user_input = st.text_input("Enter your question:")

if user_input:
    try:
        result = st.session_state.chain({
            "question": user_input
        })

        answer = result["answer"]

        st.session_state.chat_history.append(("You", user_input))
        st.session_state.chat_history.append(("Bot", answer))
    except Exception as e:
        error_msg = str(e)
        if "GROQ" in error_msg or "API" in error_msg or "authentication" in error_msg:
            st.error("⚠️ **Groq API Error**\n\n" +
                    "Check your API key and internet connection.\n\n" +
                    "1. Verify GROQ_API_KEY in .env\n" +
                    "2. Check https://console.groq.com/keys for valid key\n" +
                    "3. Restart the app")
        else:
            st.error(f"❌ **Error:** {error_msg}")
        st.stop()

for sender, message in st.session_state.chat_history:
    if sender == "You":
        st.markdown(f"**You:** {message}")
    else:
        st.markdown(f"**Bot:** {message}")
