# onde-tem-meu-remedio
"Onde têm meu remédio" é uma página em que a pessoa com diabetes escolhe o bairro, vê em quais farmácias cada medicamento está disponível hoje e pode relatar quando não encontra.

## Ferramentas e arquitetura

**Ferramentas utilizadas no projeto:**
- Python 3.9 · MySQL · Cron · CGI · HTML/CSS/JavaScript · HostGator · GitHub

**Organização do projeto:**

```text
onde-tem-meu-remedio/
├── README.md
├── LICENSE
├── .gitignore
├── .gitattributes
├── cgi-bin/
│   └── relato.py              
├── config/
│   └── banco.ini.exemplo      
├── scripts/
│   ├── conexao.py             
│   ├── gerar_dados.py         
│   ├── simular_dia.py         
│   └── gerar_json.py         
├── site/
│   └── dados/
│       └── consulta.json      
└── sql/
    └── criar_tabelas.sql 
```

**O diagrama abaixo mostra a arquitetura do projeto:**

```mermaid
flowchart TB
    subgraph servidor["HostGator"]
        direction TB
        db[("MySQL<br/>bairros · farmácias · horários<br/>medicamentos · estoque · relatos")]

        gerar["gerar_dados.py<br/><i>uma vez</i>"]
        simular["simular_dia.py<br/><i>Cron, todo dia às 6h</i>"]
        json["gerar_json.py<br/><i>Cron, de hora em hora</i>"]
        relato["cgi-bin/relato.py<br/><i>a cada aviso enviado</i>"]
        arquivo["public_html/dados/consulta.json"]
        pagina["Página de consulta<br/><i>em construção</i>"]

        gerar -- "cria a cidade fictícia<br/>e 30 dias de histórico" --> db
        simular -- "sorteia o estoque<br/>e os avisos do dia" --> db
        relato -- "grava o aviso" --> db
        db -- "lê" --> json
        json -- "escreve" --> arquivo
    end

    pessoa(["Pessoa com diabetes"])
    pagina -- "lê" --> arquivo
    pessoa -- "consulta" --> pagina
    pessoa -- "avisa que não encontrou" --> relato
```

## Escolha do tema

A diabetes é definida pela Sociedade Brasileira de Diabetes como "uma doença crônica na qual o corpo não produz insulina ou não consegue empregar adequadamente a insulina que produz" [https://diabetes.org.br/]. Pessoas de todas as idades e gêneros podem desenvolver a doença, e o Ministério da Saúde alerta que o surgimento da mesma é multifatorial, com maior risco para hábitos alimentares inadequados, sedentarismo, tendências hereditárias, entre outros.

Com base nas diretrizes usadas no Brasil, estes são alguns dos diagnósticos mais comuns no espectro da diabetes:

| Tipo | Descrição |
|---|---|
| Pré-diabetes | Glicose no sangue acima do normal, mas abaixo do nível que caracteriza o diabetes. É um sinal de alerta que ainda pode ser revertido. |
| Tipo 1 | Doença crônica em que as células do pâncreas que produzem insulina são destruídas, o que deixa o corpo sem insulina suficiente. |
| Tipo 2 | Ocorre quando o organismo não consegue usar de forma adequada a insulina que produz. |
| Diabetes gestacional | Aumento da glicose no sangue que surge durante a gravidez e tem caráter temporário. |

Fonte: Ministério da Saúde, página "Diabetes" (gov.br), consultada em 16/12/2026.

Os pacientes com diabetes enfrentam diversas dificuldades para darem continuidade ao tratamento da doença, e uma deles é a frequente indisponibilidade de medicamentos pelo SUS, como cita a Agência Câmara em publicação oficial no portal da Câmara dos Deputados [https://www.camara.leg.br/noticias/1000465-seminario-aponta-dificuldades-para-o-tratamento-do-diabetes/]. 

Este projeto sugere uma ferramenta de consulta pública para o paciente diabético, em especial, em que ele poderá escolher um bairro e ver a disponibilidade de um medicamento fornecido pelo SUS, seja em uma UBS ou em uma farmácia credenciada ao Programa Farmácia Popular.

Ou seja, o projeto não busca resolver a origem do problema logístico e admnistrativo do fornecimento de medicamentos, mas o cotidiano do paciente com diabetes. Assim, ao invés de o paciente realizar diversos telefonemas ou se deslocar até várias unidades, ele pode verificar a tendência do estoque na unidade através de uma única aplicação.

O desenvolvimento do projeto reconhece que nem sempre um sistema atualizaria o estoque disponível em tempo real. Por isso, para os casos do medicamento estar esgotado na unidade visitada, o paciente pode registrar uma reclamação (chamamos no projeto de "relato") sobre a falta, indicando o medicamento e a unidade.

A lista de medicamentos usada foi obtida após consulta ao Programa Farmácia Popular do Brasil - PFPB e à Relação Nacional de Medicamentos Essenciais (Rename) vigente desde 2024:

| Medicamento | Apresentação |
|---|---|
| Cloridrato de metformina | 500 mg |
| Cloridrato de metformina (ação prolongada) | 500 mg |
| Cloridrato de metformina | 850 mg |
| Glibenclamida | 5 mg |
| Insulina humana regular | 100 UI/ml |
| Insulina humana | 100 UI/ml |


## Funcionalidades

- **Consultar por bairro:** a pessoa escolhe o bairro e vê as farmácias da região.
- **Ver a situação de cada medicamento:** disponível, estoque baixo ou em falta.
- **Saber o horário de funcionamento** de cada farmácia.
- **Ver avisos de outros usuários:** quantas pessoas relataram falta de um remédio naquela farmácia nos últimos 7 dias, e quando foi o último aviso.
- **Avisar quando não encontrar um remédio:** sem cadastro e sem nenhum dado pessoal.
- **Informação sempre atualizada:** o estoque muda todo dia, e a página é atualizada de hora em hora.

## Projetos semelhantes

## Dados utilizados

## Decisões e limitações

