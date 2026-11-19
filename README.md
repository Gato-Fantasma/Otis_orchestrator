# Otis_orchestrator

Orquestrador de IAs: junta várias IAs (Claude, ChatGPT, Gemini, Grok...) numa interface só e decide pra qual delas vai cada mensagem. Quem decide é a **BMO**, uma IA local (Ollama) que encaminha os pedidos e responde sozinha o que é simples.

> **Status:** Fase 0 — teste de viabilidade. Por enquanto é um script no terminal que decide entre a BMO e o Gemini.

---

## ▶️ Rodar (dia a dia)

Com tudo já instalado, são só 3 passos. Abra o PowerShell na pasta do projeto:

```powershell
# 1. Ativar o ambiente virtual (aparece "(ambient_ot)" no começo da linha)
.\ambient_ot\Scripts\Activate.ps1

# 2. Conferir se o Ollama está rodando (precisa listar pelo menos um modelo)
ollama list

# 3. Rodar
python fase0.py
```

Digite `sair` para encerrar. Para desativar o ambiente virtual: `deactivate`.

> O Ollama costuma iniciar sozinho com o Windows (ícone perto do relógio). Se o `ollama list` der erro de conexão, abra o app do Ollama.

---

## 🛠️ Instalação (só na primeira vez)

### Pré-requisitos

- **Python 3.10 ou mais novo** — `python --version`
- **Ollama** — baixar em [ollama.com](https://ollama.com) ou `winget install Ollama.Ollama`
- **Chave da API do Gemini** (grátis) — [aistudio.google.com](https://aistudio.google.com) → *Get API key* → *Create API key*

### Passo a passo

```powershell
# 1. Clonar o projeto e entrar na pasta
git clone <url-do-repositorio>
cd Otis_orchestrator

# 2. Liberar scripts no PowerShell (uma vez por usuário do Windows)
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# 3. Criar e ativar o ambiente virtual
python -m venv ambient_ot
.\ambient_ot\Scripts\Activate.ps1

# 4. Instalar as dependências
pip install -r requirements.txt

# 5. Baixar o modelo da BMO
ollama pull llama3.2:3b
```

### 6. Criar o arquivo `.env`

Na raiz do projeto (mesma pasta do `fase0.py`), crie um arquivo chamado `.env`:

```
GEMINI_API_KEY=sua_chave_aqui
GEMINI_MODELO=nome-do-modelo
OLLAMA_MODELO=llama3.2:3b
```

- Sem aspas e sem espaços em volta do `=`.
- `GEMINI_MODELO`: os modelos mudam com frequência. Para ver os disponíveis, rode `python listar_modelos.py` e escolha um com **flash** no nome (evite `-preview` e `-exp`).
- `OLLAMA_MODELO`: o nome exato que aparece na coluna NAME do `ollama list`.

> ⚠️ O `.env` guarda a sua chave e **nunca** vai para o GitHub (está no `.gitignore`). Crie pelo VS Code: pelo Bloco de Notas ele pode virar `.env.txt`.

---

## ❓ Problemas comuns

| Erro | Causa | Solução |
| --- | --- | --- |
| `Activate.ps1 não pode ser carregado...` | PowerShell bloqueando scripts | Passo 2 da instalação |
| `python fase0.py` não mostra nada | Arquivo não foi salvo | `Ctrl+S` no VS Code. Confira com `Get-Content fase0.py` |
| `GEMINI_API_KEY não encontrada` | `.env` não existe ou está na pasta errada | Passo 6. Confira com `Get-ChildItem -Force` |
| `ConnectError` no Ollama | Ollama desligado | Abra o app do Ollama |
| `404` em `localhost:11434` | Modelo não baixado ou nome errado | `ollama list` e ajuste `OLLAMA_MODELO` no `.env` |
| `400` ou `403` no Gemini | Chave errada | Confira a chave no `.env` |
| `404` no Gemini | Modelo desligado pelo Google | `python listar_modelos.py` e ajuste `GEMINI_MODELO` |
| `ModuleNotFoundError: httpx` | Ambiente virtual não ativado | `.\ambient_ot\Scripts\Activate.ps1` |

---

## 📁 Arquivos

| Arquivo | Para que serve |
| --- | --- |
| `fase0.py` | Script da Fase 0: a BMO classifica a mensagem e responde ou manda pro Gemini, com fallback |
| `listar_modelos.py` | Ferramenta de desenvolvimento: lista os modelos do Gemini disponíveis para a sua chave |
| `requirements.txt` | Bibliotecas Python do projeto (`pip install -r requirements.txt`) |
| `.env` | Suas chaves e configurações (local, fora do Git) |
