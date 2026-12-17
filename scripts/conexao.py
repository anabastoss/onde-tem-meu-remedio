import os
import configparser
import pymysql

PASTA_SCRIPTS = os.path.dirname(os.path.abspath(__file__))
print(PASTA_SCRIPTS)

PASTA_PROJETO = os.path.dirname(PASTA_SCRIPTS)

CAMINHO_CONFIG = os.path.join(PASTA_PROJETO, "config", "banco.ini")

def obter_conexao():
    """cria conexão com o banco de dados"""
    config = configparser.ConfigParser()
    lidos = config.read(CAMINHO_CONFIG)

    if not lidos:
        raise FileNotFoundError(f"não encontrei o arquivo de configuração: {CAMINHO_CONFIG}")

    c = config["mysql"]

    return pymysql.connect(
        host=c["host"],
        user=c["usuario"],
        password=c["senha"],
        database=c["banco"],
        charset="utf8mb4",
    )

if __name__ == "__main__":
    conexao = obter_conexao()
    with conexao:
        with conexao.cursor() as cursor:
            cursor.execute("SELECT VERSION()")
            print(cursor.fetchone())