from abc import ABC, abstractmethod


class ErroProvedor(Exception):
    """Pai de todos os erros que um provedor pode dar."""


class LimiteMomentaneo(ErroProvedor):
    """Muitas requisições em pouco tempo. Esperar e tentar de novo."""


class SemCreditos(ErroProvedor):
    """O saldo da chave acabou. O usuário precisa agir."""


class ChaveInvalida(ErroProvedor):
    """Chave errada, expirada ou ausente."""


class FalhaAPI(ErroProvedor):
    """Provedor fora do ar, timeout ou erro interno."""


class Provedor(ABC):
    nome = "provedor"

    @abstractmethod
    def gerar(self, mensagens):
        """Recebe a conversa e devolve o texto da resposta.

        mensagens é uma lista no formato:
        [{"role": "user", "content": "oi"}, {"role": "assistant", "content": "olá!"}]
        """
