from database import conexao

## CADASTRO DE CLIENTE

def cadastro_cliente():
    nome = input("Digite o nome do cliente: ").strip()
    telefone = input("Digite o telefone do cliente: ").strip()
    quantidade_animais = 0

    conn = conexao()
    if conn:
        cursor = conn.cursor()
        try:
            cursor.execute(
                "INSERT INTO cliente (nome, telefone, quantidade_animais) VALUES (%s, %s, %s)",
                (nome, telefone, quantidade_animais)
            )
            conn.commit()
            print("Cliente cadastrado com sucesso!")
        except Exception as erro:
            print(f"Erro ao cadastrar cliente: {erro}")
            conn.rollback()
        finally:
            cursor.close()
            conn.close()

def lista_clientes():
    conn = conexao()
    if conn:
        cursor = conn.cursor()
        try:
            cursor.execute("SELECT id, nome, telefone, quantidade_animais FROM cliente ORDER BY id")
            clientes = cursor.fetchall()
            if clientes:
                print("\n=== LISTA DE CLIENTES ===")
                for indice in clientes:
                    print(f"ID: {indice[0]}, Nome: {indice[1]}, Telefone: {indice[2]}, Quantidade de animais: {indice[3]}")
            else:
                print("Nenhum cliente cadastrado.")
        except Exception as erro:
            print(f"Erro ao listar clientes:, {erro}")
        finally:
            cursor.close()
            conn.close()
