from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import streamlit as st
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage


load_dotenv()

model = ChatGoogleGenerativeAI(model="gemini-1.5-flash", temperature=0)

# console app with custom chat history

"""chat_history = []
while True:
    user_input = input("You: ")
    chat_history.append("You: " + user_input)
    if user_input.lower()=="exit":
        break
    else:
        result = model.invoke(chat_history)
        chat_history.append("AI: " + result.content)
        print("AI: ", result.content)
print(chat_history)"""

# console app with langchain chat history 

chat_history = [
    SystemMessage("You are a helpful assistant.")
]

while True:
    user_input = input("You: ")
    chat_history.append(HumanMessage(user_input))

    if user_input.lower() == "exit":
        break
    else:
        result = model.invoke(chat_history)
        chat_history.append(AIMessage(result.content))
        print("AI: ", result.content)

print(chat_history)