import random
from datetime import date, datetime, time, timedelta
from conexao import obter_conexao

SEED = 0

HORARIO_SEMANA = ("08:00:00", "20:00:00")
HORARIO_SABADO = ("08:00:00", "13:00:00")
HORARIO_UBS = ("07:00:00", "17:00:00")  # UBS: só dias úteis
FARMACIAS_24H = ["Vida Plena", "Cuidar Mais Boa Vista"]

ESTOQUE_MIN = 0
ESTOQUE_MAX = 50

CHANCE_FALTA = 0.02
RELATOS_POR_FALTA = (1, 2)
DIAS_HISTORICO = 30



BAIRROS = [
    {"nome": "Centro"},
    {"nome": "Jardim das Palmeiras"},
    {"nome": "Vila Esperança"},
    {"nome": "Morro Azul"},
    {"nome": "Parque das Águas"},
    {"nome": "São Bento do Vale"},
    {"nome": "Novo Horizonte"},
    {"nome": "Recanto Verde"},
    {"nome": "Boa Vista Alta"},
    {"nome": "Cidade Nova"},
]



FARMACIAS = [
    # Centro
    {"nome": "Farmácia Aurora", "bairro": "Centro", "endereco": "Rua do Comércio, 145"},
    {"nome": "Drogaria Santa Clara", "bairro": "Centro", "endereco": "Avenida Aurora, 802"},
    {"nome": "Bem Viver Centro", "bairro": "Centro", "endereco": "Praça da Matriz, 12"},
    # Jardim das Palmeiras
    {"nome": "Vida Plena", "bairro": "Jardim das Palmeiras", "endereco": "Rua das Palmeiras, 230"},
    {"nome": "Saúde em Dia", "bairro": "Jardim das Palmeiras", "endereco": "Alameda dos Coqueiros, 58"},
    # Vila Esperança
    {"nome": "Drogaria Esperança", "bairro": "Vila Esperança", "endereco": "Rua da Esperança, 410"},
    {"nome": "Cuidar Mais", "bairro": "Vila Esperança", "endereco": "Travessa São José, 77"},
    {"nome": "Farmácia do Bairro", "bairro": "Vila Esperança", "endereco": "Rua Nova Aliança, 1203"},
    # Morro Azul
    {"nome": "Ponto da Saúde", "bairro": "Morro Azul", "endereco": "Estrada do Morro Azul, 950"},
    {"nome": "Boa Dose", "bairro": "Morro Azul", "endereco": "Rua do Mirante, 34"},
    # Parque das Águas
    {"nome": "Bem-Estar", "bairro": "Parque das Águas", "endereco": "Avenida das Nascentes, 1500"},
    {"nome": "Farmavila", "bairro": "Parque das Águas", "endereco": "Rua dos Lagos, 211"},
    {"nome": "Cuidado Certo", "bairro": "Parque das Águas", "endereco": "Rua Cachoeira Grande, 66"},
    # São Bento do Vale
    {"nome": "Farmácia Nova Vida", "bairro": "São Bento do Vale", "endereco": "Rua São Bento, 390"},
    {"nome": "Viver Bem", "bairro": "São Bento do Vale", "endereco": "Rua do Vale, 18"},
    # Novo Horizonte
    {"nome": "Farmácia Horizonte", "bairro": "Novo Horizonte", "endereco": "Avenida dos Trabalhadores, 2250"},
    {"nome": "Vida Plena Novo Horizonte", "bairro": "Novo Horizonte", "endereco": "Rua Aurora Boreal, 47"},
    {"nome": "Drogaria Sol Nascente", "bairro": "Novo Horizonte", "endereco": "Rua Sol Nascente, 310"},
    # Recanto Verde
    {"nome": "Farmácia Recanto", "bairro": "Recanto Verde", "endereco": "Rua dos Ipês, 125"},
    {"nome": "Bem Viver Recanto Verde", "bairro": "Recanto Verde", "endereco": "Rua das Orquídeas, 88"},
    # Boa Vista Alta
    {"nome": "Drogaria Boa Vista", "bairro": "Boa Vista Alta", "endereco": "Avenida Boa Vista, 1010"},
    {"nome": "Cuidar Mais Boa Vista", "bairro": "Boa Vista Alta", "endereco": "Rua do Mirante Alto, 501"},
    {"nome": "Farmácia Panorama", "bairro": "Boa Vista Alta", "endereco": "Rua Panorâmica, 72"},
    # Cidade Nova
    {"nome": "Farmácia Cidade Nova", "bairro": "Cidade Nova", "endereco": "Avenida Brasil Central, 3300"},
    {"nome": "Ponto da Saúde Cidade Nova", "bairro": "Cidade Nova", "endereco": "Rua dos Pioneiros, 140"},
]



# UBS em 8 dos 10 bairros (Jardim das Palmeiras e Boa Vista Alta são atendidos pelas UBS vizinhas)
UBS = [
    {"nome": "UBS Centro", "bairro": "Centro", "endereco": "Rua Barão de Santa Aurora, 300"},
    {"nome": "UBS Vila Esperança", "bairro": "Vila Esperança", "endereco": "Rua da Esperança, 55"},
    {"nome": "UBS Morro Azul", "bairro": "Morro Azul", "endereco": "Estrada do Morro Azul, 120"},
    {"nome": "UBS Parque das Águas", "bairro": "Parque das Águas", "endereco": "Rua das Fontes, 410"},
    {"nome": "UBS São Bento do Vale", "bairro": "São Bento do Vale", "endereco": "Rua São Bento, 15"},
    {"nome": "UBS Novo Horizonte", "bairro": "Novo Horizonte", "endereco": "Avenida dos Trabalhadores, 980"},
    {"nome": "UBS Recanto Verde", "bairro": "Recanto Verde", "endereco": "Rua dos Jacarandás, 230"},
    {"nome": "UBS Cidade Nova", "bairro": "Cidade Nova", "endereco": "Rua dos Pioneiros, 600"},
]

NOMES_UBS = {ubs["nome"] for ubs in UBS}



MEDICAMENTOS = [
    {"nome": "Cloridrato de metformina", "apresentacao": "500 mg"},
    {"nome": "Cloridrato de metformina", "apresentacao": "500 mg, ação prolongada"},
    {"nome": "Cloridrato de metformina", "apresentacao": "850 mg"},
    {"nome": "Glibenclamida", "apresentacao": "5 mg"},
    {"nome": "Insulina humana regular", "apresentacao": "100 UI/ml"},
    {"nome": "Insulina humana", "apresentacao": "100 UI/ml"}
]



INSUMOS = [
    {"nome": "Seringa com agulha acoplada", "apresentacao": "para insulina"},
    {"nome": "Agulha para caneta de insulina", "apresentacao": "uso único"},
    {"nome": "Tiras de glicemia capilar", "apresentacao": "para glicosímetro"},
    {"nome": "Lancetas", "apresentacao": "para furar o dedo"},
]



def inserir_bairros(cursor):
    """
    recebe cursor e retorna o mapa_bairros (nome: id), além de popular a tabela bairros no banco
    """
    
    sql_insert = "INSERT INTO bairros (nome) VALUES (%(nome)s)"
    cursor.executemany(sql_insert, BAIRROS)

    sql_select = "SELECT id, nome FROM bairros"
    cursor.execute(sql_select)

    linhas = cursor.fetchall()

    mapa_bairros = {}

    for id_bairro, nome in linhas:
        mapa_bairros[nome] = id_bairro

    return mapa_bairros



def inserir_farmacias(cursor, mapa_bairros):
    """
    recebe cursor e mapa_bairros. retorna o mapa_farmacias (nome: id) e popula a tabela farmacias no banco
    """

    farmacias = []

    unidades = [dict(ficha, tipo="farmacia") for ficha in FARMACIAS] + [dict(ficha, tipo="ubs") for ficha in UBS]

    for ficha in unidades:
        if ficha["bairro"] not in mapa_bairros:
            raise ValueError(f"a farmácia {ficha['nome']} está no bairro {ficha['bairro']}, que não existe na lista de bairros.")
        else:
            id_bairro = mapa_bairros[ficha["bairro"]]

            insercao_farmacias = {
                "nome": ficha["nome"],
                "id_bairro": id_bairro,
                "endereco": ficha["endereco"],
                "tipo": ficha["tipo"]
            }

            farmacias.append(insercao_farmacias)

    sql_insert = "INSERT INTO farmacias (nome, bairro_id, endereco, tipo) VALUES (%(nome)s, %(id_bairro)s, %(endereco)s, %(tipo)s)"
    cursor.executemany(sql_insert, farmacias)

    sql_select = "SELECT id, nome FROM farmacias"
    cursor.execute(sql_select)

    linhas = cursor.fetchall()

    mapa_farmacias = {}

    for id_farmacia, nome in linhas:
        mapa_farmacias[nome] = id_farmacia

    return mapa_farmacias



def inserir_medicamentos(cursor):
    """
    recebe cursor e retorna mapa_medicamentos (nome: id), além de popular a tabela medicamentos no banco
    """

    itens = [dict(item, categoria="medicamento") for item in MEDICAMENTOS] + [dict(item, categoria="insumo") for item in INSUMOS]

    sql_insert = "INSERT INTO medicamentos (nome, apresentacao, categoria) VALUES (%(nome)s, %(apresentacao)s, %(categoria)s)"
    cursor.executemany(sql_insert, itens)

    sql_select = "SELECT id, nome, apresentacao FROM medicamentos"
    cursor.execute(sql_select)

    linhas = cursor.fetchall()

    mapa_medicamentos = {}

    for id_medicamento, nome, apresentacao in linhas:
        mapa_medicamentos[(nome, apresentacao)] = id_medicamento

    return mapa_medicamentos



def inserir_horarios(cursor, mapa_farmacias):
    """
    recebe cursor e mapa_farmacias. gera o horário de funcionamento de cada farmácia (dia da semana, abertura, fechamento) e popula a tabela horarios
    """

    horarios = []

    for nome, farmacia_id in mapa_farmacias.items():
        for dia in range(7):
            if nome in NOMES_UBS:
                if dia <= 4:
                    abre, fecha = HORARIO_UBS
                else:
                    continue
            elif nome in FARMACIAS_24H:
                abre, fecha = "00:00:00", "23:59:59"
            elif dia <= 4:
                abre, fecha = HORARIO_SEMANA
            elif dia == 5:
                abre, fecha = HORARIO_SABADO
            else:
                continue

            horarios_farmacia = {
                "farmacia_id": farmacia_id,
                "dia_semana": dia,
                "abre": abre,
                "fecha": fecha
            }

            horarios.append(horarios_farmacia)

    sql_insert = "INSERT INTO horarios (farmacia_id, dia_semana, abre, fecha) VALUES (%(farmacia_id)s, %(dia_semana)s, %(abre)s, %(fecha)s)"
    cursor.executemany(sql_insert, horarios)



def inserir_estoque(cursor, mapa_farmacias, mapa_medicamentos):
    """
    recebe cursor, mapa_farmacias e mapa_medicamentos. escolhe a tabela estoque com farmacia_id, medicamento_id e quantidade (um número sorteado)
    """

    estoque = []

    ids_ubs = {farmacia_id for nome, farmacia_id in mapa_farmacias.items() if nome in NOMES_UBS}
    ids_insumos = {medicamento_id for (nome, apresentacao), medicamento_id in mapa_medicamentos.items()
                   if {"nome": nome, "apresentacao": apresentacao} in INSUMOS}

    for farmacia_id in mapa_farmacias.values():
        for medicamento_id in mapa_medicamentos.values():
            # insumos só existem nas UBS
            if medicamento_id in ids_insumos and farmacia_id not in ids_ubs:
                continue

            quantidade = random.randint(ESTOQUE_MIN, ESTOQUE_MAX)

            qtd_medicamentos_farmacias = {
                "farmacia_id": farmacia_id,
                "medicamento_id": medicamento_id,
                "quantidade": quantidade
            }

            estoque.append(qtd_medicamentos_farmacias)

    sql_insert = "INSERT INTO estoque (farmacia_id, medicamento_id, quantidade) VALUES (%(farmacia_id)s, %(medicamento_id)s, %(quantidade)s)"
    cursor.executemany(sql_insert, estoque)



def simular_dia(cursor, data):
    """
    simula um dia no banco de dados após receber cursor e data (função gerar_historico()). o estoque é zerado quando o número 
    sorteado é uma probabilidade de faltar medicamentos menor que 15%, e a tabela relatos é populada com reclamações de falta.
    """

    sql_select = "SELECT farmacia_id, medicamento_id FROM estoque"
    cursor.execute(sql_select)

    linhas = cursor.fetchall()

    atualizacoes = []
    relatos = []

    for farmacia_id, medicamento_id in linhas:
        if random.random() < CHANCE_FALTA:
            quantidade = 0
            n_relatos = random.randint(RELATOS_POR_FALTA[0], RELATOS_POR_FALTA[1])

            for _ in range(n_relatos):
                hora = random.randint(8, 20)
                minuto = random.randint(0, 59)
                momento =  datetime.combine(data, time(hora, minuto))

                relato_descrito = {
                    "medicamento_id": medicamento_id,
                    "farmacia_id": farmacia_id,
                    "criado_em": momento,
                    "origem": "simulado"
                }

                relatos.append(relato_descrito)
        else:
            quantidade = random.randint(1, ESTOQUE_MAX)

        atualizacoes_medicamentos = {
            "quantidade": quantidade,
            "farmacia_id": farmacia_id,
            "medicamento_id": medicamento_id
        }

        atualizacoes.append(atualizacoes_medicamentos)

    sql_update = "UPDATE estoque SET quantidade = %(quantidade)s WHERE farmacia_id = %(farmacia_id)s AND medicamento_id = %(medicamento_id)s"
    cursor.executemany(sql_update, atualizacoes)

    if relatos:
        sql_insert = "INSERT INTO relatos (medicamento_id, farmacia_id, criado_em, origem) VALUES (%(medicamento_id)s, %(farmacia_id)s, %(criado_em)s, %(origem)s)"
        cursor.executemany(sql_insert, relatos)



def gerar_historico(cursor):
    """
    gera um período de 1 mês passado com base na data atual.
    """

    hoje = date.today()

    for i in range(DIAS_HISTORICO, -1, -1):
        data = hoje - timedelta(days=i)
        simular_dia(cursor, data)




def limpar_tabelas(cursor):
    """
    apaga todos os dados das tabelas e reinicia os ids, para gerar tudo do zero
    """

    tabelas = ["relatos", "estoque", "horarios", "farmacias", "medicamentos", "bairros"]

    for tabela in tabelas:
        cursor.execute(f"DELETE FROM {tabela}")
        
        cursor.execute(f"ALTER TABLE {tabela} AUTO_INCREMENT = 1")



if __name__ == "__main__":
    with obter_conexao() as conexao:
        random.seed(SEED)
        with conexao.cursor() as cursor:
            #limpar_tabelas(cursor)
            mapa_bairros = inserir_bairros(cursor) 
            mapa_farmacias = inserir_farmacias(cursor, mapa_bairros)
            mapa_medicamentos = inserir_medicamentos(cursor)
            inserir_horarios(cursor, mapa_farmacias)
            inserir_estoque(cursor, mapa_farmacias, mapa_medicamentos)
            gerar_historico(cursor)
            conexao.commit()
