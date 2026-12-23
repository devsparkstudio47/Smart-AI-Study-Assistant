from modules.chains import chain
#from modules.prompts import prompt
topic = input("Enter a topic you want to learn about: ")
response = chain.invoke({
    "topic": topic
})

#response = llm.invoke(formatted_prompt)
print("\nAI Response:")
print(response)