from langchain_huggingface import HuggingFaceEmbeddings

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

#print("Embedding model loaded successfully!")

text = "What is degassing?"
vector = embeddings.embed_query(text)

#print("Vector length:", len(vector))
#print("First 5 values:", vector[:5])