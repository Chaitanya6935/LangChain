from langchain_google_genai import GoogleGenerativeAIEmbeddings
from dotenv import load_dotenv
load_dotenv()
document = ["i am from satara","i am cuuurenly pursuing mca","recently i have completed full stack training"]
embbeding =GoogleGenerativeAIEmbeddings(model='gemini-embedding-2',dimensions=5)
result = embbeding.embed_documents(document)
print(str(result))
