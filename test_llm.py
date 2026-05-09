# =========================
# FILE: test_llm.py
# =========================

from langchain_ollama import ChatOllama

llm = ChatOllama(
    model="phi3"
)

response = llm.invoke(
    "Hello"
)

print(
    response.content
)