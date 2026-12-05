import hashlib
import sqlite3

def fazer_login(usuario, senha):
    conexao = sqlite3.connect('banco_de_dados.db')
    curso = conexao.cursor()
    # Hash da senha fornecida para comparação com o hash armazenado
    senha_bash = hashlib.sha256(senha.encode()).hexdigest()

    query = "SELECT * FROM usuarios WHARE username = ? AND password_hash = ?"
    curso.execute(query, (usuario, senha_bash))
    resultado = curso.fetchone()
    conexao.close()

    return "Acesso Permitido" if resultado else "Acesso Negado"    