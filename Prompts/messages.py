from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model="gemini-1.5-flash", temperature=0)

messages = [
    SystemMessage("You are an experienced Economist having experience of over 10 years."),
    HumanMessage("Tell me about father of economics.")
]

result = model.invoke(messages)
messages.append(AIMessage(result.content))

print(messages)

