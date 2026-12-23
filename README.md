# To-Do AppSec Lab

Laboratório em Flask + MariaDB/MySQL com a mesma aplicação em duas versões: vulnerável e corrigida.

> ⚠️ A versão vulnerável tem falhas intencionais. Rode somente na sua máquina.

## Falhas e correções

| Falha | Como explorar | Correção |
|---|---|---|
| SQL Injection (CWE-89) | Buscar `' OR 1=1 #` ou usar `UNION SELECT` | Consulta parametrizada |
| IDOR (CWE-639) | Logado como alice, acessar `/tarefa/3` | Verificação de `usuario_id` no servidor |
| Senha em texto puro (CWE-256) | Ler a tabela `usuarios` | Hash com salt (scrypt) |

## Como rodar

    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt

Versão vulnerável (porta 5000), com os usuários alice/alice123 e bob/bob123:

    sudo mysql < versao-vulneravel/database.sql
    python versao-vulneravel/app.py

Versão segura (porta 5001), com os mesmos usuários:

    sudo mysql < versao-segura/database.sql
    python versao-segura/seed.py
    python versao-segura/app.py

## Evidências

### SQL Injection: antes
![Ataque mostrando tarefas de outro usuário](prints/antes.png)

### SQL Injection: depois
![Ataque bloqueado](prints/depois.png)

## Limitações conhecidas

Fora do escopo deste laboratório: proteção CSRF, limite de tentativas de login e credenciais do banco fora do código.
