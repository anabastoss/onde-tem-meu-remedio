import random
from conexao import obter_conexao

SEED = 0
random.seed(SEED)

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

MEDICAMENTOS = [
    {"nome": "Cloridrato de metformina", "apresentacao": "500 mg"},
    {"nome": "Cloridrato de metformina", "apresentacao": "500 mg, ação prolongada"},
    {"nome": "Cloridrato de metformina", "apresentacao": "850 mg"},
    {"nome": "Glibenclamida", "apresentacao": "5 mg"},
    {"nome": "Insulina humana regular", "apresentacao": "100 UI/ml"},
    {"nome": "Insulina humana", "apresentacao": "100 UI/ml"}
]

def inserir_bairros(cursor):
    
    sql_insert = "INSERT INTO bairros (nome) VALUES (%(nome)s)"
    cursor.executemany(sql_insert, BAIRROS)

    sql_select = "SELECT id, nome FROM bairros"
    cursor.execute(sql_select)

    linhas = cursor.fetchall()

    mapa_bairros = {}

    for id_bairro, nome in linhas:
        mapa_bairros[nome] = id_bairro

    return mapa_bairros

def inserir_medicamentos(cursor):

    sql_insert = "INSERT INTO medicamentos (nome, apresentacao) VALUES (%(nome)s, %(apresentacao)s)"
    cursor.executemany(sql_insert, MEDICAMENTOS)

    sql_select = "SELECT id, nome, apresentacao FROM medicamentos"
    cursor.execute(sql_select)

    linhas = cursor.fetchall()

    mapa_medicamentos = {}

    for id_medicamento, nome, apresentacao in linhas:
        mapa_medicamentos[(nome, apresentacao)] = id_medicamento

    return mapa_medicamentos

def inserir_farmacias(cursor, mapa_bairros):
    
    farmacias = []

    for ficha in FARMACIAS:
        if ficha["bairro"] not in mapa_bairros:
            raise ValueError(f"a farmácia {ficha['nome']} está no bairro {ficha['bairro']}, que não existe na lista de bairros.")
        else:
            id_bairro = mapa_bairros[ficha["bairro"]]

            insercao_farmacias = {
                "nome": ficha["nome"],
                "id_bairro": id_bairro,
                "endereco": ficha["endereco"]
            }

            farmacias.append(insercao_farmacias)

    sql_insert = "INSERT INTO farmacias (nome, bairro_id, endereco) VALUES (%(nome)s, %(id_bairro)s, %(endereco)s)"
    cursor.executemany(sql_insert, farmacias)

    sql_select = "SELECT id, nome FROM farmacias"
    cursor.execute(sql_select)

    linhas = cursor.fetchall()

    mapa_farmacias = {}

    for id_farmacia, nome in linhas:
        mapa_farmacias[nome] = id_farmacia

    return mapa_farmacias


if __name__ == "__main__":
    with obter_conexao() as conexao:
        with conexao.cursor() as cursor:
            # 1. (depois) limpar_tabelas
            mapa_bairros = inserir_bairros(cursor) # 2. chamar inserir_bairros, guardando o mapa
            mapa_farmacias = inserir_farmacias(cursor, mapa_bairros)# 3. chamar inserir_farmacias, passando o cursor e o mapa dos bairros, guardando o novo mapa
            conexao.commit() # 4. commit
            print(mapa_bairros, mapa_farmacias) # 5. print dos dois mapas, para conferir