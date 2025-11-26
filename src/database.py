import psycopg2

def conexao():
    try:
        conn = psycopg2.connect(
            dbname="petshop_cesmac", 
            user="postgres",          
            password="1710",           
            host="localhost",          
            port="5432"                
        )
        print("Conexão bem sucedida.")
        return conn
    except psycopg2.OperationalError as erro:
        print("Erro operacional do PostgreSQL:", erro)
    except Exception as erro:
        print("Outro erro:", erro)
    return None

if __name__ == "__main__":
    conexao()


