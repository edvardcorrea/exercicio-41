"""API local de tarefas do exercício 4.1."""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Lista de tarefas")


@app.get("/health")
async def health():
    return {"status": "ok"}


class NovaTarefa(BaseModel):
    titulo: str


class Atualizacao(NovaTarefa):
    concluida: bool


class Tarefa(Atualizacao):
    id: int


# Um único processo atende as requisições. Os dados duram até o reinício.
tarefas: dict[int, Tarefa] = {}


@app.post("/tarefas", status_code=201)
async def criar(dados: NovaTarefa) -> Tarefa:
    # Sem exclusões, os IDs são consecutivos. Não há espera entre ler e gravar.
    tarefa = Tarefa(id=len(tarefas) + 1, titulo=dados.titulo, concluida=False)
    tarefas[tarefa.id] = tarefa
    return tarefa


@app.get("/tarefas")
async def listar() -> list[Tarefa]:
    return list(tarefas.values())


def buscar(id: int) -> Tarefa:
    if id not in tarefas:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    return tarefas[id]


@app.get("/tarefas/{id}")
async def consultar(id: int) -> Tarefa:
    return buscar(id)


@app.put("/tarefas/{id}")
async def atualizar(id: int, dados: Atualizacao) -> Tarefa:
    buscar(id)
    tarefas[id] = Tarefa(id=id, titulo=dados.titulo, concluida=dados.concluida)
    return tarefas[id]
