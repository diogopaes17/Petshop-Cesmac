from database import conexao

# LISTA DE ANIMAIS
def lista_animais():
    conn = conexao()
    if not conn:
        print("Erro na conexão ao listar animais.")
        return

    cursor = conn.cursor()
    try:
        cursor.execute("""
            SELECT a.id, a.nome, a.raca, a.idade, c.nome
            FROM animal a
            JOIN cliente c ON a.cliente_id = c.id
            ORDER BY a.id
        """)
        animais = cursor.fetchall()

        print("\n=== LISTA DE ANIMAIS ===")
        if not animais:
            print("Nenhum animal cadastrado.")
            return

        for indice in animais:
            print(
                f"ID: {indice[0]}, Nome: {indice[1]}, Raça: {indice[2]}, "
                f"Idade: {indice[3]}, Dono: {indice[4]}"
            )

    except Exception as erro:
        print(f"Erro ao listar animais: {erro}")

    finally:
        cursor.close()
        conn.close()


## CADASTRO DE ANIMAIS
def cadastro_animal():
    cliente_id = input("Digite o ID do cliente dono do animal: ").strip()
    nome = input("Nome do animal: ").strip()
    raca = input("Raça: ").strip()
    idade = input("Idade (em anos): ").strip()

    conn = conexao()
    if conn:
        cursor = conn.cursor()
        try:
            cursor.execute(
                "INSERT INTO animal (nome, raca, idade, cliente_id) VALUES (%s, %s, %s, %s)",
                (nome, raca, idade, cliente_id)
            )

            # Atualiza o número de animais do cliente 
            cursor.execute(
                "UPDATE cliente SET quantidade_animais = quantidade_animais + 1 WHERE id = %s",
                (cliente_id,)
            )

            conn.commit()
            print("Animal cadastrado com sucesso!")

        except Exception as erro:
            print(f"Erro ao cadastrar animal: {erro}")
            conn.rollback()

        finally:
            cursor.close()
            conn.close()


def remover_animal():
    # Mostra a lista ANTES de remover
    lista_animais()

    animal_id = input("\nDigite o ID do animal que deseja remover: ").strip()

    conn = conexao()
    if conn:
        cursor = conn.cursor()
        try:
            # Verifica se o animal existe
            cursor.execute("SELECT nome, cliente_id FROM animal WHERE id = %s", (animal_id,))
            animal = cursor.fetchone()

            if not animal:
                print("Animal não encontrado. Voltando ao menu.")
                return

            nome_animal_banco = animal[0]
            cliente_id = animal[1]

            # Confirma o nome
            nome_digitado = input("Digite o nome do animal para confirmar a remoção: ").strip()

            if nome_digitado.lower() != nome_animal_banco.lower():
                print("Nome não confere. Operação cancelada.")
                return

            # Remove o animal
            cursor.execute("DELETE FROM animal WHERE id = %s", (animal_id,))

            # Atualiza número de animais do cliente
            cursor.execute("""
                UPDATE cliente
                SET quantidade_animais = quantidade_animais - 1
                WHERE id = %s AND quantidade_animais > 0
            """, (cliente_id,))

            conn.commit()
            print("\nAnimal removido com sucesso!")

            # Mostra lista atualizada
            lista_animais()

        except Exception as erro:
            print(f"Erro ao remover animal: {erro}")
            conn.rollback()
        finally:
            cursor.close()
            conn.close()


