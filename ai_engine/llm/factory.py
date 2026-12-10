
import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_openai import ChatOpenAI


def get_chat_model(
    provider: str | None = None,
    model: str | None = None,
    temperature: float = 0.2,
):
    selected_provider = (
        provider or os.getenv("BIZINTEL_LLM_PROVIDER", "gemini")
    ).lower()

    if selected_provider == "openai":
        return ChatOpenAI(
            model=model or os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
            temperature=temperature,
        )

    return ChatGoogleGenerativeAI(
        model=model or os.getenv("GEMINI_MODEL", "gemini-2.5-flash"),
        temperature=temperature,
    )