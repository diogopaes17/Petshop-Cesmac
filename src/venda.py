from database import conexao
from produto import lista_produtos
from cliente import lista_clientes  

def compra():
    conn = conexao()
    if not conn:
        return

    cursor = conn.cursor()
    try:
        #  LISTA OS  CLIENTE
        print("\n=== CLIENTES CADASTRADOS ===")
        lista_clientes()

        cliente_id = input("\nDigite o ID do cliente: ").strip()
        cursor.execute("SELECT nome FROM cliente WHERE id = %s", (cliente_id,))
        cliente = cursor.fetchone()
        if not cliente:
            print("Cliente não encontrado.")
            return

        print(f"\nCliente selecionado: {cliente[0]}")

        #  LISTA OS PRODUTOS 
        print("\n=== PRODUTOS DISPONÍVEIS ===")
        lista_produtos()

        produto_id = input("\nDigite o ID do produto: ").strip()
        quantidade_str = input("Quantidade: ").strip()
        if not quantidade_str.isdigit() or int(quantidade_str) <= 0:
            print("Quantidade inválida. Voltando ao menu.")
            return
        quantidade = int(quantidade_str)

        # Buscar nome e preço do produto
        cursor.execute("SELECT nome, preco FROM produto WHERE id_produto = %s", (produto_id,))
        produto = cursor.fetchone()
        if not produto:
            print("Produto não encontrado.")
            return

        nome_produto = produto[0]
        preco_unit = float(produto[1])  
        total = preco_unit * quantidade

        # Pagamento
        while True:
            try:
                pagamento = float(input(f"\nTotal: R$ {total:.2f}. Quanto o cliente vai pagar? R$ ").strip())
                if pagamento < total:
                    print("Valor insuficiente. Digite novamente.")
                else:
                    troco = pagamento - total
                    print(f"Compra concluída! Troco: R$ {troco:.2f}")
                    break
            except ValueError:
                print("Valor inválido. Digite novamente.")

        # Registrar venda na tabela venda
        cursor.execute(
            "INSERT INTO venda (cliente_id, quantidade_produtos, preco) VALUES (%s, %s, %s) RETURNING cod_id",
            (cliente_id, quantidade, total)
        )
        venda_id = cursor.fetchone()[0]

        # Registrar produto na tabela associativa venda_produto
        cursor.execute(
            "INSERT INTO venda_produto (id_venda, id_produto, quantidade) VALUES (%s, %s, %s)",
            (venda_id, produto_id, quantidade)
        )

        conn.commit()

        # Mostrar resumo da compra (cliente e quantidade comprada)
        cursor.execute("""
            SELECT c.nome, vp.quantidade, p.nome, p.preco
            FROM venda v
            JOIN cliente c ON v.cliente_id = c.id
            JOIN venda_produto vp ON vp.id_venda = v.cod_id
            JOIN produto p ON vp.id_produto = p.id_produto
            WHERE v.cod_id = %s
        """, (venda_id,))
        resumo = cursor.fetchone()
        if resumo:
            print("\n=== RESUMO DA COMPRA ===")
            print(f"Cliente: {resumo[0]}")
            print(f"Produto: {resumo[2]}")
            print(f"Preço unitário: R$ {resumo[3]:.2f}")
            print(f"Quantidade comprada: {resumo[1]}")
            print(f"Total pago: R$ {total:.2f}")
            print(f"Troco: R$ {troco:.2f}")

    except Exception as erro:
        print(f"Erro ao processar a compra: {erro}")
        conn.rollback()
    finally:
        cursor.close()
        conn.close()