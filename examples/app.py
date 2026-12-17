"""
ARQUIVO DE LABORATORIO - CODIGO PROPOSITALMENTE VULNERAVEL

Exemplo usado para testar a skill de analise de vulnerabilidades do DIO Agent.
Contem uma falha de SQL Injection de proposito, para o agente encontrar,
explicar e ajudar a corrigir.

NAO use este padrao em producao. A versao corrigida esta em app_seguro.py.
Rode apenas em ambiente de laboratorio, com dados ficticios.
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

    # FALHA: a consulta e montada juntando o que a pessoa digitou.
    # Uma entrada como  ' OR '1'='1  no campo de senha quebra a logica
    # e faz o login passar sem a senha correta.
    query = (
        "SELECT * FROM usuarios "
        "WHERE usuario = '" + usuario + "' "
        "AND senha = '" + senha + "'"
    )

    cursor.execute(query)
    return cursor.fetchone()


if __name__ == "__main__":
    banco = criar_banco()

    # Login normal, com a senha certa.
    print("Login correto :", login(banco, "emerson", "minha_senha"))

    # Login com senha errada: deveria falhar (retornar None).
    print("Senha errada  :", login(banco, "emerson", "chute"))

    # Demonstracao da falha: sem saber a senha, a entrada maliciosa passa.
    print("SQL Injection :", login(banco, "emerson", "qualquer' OR '1'='1"))
