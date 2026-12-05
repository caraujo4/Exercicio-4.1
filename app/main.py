from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()


@app.get("/health")
def verificar_saude():
    return {"status": "ok"}


class TarefaIn(BaseModel):
    titulo: str

tarefas = {}
proximo_id = 1


@app.post("/tarefas", status_code=201)
async def criar_tarefa(dados: TarefaIn):
    global proximo_id

    tarefa = {"id": proximo_id, "titulo": dados.titulo, "concluida": False}
    tarefas[proximo_id] = tarefa
    proximo_id += 1

    return tarefa

@app.get("/tarefas")
def listar_tarefas():
    return list(tarefas.values())


@app.get("/tarefas/{id}")
def consultar_tarefa(id: int):
    if id not in tarefas:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    return tarefas[id]

class TarefaAtualizacao(TarefaIn):
    concluida: bool


@app.put("/tarefas/{id}")
async def atualizar_tarefa(id: int, dados: TarefaAtualizacao):
    if id not in tarefas:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")

    tarefas[id] = {
        "id": id,
        "titulo": dados.titulo,
        "concluida": dados.concluida,
    }
    return tarefas[id]    