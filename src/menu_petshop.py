from cliente import cadastro_cliente, lista_clientes
from animal import cadastro_animal, remover_animal
from produto import lista_produtos
from venda import compra


# MENU PRINCIAPAL

def menu_petshop():
    while True:
        print("\n===== SISTEMA PET SHOP =====")
        print("1 - Cadastrar cliente")
        print("2 - Listar clientes")
        print("3 - Cadastrar animal (Cliente existente)")
        print("4 - Remover animal")
        print("5 - Listar produtos")
        print("6 - Fazer compra")
        print("0 - Voltar ao menu inicial")
        opcao = input("Escolha: ").strip()

        if opcao == "1":
            cadastro_cliente()
        elif opcao == "2":
            lista_clientes()
        elif opcao == "3":
            cadastro_animal()
        elif opcao == "4":
            remover_animal()
        elif opcao == "5":
            lista_produtos()
        elif opcao == "6":
            compra()
        elif opcao == "0":
            print("Voltando ao menu inicial...")
            break
        else:
            print("Opção inválida.\n")
