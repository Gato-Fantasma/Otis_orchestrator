import httpx

import fase0


def erro_404(texto):
    pedido = httpx.Request("POST", "https://gemini.teste")
    resposta = httpx.Response(404, request=pedido, text="modelo não encontrado")
    raise httpx.HTTPStatusError("404 Not Found", request=pedido, response=resposta)


def erro_timeout(texto):
    raise httpx.ReadTimeout("The read operation timed out")


def desligado(texto):
    raise httpx.ConnectError("conexão recusada")


def rodar(monkeypatch, capsys, classificacao, bmo, gemini):
    entradas = iter(["uma pergunta", "sair"])
    monkeypatch.setattr("builtins.input", lambda _: next(entradas))
    monkeypatch.setattr(fase0, "GEMINI_CHAVE", "chave-de-teste")
    monkeypatch.setattr(fase0, "chamar_ollama", classificacao)
    monkeypatch.setitem(fase0.CHAMADAS, "bmo", bmo)
    monkeypatch.setitem(fase0.CHAMADAS, "gemini", gemini)
    fase0.main()
    return capsys.readouterr().out


def test_gemini_responde(monkeypatch, capsys):
    saida = rodar(monkeypatch, capsys, lambda t: "COMPLEXA", desligado, lambda t: "oi do gemini")
    assert "via gemini" in saida
    assert "fallback" not in saida


def test_gemini_com_404_cai_pra_bmo(monkeypatch, capsys):
    saida = rodar(monkeypatch, capsys, lambda t: "COMPLEXA", lambda t: "oi da bmo", erro_404)
    assert "fallback porque gemini falhou" in saida


def test_gemini_com_timeout_cai_pra_bmo(monkeypatch, capsys):
    saida = rodar(monkeypatch, capsys, lambda t: "COMPLEXA", lambda t: "oi da bmo", erro_timeout)
    assert "fallback porque gemini falhou" in saida


def test_bmo_falha_e_cai_pro_gemini(monkeypatch, capsys):
    saida = rodar(monkeypatch, capsys, lambda t: "SIMPLES", desligado, lambda t: "oi do gemini")
    assert "fallback porque bmo falhou" in saida


def test_bmo_desligada_nao_classifica(monkeypatch, capsys):
    saida = rodar(monkeypatch, capsys, desligado, desligado, lambda t: "oi do gemini")
    assert "BMO não conseguiu classificar" in saida
    assert "via gemini" in saida


def test_as_duas_falham_e_o_programa_continua(monkeypatch, capsys):
    saida = rodar(monkeypatch, capsys, lambda t: "COMPLEXA", desligado, erro_timeout)
    assert "Nenhuma IA conseguiu responder" in saida
