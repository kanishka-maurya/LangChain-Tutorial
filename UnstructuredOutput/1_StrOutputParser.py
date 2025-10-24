from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

    
model = ChatGoogleGenerativeAI(model="gemini-1.5-flash", temperature=0)

# template 1
template1 = PromptTemplate(
    template="Generate a report on the topic {topic}.",
    input_variables=["topic"]
)

# template 2
template2 = PromptTemplate(
    template="Generate a 5 line summary on the topic {report}",
    input_variables=['report']
)

parser = StrOutputParser()

chain = template1 | model | parser | template2 | model | parser
result = chain.invoke("Black Hole")
print(result)

"""
parsers are exactly same as result.content but they help in chaining multiple prompts together which would take
result.content many lines of code.
"""