from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

load_dotenv()

embedding = OpenAIEmbeddings(model="text-embedding-3-large", dimensions=300)
documents = [
    "Delhi is the capital of India.",
    "Mumbai is the financial capital of India.",
    "Paris is the capital of France.",
    "Lucknow is the capital of Uttar Pradesh."
]

query = "Tell me about capitals in India."

doc_embeddings = embedding.embed_documents(documents) # 3 vectors in 3-D space
query_embedding = embedding.embed_query(query) # 1 vector in 3-D space

similarity_scores = cosine_similarity([query_embedding], doc_embeddings)[0]
index, score = sorted(list(enumerate(similarity_scores)),key = lambda x:x[1])[-1]

print(query)
print(documents[index])
print("Similarity Scores: ", similarity_scores)