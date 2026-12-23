import secrets

import pymysql
from flask import Flask, redirect, render_template_string, request, session

app = Flask(__name__)
app.secret_key = secrets.token_hex(32)


def conectar():
    # Credenciais fixas só para o laboratório local
    return pymysql.connect(
        host="localhost",
        user="app_vuln",
        password="SenhaLab_123!",
        database="todo_vulneravel",
        charset="utf8mb4",
        cursorclass=pymysql.cursors.DictCursor,
        autocommit=True,
    )


FORMULARIO = """
<!doctype html>
<meta charset="utf-8">
<h1>{{ titulo }}</h1>
<p>{{ mensagem }}</p>
<form method="post">
  <input name="username" placeholder="Usuário" maxlength="50" required>
  <input name="senha" type="text" placeholder="Senha" maxlength="100" required>
  <button>{{ titulo }}</button>
</form>
<a href="/login">Entrar</a> | <a href="/cadastro">Cadastrar</a>
"""

TAREFAS = """
<!doctype html>
<meta charset="utf-8">
<h1>Tarefas de {{ nome }}</h1>
<a href="/sair">Sair</a>
<form method="get">
  <input name="q" value="{{ termo }}" placeholder="Buscar por título">
  <button>Buscar</button>
</form>
<ul>
  {% for t in tarefas %}
    <li>#{{ t.id }} <a href="/tarefa/{{ t.id }}"><b>{{ t.titulo }}</b></a>: {{ t.descricao }}</li>
  {% else %}
    <li>Nenhuma tarefa encontrada.</li>
  {% endfor %}
</ul>
<h2>Nova tarefa</h2>
<form method="post" action="/nova">
  <input name="titulo" placeholder="Título" maxlength="100" required>
  <input name="descricao" placeholder="Descrição">
  <button>Adicionar</button>
</form>
"""


@app.route("/")
def inicio():
    if "usuario_id" not in session:
        return redirect("/login")
    termo = request.args.get("q", "")
    conexao = conectar()
    with conexao.cursor() as cursor:
        # FALHA INTENCIONAL (SQL Injection): o texto digitado entra direto no SQL
        sql = (
            "SELECT id, titulo, descricao FROM tarefas "
            f"WHERE usuario_id = {session['usuario_id']} "
            f"AND titulo LIKE '%{termo}%'"
        )
        cursor.execute(sql)
        tarefas = cursor.fetchall()
    conexao.close()
    return render_template_string(
        TAREFAS, nome=session["username"], tarefas=tarefas, termo=termo
    )


@app.route("/nova", methods=["POST"])
def nova():
    if "usuario_id" not in session:
        return redirect("/login")
    conexao = conectar()
    with conexao.cursor() as cursor:
        cursor.execute(
            "INSERT INTO tarefas (usuario_id, titulo, descricao) VALUES (%s, %s, %s)",
            (session["usuario_id"], request.form["titulo"], request.form["descricao"]),
        )
    conexao.close()
    return redirect("/")


@app.route("/cadastro", methods=["GET", "POST"])
def cadastro():
    mensagem = ""
    if request.method == "POST":
        conexao = conectar()
        try:
            with conexao.cursor() as cursor:
                # FALHA INTENCIONAL: a senha é gravada em texto puro
                cursor.execute(
                    "INSERT INTO usuarios (username, senha) VALUES (%s, %s)",
                    (request.form["username"], request.form["senha"]),
                )
            return redirect("/login")
        except pymysql.err.IntegrityError:
            mensagem = "Esse usuário já existe."
        finally:
            conexao.close()
    return render_template_string(FORMULARIO, titulo="Cadastrar", mensagem=mensagem)


@app.route("/login", methods=["GET", "POST"])
def login():
    mensagem = ""
    if request.method == "POST":
        conexao = conectar()
        with conexao.cursor() as cursor:
            cursor.execute(
                "SELECT id, username FROM usuarios WHERE username = %s AND senha = %s",
                (request.form["username"], request.form["senha"]),
            )
            usuario = cursor.fetchone()
        conexao.close()
        if usuario:
            session.clear()
            session["usuario_id"] = usuario["id"]
            session["username"] = usuario["username"]
            return redirect("/")
        mensagem = "Usuário ou senha inválidos."
    return render_template_string(FORMULARIO, titulo="Entrar", mensagem=mensagem)


@app.route("/sair")
def sair():
    session.clear()
    return redirect("/login")


DETALHE = """
<!doctype html>
<meta charset="utf-8">
<h1>{{ t.titulo }}</h1>
<p>{{ t.descricao }}</p>
<form method="post" action="/tarefa/{{ t.id }}/excluir">
  <button>Excluir</button>
</form>
<a href="/">Voltar</a>
"""


@app.route("/tarefa/<int:tarefa_id>")
def ver(tarefa_id):
    if "usuario_id" not in session:
        return redirect("/login")
    conexao = conectar()
    with conexao.cursor() as cursor:
        # FALHA INTENCIONAL (IDOR): não verifica quem é o dono da tarefa
        cursor.execute("SELECT * FROM tarefas WHERE id = %s", (tarefa_id,))
        tarefa = cursor.fetchone()
    conexao.close()
    if not tarefa:
        return "Tarefa não encontrada", 404
    return render_template_string(DETALHE, t=tarefa)


@app.route("/tarefa/<int:tarefa_id>/excluir", methods=["POST"])
def excluir(tarefa_id):
    if "usuario_id" not in session:
        return redirect("/login")
    conexao = conectar()
    with conexao.cursor() as cursor:
        # FALHA INTENCIONAL (IDOR): qualquer usuário logado exclui qualquer tarefa
        cursor.execute("DELETE FROM tarefas WHERE id = %s", (tarefa_id,))
    conexao.close()
    return redirect("/")


if __name__ == "__main__":
    # Somente na sua máquina: este app tem falhas de propósito
    app.run(host="127.0.0.1", port=5000)
