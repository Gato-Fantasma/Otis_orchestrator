import pytest

from provedores.base import (
    ChaveInvalida,
    ErroProvedor,
    FalhaAPI,
    LimiteMomentaneo,
    Provedor,
    SemCreditos,
)


def test_nao_da_pra_criar_provedor_generico():
    with pytest.raises(TypeError):
        Provedor()


def test_provedor_sem_gerar_nao_funciona():
    class Incompleto(Provedor):
        pass

    with pytest.raises(TypeError):
        Incompleto()


def test_provedor_com_gerar_funciona():
    class Eco(Provedor):
        nome = "eco"

        def gerar(self, mensagens):
            return mensagens[-1]["content"]

    eco = Eco()
    assert eco.nome == "eco"
    assert eco.gerar([{"role": "user", "content": "oi"}]) == "oi"


@pytest.mark.parametrize("erro", [LimiteMomentaneo, SemCreditos, ChaveInvalida, FalhaAPI])
def test_todo_erro_e_um_erro_de_provedor(erro):
    with pytest.raises(ErroProvedor):
        raise erro("teste")
