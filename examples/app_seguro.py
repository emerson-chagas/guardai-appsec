"""
VERSAO CORRIGIDA de app.py

A mesma funcao de login, agora sem a falha de SQL Injection.
A correcao e usar CONSULTA PARAMETRIZADA: os valores digitados pela pessoa
viajam separados do comando SQL, entao nao conseguem mudar a logica da consulta.
"""

import sqlite3


def criar_banco():
    conexao = sqlite3.connect(":memory:")
    cursor = conexao.cursor()
    cursor.execute("CREATE TABLE usuarios (usuario TEXT, senha TEXT)")
    cursor.execute("INSERT INTO usuarios VALUES ('emerson', 'minha_senha')")
    conexao.commit()
    return conexao


def login(conexao, usuario, senha):
    cursor = conexao.cursor()

    # CORRECAO: o '?' e um espaco reservado. Os valores vao no segundo
    # argumento do execute, tratados como dado, nunca como parte do comando.
    query = "SELECT * FROM usuarios WHERE usuario = ? AND senha = ?"
    cursor.execute(query, (usuario, senha))
    return cursor.fetchone()


if __name__ == "__main__":
    banco = criar_banco()

    print("Login correto :", login(banco, "emerson", "minha_senha"))
    print("Senha errada  :", login(banco, "emerson", "chute"))

    # A mesma entrada maliciosa agora NAO passa: retorna None.
    print("SQL Injection :", login(banco, "emerson", "qualquer' OR '1'='1"))
