from langchain_google_genai import GoogleGenerativeAIEmbeddings
from dotenv import load_dotenv

load_dotenv()
model=GoogleGenerativeAIEmbeddings(model='gemini-embedding-2',dimensions=32)
result =model.embed_query("new delhi is capital of india")
print(str(result))