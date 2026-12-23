from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_core.output_parsers import StrOutputParser

from modules.llm import llm
from modules.retriever import retriever
from modules.chat_history import chat_history

rag_prompt = ChatPromptTemplate.from_messages([
    ("system", """
    You are a helpful AI study assistant.
    Answer using the context provided.
    If information is missing, say you couldn't find it in the PDF.

    Context:
    {context}
    """),
    MessagesPlaceholder(variable_name="history"),
    ("human", "{question}")
])

def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)

from langchain_core.runnables import RunnablePassthrough

rag_chain = (
    {
        "context": (lambda x: x["question"]) | retriever | format_docs,
        "question": RunnablePassthrough(),
        "history": lambda x: chat_history.messages
    }
    | rag_prompt
    | llm
    | StrOutputParser()
)

chat_chain = RunnableWithMessageHistory(
    rag_chain,
    lambda session_id: chat_history,
    input_messages_key="question",
    history_messages_key="history"
)

if __name__ == "__main__":
    while True:
        question = input("\nYou: ")

        if question.lower() == "exit":
            break

        answer = chat_chain.invoke(
            {"question": question},
            config={"configurable": {"session_id": "study-session"}}
        )

        print("\nAI:", answer)