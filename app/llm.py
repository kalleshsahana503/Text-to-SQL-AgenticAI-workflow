"""One function that returns a chat model: OpenAI or Groq, same interface."""
from app import config


def get_llm():
    if config.PROVIDER == "openai":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(model=config.MODEL, api_key=config.OPENAI_API_KEY)
    if config.PROVIDER == "groq":
        from langchain_groq import ChatGroq
        return ChatGroq(model=config.MODEL, api_key=config.GROQ_API_KEY)
    raise ValueError(f"Unknown LLM_PROVIDER: {config.PROVIDER}")
