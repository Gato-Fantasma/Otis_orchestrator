import os
import sys
import time

import httpx
from dotenv import load_dotenv

load_dotenv()

CHAVE = os.getenv("GEMINI_API_KEY")


def testar(modelo):
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{modelo}:generateContent"
    inicio = time.perf_counter()
    try:
        resposta = httpx.post(
            url,
            headers={"x-goog-api-key": CHAVE},
            json={"contents": [{"parts": [{"text": "Responda apenas: ok"}]}]},
            timeout=180,
        )
    except httpx.TimeoutException:
        return f"{modelo}: sem resposta em {time.perf_counter() - inicio:.1f}s (timeout)"
    duracao = time.perf_counter() - inicio
    if resposta.is_error:
        return f"{modelo}: erro {resposta.status_code} em {duracao:.1f}s -> {resposta.text[:300]}"
    texto = resposta.json()["candidates"][0]["content"]["parts"][0]["text"]
    return f"{modelo}: respondeu em {duracao:.1f}s -> {texto.strip()}"


if __name__ == "__main__":
    for modelo in sys.argv[1:]:
        print(testar(modelo))