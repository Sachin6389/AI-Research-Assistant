from app.configuration import settings
from langchain_groq import ChatGroq

def get_Groqllm():
    llm = ChatGroq(
        api_key=settings.groq_api_key,
        model=settings.model_name,
        temperature=0
    )
    return llm