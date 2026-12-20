# Exercício 4.1 — API REST de tarefas

Edvard Rodrigo Sousa Correa · IDP-TD 2026 · FastAPI e Uvicorn

A API permite criar, consultar, listar e atualizar tarefas em [localhost:8000](http://localhost:8000/docs). Cada tarefa tem um identificador numérico, um título e um indicador de conclusão.

## Como executar no Windows

Na pasta do projeto, use Python 3.12 e execute no PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m unittest -v
.\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Acesse a [documentação interativa](http://localhost:8000/docs) para experimentar as rotas. Use Ctrl+C no terminal para parar o servidor.

## Contrato

| Método e rota | Função | Resposta |
|---|---|---|
| GET `/health` | Verificar se o servidor responde | 200 com `{"status":"ok"}` |
| POST `/tarefas` | Criar com `{"titulo":"estudar APIs"}` | 201 com `{"id":1,"titulo":"estudar APIs","concluida":false}` na primeira criação |
| GET `/tarefas/1` | Buscar a primeira tarefa | 200 com a tarefa ou 404 |
| GET `/tarefas` | Listar por ordem de criação | 200 com uma lista, inicialmente `[]` |
| PUT `/tarefas/1` | Substituir os dados com `{"titulo":"estudar APIs REST","concluida":true}` | 200 com o mesmo ID e os dois campos atualizados ou 404 |

## Decisões e validação

O [código](app/main.py) usa FastAPI para validar os campos e gerar a documentação. Um dicionário em memória associa cada ID à respectiva tarefa. Como não há exclusão, o tamanho da coleção mais um fornece o próximo ID. Execute apenas um processo. Reiniciar apaga os dados e reinicia a sequência em 1.

A busca é compartilhada pelo GET e pelo PUT para impedir que uma atualização crie uma tarefa inexistente. Os [testes](test_api.py) usam um cliente isolado. As [dependências](requirements.txt) incluem o cliente HTTP dos testes.

Para a [avaliação do tutorial](https://github.com/alexlopespereira/idp_governodigital/blob/main/exercicios/tutorial_4.1.md), inicie o servidor com a lista vazia. Em outro terminal, na mesma pasta, execute `autograde validar 4.1`. O [marcador](.autograde-exercise) identifica a atividade.
