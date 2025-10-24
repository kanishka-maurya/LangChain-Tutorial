from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI(model="gpt-4", temperature=0)
result = model.invoke("What is the capital of India?")
print(result.content) 




# NOTES
"""
- If you want to do a deterministic task, set temperature around 0.
- If you want to do a creative task, set temperature greater than .
- max_completion_tokens = no. of tokens you want in output. (for pricing optimisation)
- Difference between llms and chat models is that the chat models give output in JSON format.
"""