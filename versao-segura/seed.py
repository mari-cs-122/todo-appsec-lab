from werkzeug.security import generate_password_hash

from app import conectar

conexao = conectar()
with conexao.cursor() as cursor:
    for nome, senha in [("alice", "alice123"), ("bob", "bob123")]:
        cursor.execute(
            "INSERT INTO usuarios (username, senha) VALUES (%s, %s)",
            (nome, generate_password_hash(senha)),
        )
    for tarefa in [
        (1, "Estudar Flask", "Ler sobre rotas"),
        (1, "Comprar café", "Para a semana"),
        (2, "Segredo do Bob", "Só o Bob deveria ver isto"),
        (2, "Pagar contas", "Vence sexta"),
    ]:
        cursor.execute(
            "INSERT INTO tarefas (usuario_id, titulo, descricao) VALUES (%s, %s, %s)",
            tarefa,
        )
conexao.close()
print("Dados criados!")
