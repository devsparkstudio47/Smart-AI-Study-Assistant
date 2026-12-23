📚 Smart AI Study Assistant

A PDF-based AI Study Assistant built using Python, LangChain, Retrieval-Augmented Generation (RAG), FAISS and Streamlit.

🚀 Project Overview

Smart AI Study Assistant helps students ask questions about their study material and receive relevant answers using an AI-powered chatbot.

✨ Features

- PDF document loading and text extraction
- Text splitting into smaller chunks
- Semantic embeddings using Hugging Face
- FAISS vector database for similarity search
- RAG-based question answering
- Context-aware chat history
- Interactive chatbot interface using Streamlit
- LLM integration through OpenRouter

🛠️ Technologies Used

- Python
- LangChain
- OpenRouter
- Hugging Face Sentence Transformers
- FAISS
- Streamlit
- PyPDF

📂 Project Structure

Smart_AI_Study_Assistant/
│
├── app.py
├── main.py
├── requirements.txt
├── .env.example
│
├── modules/
│   ├── llm.py
│   ├── prompts.py
│   ├── chains.py
│   ├── document_loader.py
│   ├── text_splitter.py
│   ├── embeddings.py
│   ├── vector_store.py
│   ├── retriever.py
│   ├── rag_chain.py
│   └── chat_history.py
│
└── documents/

⚙️ Installation

1. Clone the repository:

git clone https://github.com/devsparkstudio47/Smart-AI-Study-Assistant.git

2. Open the project folder:

cd Smart-AI-Study-Assistant

3. Create a virtual environment:

python -m venv venv

4. Activate it on Windows:

venv\Scripts\activate

5. Install dependencies:

pip install -r requirements.txt

6. Configure your API credentials in a ".env" file:

OPENROUTER_API_KEY=your_api_key
OPENROUTER_MODEL=your_model_name

7. Add your study PDF as "documents/notes.pdf".

8. Run the chatbot:

streamlit run app.py

🧠 How It Works

1. The PDF document is loaded and its text is extracted.
2. The extracted text is split into smaller chunks.
3. Hugging Face converts the chunks into embeddings.
4. FAISS stores the embeddings for similarity search.
5. The retriever finds relevant information for a question.
6. LangChain combines the retrieved context with the prompt.
7. The LLM generates an answer.
8. Chat history supports contextual follow-up questions.

🔮 Future Improvements

- Dynamic indexing of uploaded PDFs
- Multiple PDF support
- Improved chatbot interface
- Source citations in generated answers

👩‍💻 Author

GitHub: https://github.com/devsparkstudio47

---

Built as a hands-on Generative AI and LangChain learning project.