from langchain_community.vectorstores import FAISS

from modules.text_splitter import chunks
from modules.embeddings import embeddings

# Create FAISS vector store
vector_store = FAISS.from_documents(
    documents=chunks,
    embedding=embeddings
)

print("Vector store created successfully!")

print("Total vectors:", vector_store.index.ntotal)