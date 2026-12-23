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

## Evidências

### SQL Injection (`' OR 1=1 #` — fuga de escopo nas tarefas)
* **Antes (porta 5000):**
  ![SQLi OR 1=1 antes](prints/sqli-or-antes.png)
* **Depois (porta 5001):**
  ![SQLi OR 1=1 depois](prints/sqli-or-depois.png)

### SQL Injection (`UNION SELECT` — leitura de utilizadores)
* **Antes (porta 5000):**
  ![SQLi UNION antes](prints/sqli-union-antes.png)
* **Depois (porta 5001):**
  ![SQLi UNION depois](prints/sqli-union-depois.png)

### IDOR (`/tarefa/3` — acesso direto a recurso de outro utilizador)
* **Antes (porta 5000):**
  ![IDOR antes](prints/idor-antes.png)
* **Depois (porta 5001):**
  ![IDOR depois](prints/idor-depois.png)

## Limitações conhecidas

Fora do escopo deste laboratório: proteção CSRF, limite de tentativas de login e credenciais do banco fora do código.
