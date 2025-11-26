from funcionario import entrada, cadastro
from menu_petshop import menu_petshop


## MENU INICIAL

def menu_inicial():
    while True:
        print("\n=== MENU INICIAL ===")
        print("1 - Entrar")
        print("2 - Cadastrar funcionario")
        print("3 - Sair")
        opcao = input("Escolha: ").strip()

        if opcao == "1":
            if entrada():
                menu_petshop()
        elif opcao == "2":
            cadastro()
        elif opcao == "3":
            print("Saindo... Até mais!")
            break
        else:
            print("Opção inválida.\n")

if __name__ == "__main__":
    menu_inicial()
