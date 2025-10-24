from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

model = ChatGoogleGenerativeAI(model="gemini-1.5-flash", temperature=0)
parser = StrOutputParser()

prompt1 = PromptTemplate(
    template = "Generate a report on the topic {topic}",
    input_variables=["topic"]
)

prompt2 = PromptTemplate(
    template = "Generate a 5 line summary of the text {text}",
    input_variables=["text"]
)

chain = prompt1 | model | parser | prompt2 | model | parser 
result = chain.invoke({"topic":"Black Hole"})
"""print(result)"""
chain.get_graph().print_ascii()