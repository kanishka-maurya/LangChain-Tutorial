from langchain_community.document_loaders import CSVLoader
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model="gemini-1.5-flash")

prompt = PromptTemplate(
    template='Answer the following question \n {question} from the following data - \n {data}',
    input_variables=['question','data']
)

parser = StrOutputParser()

loader = CSVLoader(file_path='DocLoaders/Social_Network_Ads.csv')

docs = loader.load()

chain = prompt | model | parser

result = chain.invoke({"question":'What is the age of the oldest person in the data?', 'data':docs})
print(result)

