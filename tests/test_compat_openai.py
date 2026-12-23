import json

import httpx
import pytest

from provedores.base import ChaveInvalida, FalhaAPI, LimiteMomentaneo, Provedor, SemCreditos
from provedores.compat_openai import ProvedorCompatOpenAI

OI = [{"role": "user", "content": "oi"}]


def resposta_ok(texto):
    return httpx.Response(200, json={"choices": [{"message": {"role": "assistant", "content": texto}}]})


def criar(responder, chave=None):
    return ProvedorCompatOpenAI(
        nome="bmo",
        url_base="http://localhost:11434/v1/",
        modelo="llama3.2:3b",
        chave=chave,
        transporte=httpx.MockTransport(responder),
    )


def test_e_um_provedor():
    assert isinstance(criar(lambda pedido: resposta_ok("oi")), Provedor)


def test_devolve_o_texto_da_resposta():
    assert criar(lambda pedido: resposta_ok("Olá!")).gerar(OI) == "Olá!"


def test_monta_o_pedido_no_formato_openai():
    pedidos = []

    def responder(pedido):
        pedidos.append(pedido)
        return resposta_ok("ok")

    criar(responder).gerar(OI)
    pedido = pedidos[0]
    assert str(pedido.url) == "http://localhost:11434/v1/chat/completions"
    assert json.loads(pedido.content) == {"model": "llama3.2:3b", "messages": OI}
    assert "authorization" not in pedido.headers


def test_manda_a_chave_quando_tem():
    pedidos = []

    def responder(pedido):
        pedidos.append(pedido)
        return resposta_ok("ok")

    criar(responder, chave="sk-teste").gerar(OI)
    assert pedidos[0].headers["authorization"] == "Bearer sk-teste"


@pytest.mark.parametrize(
    "status, corpo, erro",
    [
        (401, {"error": {"message": "Incorrect API key"}}, ChaveInvalida),
        (403, {"error": {"message": "forbidden"}}, ChaveInvalida),
        (429, {"error": {"message": "Rate limit reached"}}, LimiteMomentaneo),
        (429, {"error": {"code": "insufficient_quota", "message": "You exceeded your current quota"}}, SemCreditos),
        (402, {"error": {"message": "Payment required"}}, SemCreditos),
        (404, {"error": {"message": 'model "llama9" not found'}}, FalhaAPI),
        (500, {"error": {"message": "internal error"}}, FalhaAPI),
    ],
)
def test_traduz_os_erros(status, corpo, erro):
    provedor = criar(lambda pedido: httpx.Response(status, json=corpo))
    with pytest.raises(erro):
        provedor.gerar(OI)


def test_ollama_desligado_vira_falha():
    def responder(pedido):
        raise httpx.ConnectError("conexão recusada")

    with pytest.raises(FalhaAPI):
        criar(responder).gerar(OI)


def test_timeout_vira_falha():
    def responder(pedido):
        raise httpx.ReadTimeout("The read operation timed out")

    with pytest.raises(FalhaAPI):
        criar(responder).gerar(OI)


def test_formato_estranho_vira_falha():
    with pytest.raises(FalhaAPI):
        criar(lambda pedido: httpx.Response(200, json={"oi": "?"})).gerar(OI)
