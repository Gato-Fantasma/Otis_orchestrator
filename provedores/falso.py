from provedores.base import Provedor


class ProvedorFalso(Provedor):
    def __init__(self, *respostas, nome="falso"):
        self.nome = nome
        self.respostas = list(respostas) or ["resposta falsa"]
        self.recebidas = []

    def gerar(self, mensagens):
        self.recebidas.append(mensagens)
        if len(self.respostas) > 1:
            proxima = self.respostas.pop(0)
        else:
            proxima = self.respostas[0]
        if isinstance(proxima, Exception):
            raise proxima
        return proxima
