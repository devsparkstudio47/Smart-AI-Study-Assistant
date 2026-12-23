from langchain_text_splitters import RecursiveCharacterTextSplitter
from modules.document_loader import documents

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)

chunks = text_splitter.split_documents(documents)

#print("Total chunks:", len(chunks))

#for i, chunk in enumerate(chunks):
   # print(f"\nChunk {i+1}:")
    #print(chunk.page_content)
   # print("Total chunks:", len(chunks))