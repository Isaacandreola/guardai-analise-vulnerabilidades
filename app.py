"""Login de laboratório com consulta parametrizada contra SQL Injection.

Use somente para estudo local. Os dados são fictícios e ficam em memória;
este exemplo não é uma implementação de autenticação para produção.
"""

import sqlite3


def create_demo_database() -> sqlite3.Connection:
    connection = sqlite3.connect(":memory:")
    connection.execute(
        "CREATE TABLE users (username TEXT NOT NULL, password TEXT NOT NULL)"
    )
    connection.execute(
        "INSERT INTO users (username, password) VALUES (?, ?)",
        ("aluna-demo", "senha-de-laboratorio"),
    )
    return connection


def login(connection: sqlite3.Connection, username: str, password: str) -> bool:
    # Consulta parametrizada: os valores são enviados separados da instrução SQL.
    query = (
        "SELECT 1 FROM users "
        "WHERE username = ? AND password = ?"
    )
    return connection.execute(query, (username, password)).fetchone() is not None


def main() -> None:
    print("Laboratório local de SQL Injection — use somente dados fictícios.")
    print("Conta de demonstração: aluna-demo / senha-de-laboratorio")
    connection = create_demo_database()
    username = input("Usuário: ")
    password = input("Senha: ")
    print("Login aceito." if login(connection, username, password) else "Login recusado.")


if __name__ == "__main__":
    main()
