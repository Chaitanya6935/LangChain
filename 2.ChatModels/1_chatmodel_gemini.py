# from langchain_google_genai import ChatGoogleGenerativeAI
# from dotenv import load_dotenv

# load_dotenv()

# inp = input("enter your question")
# model = ChatGoogleGenerativeAI(model='gemini-3.5-flash-lite',temperature=1.9)
# result =model.invoke(inp)
# print(result.content)



from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
i=1
load_dotenv()
while i>0:
    inp = input("Enter your Question : ")
    model=ChatGoogleGenerativeAI(model='gemini-3.5-flash-lite',temperature=1.9,content=10)
    result =model.invoke(inp)
    print(result)

