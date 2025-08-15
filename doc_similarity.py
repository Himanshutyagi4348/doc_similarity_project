from langchain_huggingface import HuggingFaceEmbeddings
from dotenv import load_dotenv
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

#  doc_similarity.py

load_dotenv
embedding=HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

documents=[
    "virat kohli is the best batsman",
    "ms honi is the coolest captain",
    "jasprit bumrah is the fastest bowler",
    "chris gayle is the best cricketer"]

query="who is the best batsman"

doc_embedding=embedding.embed_documents(documents)

query_embedding=embedding.embed_query(query)
similarity_score=cosine_similarity([query_embedding],doc_embedding)[0]
index,score=sorted(list(enumerate(similarity_score)),key=lambda x:x[1])[-1]
print(query)
print(documents[index])
print(f"the similarity score is {score}")