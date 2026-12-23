from langchain_openai import ChatOpenAI

llm = ChatOpenAI(
    model="qwen2.5-3b",
    base_url="http://127.0.0.1:8080/v1",
    api_key="not-needed",
    temperature=0,
    max_tokens=512,
)
