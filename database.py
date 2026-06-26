import psycopg2

def conectar():
    conexao = psycopg2.connect(
        host = "localhost",
        database = "bd_clientes",
        user = 'postgres',
        password = 'SUA_SENHA_AQUI',
    )
    return conexao