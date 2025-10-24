from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

model = ChatGoogleGenerativeAI(model="gemini-1.5-flash", temperature=0)
parser = StrOutputParser()

prompt = PromptTemplate(
    template = "Generate summary on the topic {topic}",
    input_variables=["topic"]
)

chain = prompt | model | parser
result = chain.invoke({"topic":"Black Hole"})
print(result)
chain.get_graph().print_ascii()


# If we would not have used chain then we would have to invoke prompt, model and parser individually and manually.