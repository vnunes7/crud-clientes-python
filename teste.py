from database import conectar

try:
    conexao = conectar()
    print('Conexao bem sucedida!')
    conexao.close()
except Exception as e:
    print(f"Erro ao conectar: {e}")
