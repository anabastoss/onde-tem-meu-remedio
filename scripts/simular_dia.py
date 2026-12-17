from datetime import date

from conexao import obter_conexao
from gerar_dados import simular_dia


if __name__ == "__main__":
    hoje = date.today()

    with obter_conexao() as conexao:
        with conexao.cursor() as cursor:
            simular_dia(cursor, hoje)
        conexao.commit()

    print(f"Dia {hoje:%d/%m/%Y} simulado.")