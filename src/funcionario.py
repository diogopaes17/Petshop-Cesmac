from database import conexao
import getpass

## CADASTRO FUNCIONARIO

def entrada():
    login = input("Digite seu login: ").strip()
    senha = getpass.getpass("Digite sua senha: ").strip()

    conn = conexao()
    if conn:
        cursor = conn.cursor()
        cursor.execute(
            "SELECT * FROM funcionario WHERE login = %s AND senha = %s",
            (login, senha)
        )
        funcionario = cursor.fetchone()
        cursor.close()
        conn.close()
        if funcionario:
            print(f"Bem-vindo, {funcionario[1]}!")
            return True
        else:
            print("Login ou senha incorretos.")
            return False

def cadastro():
    nome = input("Digite seu nome: ").strip()
    login = input("Escolha um login: ").strip()
    senha = getpass.getpass("Escolha uma senha: ").strip()

    conn = conexao()
    if conn:
        cursor = conn.cursor()
        try:
            cursor.execute(
                "INSERT INTO funcionario (nome, login, senha) VALUES (%s, %s, %s)",
                (nome, login, senha)
            )
            conn.commit()
            print("Funcionário cadastrado com sucesso!")
        except Exception as erro:
            print(f"Erro ao cadastrar: {erro}")
            conn.rollback()
        finally:
            cursor.close()
            conn.close()
