import sqlite3
from contextlib import closing

def fazer_login(usuario, senha):
    """Confere as credenciais sem interpolar valores na consulta SQL."""
    if not isinstance(usuario, str) or not isinstance(senha, str):
        return "Acesso Negado."
    if not usuario or not senha:
        return "Acesso Negado."

    with closing(sqlite3.connect("banco_de_dados.db")) as conexao:
        cursor = conexao.cursor()
        cursor.execute(
            "SELECT 1 FROM usuarios WHERE username = ? AND password = ? LIMIT 1",
            (usuario, senha),
        )
        resultado = cursor.fetchone()

    return "Acesso Permitido!" if resultado else "Acesso Negado."
