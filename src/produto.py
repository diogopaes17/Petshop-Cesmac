from database import conexao

## LISTA DE PRODUTOS

def lista_produtos():
    conn = conexao()
    if conn:
        cursor = conn.cursor()
        try:
            cursor.execute("SELECT id_produto, nome, preco FROM produto ORDER BY id_produto")
            produtos = cursor.fetchall()
            if produtos:
                print("\n=== LISTA DE PRODUTOS ===")
                for indice in produtos:
                    print(f"ID: {indice[0]}, Nome: {indice[1]}, Preço: R${indice[2]:.2f}")
                # Pergunta se quer atualizar algum produto
                atualizar = input("\nDeseja atualizar algum produto? (s/n): ").strip().lower()
                if atualizar == 's':
                    atualizar_produto()
            else:
                print("Nenhum produto cadastrado.")
        except Exception as erro:
            print(f"Erro ao listar produtos: {erro}")
        finally:
            cursor.close()
            conn.close()

## ATUALIZAÇÃO DE PRODUTO

def atualizar_produto():
    try:
        produto_id = int(input("Digite o ID do produto que deseja atualizar: ").strip())
        novo_preco = float(input("Digite o novo preço: ").strip())
    except ValueError:
        print("ID ou preço inválido.")
        return

    conn = conexao()
    if conn:
        cursor = conn.cursor()
        try:
            cursor.execute("UPDATE produto SET preco = %s WHERE id_produto = %s", (novo_preco, produto_id))
            if cursor.rowcount == 0:
                print("Produto não encontrado.")
            else:
                conn.commit()
                print("Produto atualizado com sucesso!")
                # Mostra a lista atualizada
                lista_produtos()
        except Exception as erro:
            print(f"Erro ao atualizar produto: {erro}")
            conn.rollback()
        finally:
            cursor.close()
            conn.close()