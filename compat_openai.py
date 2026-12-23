import httpx

from provedores.base import ChaveInvalida, FalhaAPI, LimiteMomentaneo, Provedor, SemCreditos


class ProvedorCompatOpenAI(Provedor):
    def __init__(self, nome, url_base, modelo, chave=None, timeout=60, transporte=None):
        self.nome = nome
        self.url = url_base.rstrip("/") + "/chat/completions"
        self.modelo = modelo
        self.chave = chave
        self.cliente = httpx.Client(timeout=timeout, transport=transporte)

    def gerar(self, mensagens):
        cabecalhos = {"Authorization": f"Bearer {self.chave}"} if self.chave else {}
        try:
            resposta = self.cliente.post(
                self.url,
                headers=cabecalhos,
                json={"model": self.modelo, "messages": mensagens},
            )
        except httpx.RequestError as erro:
            raise FalhaAPI(f"{self.nome} não respondeu: {erro}") from erro

        if resposta.is_error:
            raise self.traduzir_erro(resposta)

        try:
            return resposta.json()["choices"][0]["message"]["content"]
        except (ValueError, KeyError, IndexError) as erro:
            raise FalhaAPI(f"{self.nome} respondeu num formato inesperado") from erro

    def traduzir_erro(self, resposta):
        status = resposta.status_code
        detalhe = f"{self.nome} deu erro {status}: {resposta.text[:200]}"
        if status in (401, 403):
            return ChaveInvalida(detalhe)
        if status == 402:
            return SemCreditos(detalhe)
        if status == 429:
            if "quota" in resposta.text or "credit" in resposta.text:
                return SemCreditos(detalhe)
            return LimiteMomentaneo(detalhe)
        return FalhaAPI(detalhe)
