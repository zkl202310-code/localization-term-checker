import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()


def get_client() -> OpenAI:
    api_key = os.getenv("DEEPSEEK_API_KEY")
    if not api_key:
        raise ValueError(".env ファイルに DEEPSEEK_API_KEY が設定されていません")
    return OpenAI(api_key=api_key, base_url="https://api.deepseek.com")


def call_llm(prompt: str, system: str = "") -> str:
    client = get_client()
    messages = []
    if system:
        messages.append({"role": "system", "content": system})
    messages.append({"role": "user", "content": prompt})

    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=messages,
        temperature=0.1,
    )
    return response.choices[0].message.content
