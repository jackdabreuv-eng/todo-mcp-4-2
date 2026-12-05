# Todo MCP - Exercicio 4.2 
 
MCP server em stdio com tools criar_tarefa e listar_tarefas consumindo a API REST do Exercicio 4.1 em http://localhost:8000. 
 
## Reflexao 
 
O MCP escondeu do agente os detalhes de transporte e protocolo da API REST - como URL base, endpoints, metodos HTTP e estrutura de payloads - expondo apenas ferramentas tipadas com seus argumentos. 
 
## Como rodar 
 
```bash 
pip install -r requirements.txt 
python cliente_teste.py 
```

## Contrato das Tools

- criar_tarefa(titulo: str) -> dict: envia POST /tarefas em http://localhost:8000
- listar_tarefas() -> list: envia GET /tarefas em http://localhost:8000
