import streamlit as st
import os
from modules.rag_chain import chat_chain

# Page configuration
st.set_page_config(
    page_title="AI Study Assistant",
    page_icon="📚"
)

st.title("📚 Smart AI Study Assistant")
st.write("Ask questions from your PDF!")

# PDF Upload
uploaded_file = st.file_uploader(
    "Upload your PDF file",
    type=["pdf"]
)

if uploaded_file is not None:
    os.makedirs("documents", exist_ok=True)

    with open("documents/uploaded.pdf", "wb") as f:
        f.write(uploaded_file.getbuffer())

    st.success("PDF uploaded successfully!")

# Store chat messages
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# User input
question = st.chat_input("Ask something about your PDF...")

if question:
    st.session_state.messages.append(
        {"role": "user", "content": question}
    )

    with st.chat_message("user"):
        st.write(question)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            answer = chat_chain.invoke(
                {"question": question},
                config={
                    "configurable": {
                        "session_id": "study-session"
                    }
                }
            )

            st.write(answer)

    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )