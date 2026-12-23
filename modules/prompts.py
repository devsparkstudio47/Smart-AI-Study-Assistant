from langchain_core.prompts import ChatPromptTemplate

prompt = ChatPromptTemplate.from_template(
    "You are a helpful AI study assistant. "
    "Explain {topic} in simple words with examples."
)