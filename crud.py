from database import conectar

## Inserindo Cliente
def inserir_cliente(nome, email, telefone=None):
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""INSERT INTO clientes (nome, email, telefone) 
                       VALUES (%s, %s, %s)
                    """, (nome, email, telefone))

    conexao.commit()
    cursor.close()
    conexao.close()
    print(f"Cliente {nome} inserido com sucesso!")


def listar_clientes():
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("SELECT * FROM clientes")
    clientes = cursor.fetchall()
    cursor.close()
    conexao.close()
    for cliente in clientes:
        print(cliente)
    return clientes

def exibir_cliente_especifico(id):
    exibindo = clientes_especifico(id)
    print(exibindo)

def clientes_especifico(id):
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("SELECT * FROM clientes WHERE id = %s",(id,))
    clientes = cursor.fetchone()
    cursor.close()
    conexao.close()
    return clientes

def atualizar_cliente(id, nome=None, email=None, telefone=None):
    conexao = conectar()
    cursor = conexao.cursor()

    campos = []
    valores = []

    if nome:
        campos.append("nome = %s")
        valores.append(nome)
    if email:
        campos.append("email = %s")
        valores.append(email)
    if telefone:
        campos.append("telefone = %s")
        valores.append(telefone)
    if not campos:
        print(f"Nenhum campo para atualizar")
        return
    valores.append(id)

    sql = f"UPDATE clientes SET {', '.join(campos)} WHERE id = %s"
    cursor.execute(sql, valores)
    conexao.commit()
    cursor.close()
    conexao.close()
    print(f"Cliente atualizado com sucesso!")

def deletar_cliente(id):
    conexao = conectar()
    cursor = conexao.cursor()

    nome_cliente = clientes_especifico(id)[1]
    sql = f"DELETE FROM clientes WHERE id = %s"
    cursor.execute(sql, (id,))
    conexao.commit()
    cursor.close()
    conexao.close()
    print(f"Cliente ID: [{id}] - {nome_cliente}, deletado com sucesso!")

