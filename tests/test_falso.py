import pytest

from provedores.base import FalhaAPI, LimiteMomentaneo, Provedor
from provedores.falso import ProvedorFalso

OI = [{"role": "user", "content": "oi"}]


def test_e_um_provedor():
    assert isinstance(ProvedorFalso(), Provedor)


def test_resposta_padrao():
    assert ProvedorFalso().gerar(OI) == "resposta falsa"


def test_resposta_escolhida_e_nome():
    falso = ProvedorFalso("olá!", nome="gemini")
    assert falso.gerar(OI) == "olá!"
    assert falso.nome == "gemini"


def test_da_o_erro_escolhido():
    falso = ProvedorFalso(FalhaAPI("fora do ar"))
    with pytest.raises(FalhaAPI):
        falso.gerar(OI)


def test_segue_a_ordem_e_repete_a_ultima():
    falso = ProvedorFalso(LimiteMomentaneo("calma"), "agora foi")
    with pytest.raises(LimiteMomentaneo):
        falso.gerar(OI)
    assert falso.gerar(OI) == "agora foi"
    assert falso.gerar(OI) == "agora foi"


def test_guarda_o_que_recebeu():
    falso = ProvedorFalso()
    falso.gerar(OI)
    assert falso.recebidas == [OI]
