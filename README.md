# Exercício 4.1 — API REST de uma aplicação de TODO list (POST/GET/PUT)

**Aluno:** Carlos Vinícius do Carmo Araújo
**Disciplina:** IDP-TD 2026
**Framework usado:** FastAPI + Uvicorn

---

## O que esta API faz

API REST que serve de **backend de uma aplicação de TODO list** — gerencia
**tarefas** (`{id, titulo, concluida}`), com armazenamento em memória, rodando em
`http://localhost:8000`. Implementa POST (criar), GET (ler) e
PUT (atualizar), seguindo o contrato do [tutorial_4.1.md](https://github.com/alexlopespereira/idp_governodigital/blob/main/exercicios/tutorial_4.1.md#3-contrato-da-api-obrigatório--o-autograder-depende-disto).

## Estrutura

- [app/main.py](app/main.py) — implementação da API
- [requirements.txt](requirements.txt) — dependências (`fastapi`, `uvicorn`)
- [`.autograde-exercise`](.autograde-exercise) — marcador do autograder (conteúdo: `4.1`)

## Como rodar

```bash
pip install -r requirements.txt
uvicorn app.main:app --port 8000
```

## Como validar

Com a API rodando (recém-reiniciada, store vazio), em outro terminal dentro do repo:

```bash
autograde validar 4.1
```

## Endpoints

| Método | Rota | Descrição |
|---|---|---|
| GET | `/health` | liveness — `{"status":"ok"}` |
| POST | `/tarefas` | cria tarefa a partir de `{"titulo": "..."}` |
| GET | `/tarefas/{id}` | lê uma tarefa (404 se não existe) |
| GET | `/tarefas` | lista todas |
| PUT | `/tarefas/{id}` | atualiza `titulo` e `concluida` |

## Decisões de implementação

O FastAPI define as rotas, e os modelos do Pydantic validam os campos recebidos no POST e no PUT. O Uvicorn executa a aplicação.

O dicionário `tarefas` usa o ID como chave. O contador `proximo_id` começa em 1 e avança a cada criação. Cada nova tarefa recebe `concluida = False`. Reiniciar a API limpa o dicionário e reinicia a contagem, como exige o tutorial.

A consulta e a atualização verificam se o ID existe. Se a tarefa estiver ausente, a API usa `HTTPException` para responder com o status 404.
