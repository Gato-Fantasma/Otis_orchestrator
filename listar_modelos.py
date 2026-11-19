import os
import httpx
from dotenv import load_dotenv

load_dotenv()

resposta = httpx.get(
    "https://generativelanguage.googleapis.com/v1beta/models",
    headers={"x-goog-api-key": os.getenv("GEMINI_API_KEY")},
)
resposta.raise_for_status()

for modelo in resposta.json()["models"]:
    if "generateContent" in modelo["supportedGenerationMethods"]:
        print(modelo["name"].removeprefix("models/"))