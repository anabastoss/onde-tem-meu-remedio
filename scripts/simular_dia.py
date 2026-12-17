from conexao import obter_conexao
from datetime import date
from gerar_dados import simular_dia

if __name__ == "__main__":
    with obter_conexao() as conexao:
        with conexao.cursor() as cursor:
            simular_dia(cursor, date.today())
            conexao.commit()
        print(f"dia simulado: {date.today()}")