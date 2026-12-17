"""Lê o banco e gera o arquivo JSON que a página de consulta usa.

A página serve a uma pessoa com diabetes que quer saber, antes de sair de
casa, se uma farmácia do seu bairro tem o medicamento de que ela precisa.

Gera um único arquivo, consulta.json, organizado do jeito que a pessoa
procura: bairro -> farmácia -> medicamento. Para cada medicamento, informa:
- a situação do estoque (disponível, estoque baixo ou em falta);
- quantos avisos de falta outros usuários deixaram nos últimos dias,
  e quando foi o mais recente.

O mesmo arquivo alimenta o formulário de aviso: os ids das farmácias e dos
medicamentos já estão nele.

Só lê o banco: não altera nada, por isso não tem commit.
Roda de hora em hora, pelo Cron, no servidor.
"""

import configparser
import json
import os
from datetime import datetime

from conexao import CAMINHO_CONFIG, PASTA_PROJETO, obter_conexao


LIMITE_ESTOQUE_BAIXO = 10   # de 1 até este valor (sem incluí-lo): "estoque baixo"
JANELA_AVISOS_DIAS = 7      # avisos de falta considerados "recentes"
NOMES_DIAS = ["segunda", "terça", "quarta", "quinta", "sexta", "sábado", "domingo"]

# Código (para a página decidir cor e ícone) e texto (para a pessoa ler)
SITUACOES = {
    "em_falta": "Em falta",
    "estoque_baixo": "Estoque baixo",
    "disponivel": "Disponível",
}


# ---------------------------------------------------------------------------
# Regras e formatação
# ---------------------------------------------------------------------------

def situacao(quantidade):
    """Transforma a quantidade em estoque no código da situação."""
    if quantidade == 0:
        return "em_falta"
    if quantidade < LIMITE_ESTOQUE_BAIXO:
        return "estoque_baixo"
    return "disponivel"


def formatar_hora(valor):
    """Converte o horário que vem do banco em texto 'HH:MM'.

    O pymysql devolve colunas TIME como timedelta (duração desde 00:00).
    """
    total_minutos = int(valor.total_seconds()) // 60
    horas, minutos = divmod(total_minutos, 60)
    return f"{horas:02d}:{minutos:02d}"


# ---------------------------------------------------------------------------
# Leitura do banco
# ---------------------------------------------------------------------------

def buscar_horarios(cursor):
    """Devolve: id da farmácia -> lista de horários de funcionamento."""
    cursor.execute(
        "SELECT farmacia_id, dia_semana, abre, fecha "
        "FROM horarios ORDER BY farmacia_id, dia_semana"
    )
    horarios = {}
    for farmacia_id, dia_semana, abre, fecha in cursor.fetchall():
        horarios.setdefault(farmacia_id, []).append({
            "dia_semana": dia_semana,
            "dia": NOMES_DIAS[dia_semana],
            "abre": formatar_hora(abre),
            "fecha": formatar_hora(fecha),
        })
    return horarios


def buscar_avisos_recentes(cursor):
    """Devolve: (id da farmácia, id do medicamento) -> (quantidade, mais recente).

    Considera só os avisos dos últimos JANELA_AVISOS_DIAS dias.
    """
    cursor.execute(
        "SELECT farmacia_id, medicamento_id, COUNT(*), MAX(criado_em) "
        "FROM relatos "
        "WHERE criado_em >= NOW() - INTERVAL %s DAY "
        "GROUP BY farmacia_id, medicamento_id",
        (JANELA_AVISOS_DIAS,),
    )
    return {
        (farmacia_id, medicamento_id): (quantidade, mais_recente)
        for farmacia_id, medicamento_id, quantidade, mais_recente in cursor.fetchall()
    }


def montar_consulta(cursor):
    """Monta os dados da página: bairro -> farmácia -> medicamento."""
    horarios = buscar_horarios(cursor)
    avisos = buscar_avisos_recentes(cursor)

    cursor.execute(
        "SELECT b.nome, f.id, f.nome, f.endereco, "
        "       m.id, m.nome, m.apresentacao, e.quantidade "
        "FROM estoque e "
        "JOIN farmacias f ON f.id = e.farmacia_id "
        "JOIN bairros b ON b.id = f.bairro_id "
        "JOIN medicamentos m ON m.id = e.medicamento_id "
        "ORDER BY b.nome, f.nome, m.nome, m.apresentacao"
    )

    # bairro -> (id da farmácia -> dados da farmácia)
    bairros = {}
    for (nome_bairro, farmacia_id, nome_farmacia, endereco,
         medicamento_id, nome_medicamento, apresentacao, quantidade) in cursor.fetchall():

        farmacias = bairros.setdefault(nome_bairro, {})
        farmacia = farmacias.setdefault(farmacia_id, {
            "id": farmacia_id,
            "nome": nome_farmacia,
            "endereco": endereco,
            "horarios": horarios.get(farmacia_id, []),
            "medicamentos": [],
        })

        codigo = situacao(quantidade)
        n_avisos, ultimo_aviso = avisos.get((farmacia_id, medicamento_id), (0, None))

        farmacia["medicamentos"].append({
            "id": medicamento_id,
            "nome": nome_medicamento,
            "apresentacao": apresentacao,
            "situacao": codigo,
            "situacao_texto": SITUACOES[codigo],
            "avisos_recentes": n_avisos,
            "ultimo_aviso": ultimo_aviso.strftime("%Y-%m-%d %H:%M") if ultimo_aviso else None,
        })

    # Medicamentos, para a pessoa escolher o seu (sem repetir)
    cursor.execute("SELECT id, nome, apresentacao FROM medicamentos ORDER BY nome, apresentacao")
    medicamentos = [
        {"id": id_medicamento, "nome": nome, "apresentacao": apresentacao}
        for id_medicamento, nome, apresentacao in cursor.fetchall()
    ]

    return {
        "janela_avisos_dias": JANELA_AVISOS_DIAS,
        "medicamentos": medicamentos,
        "bairros": [
            {"nome": nome_bairro, "farmacias": list(farmacias.values())}
            for nome_bairro, farmacias in bairros.items()
        ],
    }


# ---------------------------------------------------------------------------
# Saída
# ---------------------------------------------------------------------------

def ler_pasta_saida():
    """Lê do banco.ini a pasta onde o JSON deve ser gravado.

    Aceita caminho absoluto ou relativo à pasta do projeto.
    """
    config = configparser.ConfigParser()
    config.read(CAMINHO_CONFIG, encoding="utf-8")

    if not config.has_option("saida", "pasta"):
        raise ValueError(
            f"Falta a seção [saida] com a chave 'pasta' no arquivo {CAMINHO_CONFIG}"
        )

    pasta = config["saida"]["pasta"]
    if not os.path.isabs(pasta):
        pasta = os.path.join(PASTA_PROJETO, pasta)
    return pasta


def salvar_json(dados, nome_arquivo, pasta):
    """Grava os dados em JSON, com a data e a hora da atualização.

    Grava primeiro num arquivo temporário e só depois troca pelo definitivo,
    para a página nunca ler um arquivo pela metade.
    """
    dados = {"atualizado_em": datetime.now().strftime("%Y-%m-%d %H:%M"), **dados}

    os.makedirs(pasta, exist_ok=True)
    caminho = os.path.join(pasta, nome_arquivo)
    caminho_temporario = caminho + ".tmp"

    with open(caminho_temporario, "w", encoding="utf-8") as arquivo:
        json.dump(dados, arquivo, ensure_ascii=False, indent=2, default=str)

    os.replace(caminho_temporario, caminho)


if __name__ == "__main__":
    pasta = ler_pasta_saida()

    with obter_conexao() as conexao:
        with conexao.cursor() as cursor:
            consulta = montar_consulta(cursor)

    salvar_json(consulta, "consulta.json", pasta)
    print(f"consulta.json gerado em {pasta}")