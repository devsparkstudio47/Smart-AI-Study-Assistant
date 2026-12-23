from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader("documents/notes.pdf")

documents = loader.load()

print("Total pages:", len(documents))

for doc in documents:
    print(doc.page_content)