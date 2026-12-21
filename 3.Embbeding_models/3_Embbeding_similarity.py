from langchain_google_genai import GoogleGenerativeAIEmbeddings
from dotenv import load_dotenv
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

load_dotenv()

embbeding = GoogleGenerativeAIEmbeddings(model='gemini-embedding-2',dimensions =300)

it_technologies = [
    "Artificial Intelligence (AI) enables machines to simulate human intelligence and automate complex decision-making.",
    "Cloud Computing delivers on-demand computing resources like servers, storage, and databases over the internet.",
    "Cybersecurity protects networks, devices, and sensitive data from unauthorized access and digital attacks.",
    "Data Science extracts actionable insights from large datasets using statistical analysis and algorithms.",
    "DevOps combines software development and IT operations to shorten the development lifecycle and improve deployment.",
    "Blockchain provides a decentralized, immutable digital ledger for secure and transparent transactions.",
    "Internet of Things (IoT) connects everyday physical objects to the internet to collect and exchange data.",
    "Containerization packages software code and all its dependencies together so applications run reliably across environments.",
    "Edge Computing processes data closer to the source of generation to reduce latency and bandwidth usage.",
    "Full-Stack Web Development involves building both the client-side (frontend) and server-side (backend) of web applications."
]

query = "virat kohli"

doc_embedding = embbeding.embed_documents(it_technologies)
query_embedding = embbeding.embed_query(query)

scores = cosine_similarity([query_embedding], doc_embedding)[0]

index ,score = sorted(list(enumerate(scores)),key=lambda x:x[1])[-1]

print(query)
print(it_technologies[index])
print("similarity score is :",score)


