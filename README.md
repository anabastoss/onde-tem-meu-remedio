# onde-tem-meu-remedio
"Onde tem o meu remédio?" é uma página em que a pessoa com diabetes escolhe o bairro, vê em quais farmácias e UBS cada medicamento ou insumo está disponível hoje e pode avisar quando não encontra.

**Acesse a página:** [Onde tem o meu remédio?](https://anaflaviabastos1797091799930.1250090.meusitehostgator.com.br)

> **Sobre os dados:** a cidade, os bairros, as farmácias, as UBS, o estoque e os avisos são fictícios. Nenhum dado pessoal ou de saúde de pessoas reais foi usado. Os únicos dados reais são os nomes dos medicamentos e insumos, porque eles fazem parte da solução: vêm de listas públicas (o Programa Farmácia Popular do Brasil e a Lei nº 11.347/2006) e são os itens que as pessoas com diabetes de fato procuram. Este projeto não substitui a orientação de um profissional de saúde.

## Ferramentas e arquitetura

**Ferramentas utilizadas no projeto:**
- Python 3.9 · MySQL · Cron · CGI · HTML/CSS/JavaScript · VLibras · HostGator · GitHub

**Organização do projeto:**

```text
onde-tem-meu-remedio/
├── README.md
├── LICENSE
├── .gitignore
├── .gitattributes
├── cgi-bin/
│   └── relato.py              recebe e grava os avisos de falta
├── config/
│   └── banco.ini.exemplo      modelo do arquivo de conexão (o real não vai para o GitHub)
├── docs/
│   └── arquitetura.png        diagrama da arquitetura
├── scripts/
│   ├── conexao.py             abre a conexão com o MySQL
│   ├── gerar_dados.py         cria a cidade fictícia e 30 dias de histórico
│   ├── simular_dia.py         simula o estoque e os avisos de um dia
│   └── gerar_json.py          lê o banco e escreve o consulta.json
├── site/
│   ├── index.html             página de consulta
│   ├── img/
│   │   ├── logo.png
│   │   └── fundo.jpg
│   └── dados/
│       └── consulta.json      dados lidos pela página
└── sql/
    └── criar_tabelas.sql      cria as tabelas do banco
```

**O diagrama abaixo mostra a arquitetura do projeto:**

![Diagrama da arquitetura: a pessoa consulta a página, que lê o consulta.json; os avisos vão para o relato.py, que grava no MySQL; o gerar_dados.py e o simular_dia.py preenchem o banco, e o gerar_json.py lê o banco e escreve o consulta.json.](docs/arquitetura.png)

<details>
<summary>Código do diagrama (Mermaid)</summary>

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
        pagina["Página de consulta<br/><i>public_html/index.html</i>"]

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

</details>

## Escolha do tema

O diabetes é definido pela [Sociedade Brasileira de Diabetes](https://diabetes.org.br/) como "uma doença crônica na qual o corpo não produz insulina ou não consegue empregar adequadamente a insulina que produz". Pessoas de todas as idades e gêneros podem desenvolver a doença, e o Ministério da Saúde alerta que o surgimento da doença é multifatorial, com maior risco para hábitos alimentares inadequados, sedentarismo, tendências hereditárias, entre outros.

Com base nas diretrizes usadas no Brasil, estes são alguns dos diagnósticos mais comuns no espectro do diabetes:

| Tipo | Descrição |
|---|---|
| Pré-diabetes | Glicose no sangue acima do normal, mas abaixo do nível que caracteriza o diabetes. É um sinal de alerta que ainda pode ser revertido. |
| Tipo 1 | Doença crônica em que as células do pâncreas que produzem insulina são destruídas, o que deixa o corpo sem insulina suficiente. |
| Tipo 2 | Ocorre quando o organismo não consegue usar de forma adequada a insulina que produz. |
| Diabetes gestacional | Aumento da glicose no sangue que surge durante a gravidez e tem caráter temporário. |

Fonte: Ministério da Saúde, página "Diabetes" (gov.br), consultada em 16/12/2026.

Os pacientes com diabetes enfrentam diversas dificuldades para dar continuidade ao tratamento da doença, e uma delas é a frequente indisponibilidade de medicamentos pelo SUS, como cita a [Agência Câmara](https://www.camara.leg.br/noticias/1000465-seminario-aponta-dificuldades-para-o-tratamento-do-diabetes/) em publicação oficial no portal da Câmara dos Deputados.

Este projeto sugere uma ferramenta de consulta pública, em especial para o paciente diabético, em que ele pode escolher um bairro e ver a disponibilidade de um medicamento ou insumo fornecido pelo SUS em uma Unidade Básica de Saúde (UBS) ou em uma farmácia credenciada ao Programa Farmácia Popular do Brasil, do Governo Federal.

Ou seja, o projeto não busca resolver a origem do problema logístico e administrativo do fornecimento de medicamentos, mas o cotidiano do paciente com diabetes. Assim, em vez de fazer diversos telefonemas ou se deslocar até várias farmácias e UBS, o paciente pode verificar a situação do estoque de cada local em uma única aplicação.

O desenvolvimento do projeto reconhece que nem sempre um sistema atualizaria o estoque disponível em tempo real. Por isso, quando o medicamento ou insumo estiver em falta no local visitado, o paciente pode enviar um aviso, indicando o item e o local. No banco de dados, esses avisos ficam guardados na tabela `relatos`. Na página, os avisos dos últimos 7 dias ficam visíveis para outros pacientes, que podem saber quais locais apresentaram falta antes de sair de casa. Num sistema real, esses avisos também poderiam ajudar quem gerencia o fornecimento a perceber onde os itens estão faltando e reabastecer mais rápido.

A lista de medicamentos usada foi obtida após consulta ao Programa Farmácia Popular do Brasil (PFPB) e à Relação Nacional de Medicamentos Essenciais (Rename) vigente desde 2024:

| Medicamento | Apresentação |
|---|---|
| Cloridrato de metformina | 500 mg |
| Cloridrato de metformina (ação prolongada) | 500 mg |
| Cloridrato de metformina | 850 mg |
| Glibenclamida | 5 mg |
| Insulina humana regular | 100 UI/ml |
| Insulina humana | 100 UI/ml |

Além dos medicamentos, a [Lei nº 11.347/2006](https://www.planalto.gov.br/ccivil_03/_ato2004-2006/2006/lei/l11347.htm) garante às pessoas com diabetes, pelo SUS, os materiais para aplicar insulina e medir a glicemia capilar (para receber, a pessoa precisa estar inscrita em um programa de educação para diabéticos). Por isso, o projeto também inclui os insumos mais comuns, disponíveis nas UBS:

| Insumo | Apresentação |
|---|---|
| Seringa com agulha acoplada | para insulina |
| Agulha para caneta de insulina | uso único |
| Tiras de glicemia capilar | para glicosímetro |
| Lancetas | para furar o dedo |

A ideia de incluir as UBS e os insumos veio de uma pessoa com diabetes que testou a primeira versão da página.


## Funcionalidades

- **Consultar por bairro:** a pessoa escolhe o bairro e vê as farmácias do Programa Farmácia Popular e as UBS da região, cada uma com uma etiqueta indicando o tipo.
- **Filtrar por medicamento ou insumo:** o menu separa os itens em dois grupos. Ao escolher um insumo, aparecem só as UBS, que são onde ele é distribuído.
- **Ver a situação de cada item:** disponível, estoque baixo ou em falta.
- **Esconder o que está em falta:** a opção "Só com estoque disponível" mostra apenas os locais que têm o item (inclusive os com estoque baixo, que ainda têm para entregar).
- **Saber se o local está aberto agora** e consultar o horário de funcionamento da semana.
- **Ver avisos de outros usuários:** quantas pessoas avisaram que faltou um item naquela farmácia ou UBS nos últimos 7 dias, e quando foi o último aviso.
- **Avisar quando não encontrar um item:** tocando no botão vermelho ao lado dele, sem cadastro e sem nenhum dado pessoal. A página explica como fazer isso logo na introdução e em cada cartão.
- **Aumentar ou diminuir o texto** com os botões A- e A+.
- **Tradução para Libras:** com o VLibras, ferramenta do Governo Federal, a pessoa clica no botão flutuante e depois em qualquer texto da página para vê-lo traduzido por um avatar em Língua Brasileira de Sinais.
- **Informação atualizada:** o estoque simulado muda todo dia, e a página é atualizada de hora em hora.

## Dados utilizados

A cidade, os locais, o estoque e os avisos são fictícios e foram criados para este projeto. A exceção são os medicamentos e insumos, que são reais e vêm de listas públicas. Os dados se dividem em dois grupos:

**Dados cadastrais (escritos à mão, no `gerar_dados.py`):**
- **Cidade:** Santa Aurora, uma cidade inventada.
- **Bairros:** 10 bairros (Centro, Jardim das Palmeiras, Vila Esperança, Morro Azul, Parque das Águas, São Bento do Vale, Novo Horizonte, Recanto Verde, Boa Vista Alta e Cidade Nova).
- **Farmácias:** 25 farmácias com nomes e endereços fictícios, de 2 a 3 por bairro.
- **UBS:** 8 UBS, uma em cada bairro, com exceção de Jardim das Palmeiras e Boa Vista Alta, atendidos pelas UBS vizinhas.
- **Horários:** farmácias de segunda a sábado, com algumas abertas 24 horas; UBS de segunda a sexta, das 7h às 17h.
- **Medicamentos e insumos:** os 6 medicamentos e os 4 insumos das tabelas acima. Farmácias têm só os medicamentos; UBS têm medicamentos e insumos.

**Dados de movimento (simulados por sorteio):**
- **Estoque:** todo dia, às 6h, cada item de cada farmácia ou UBS recebe uma nova quantidade. Existe uma pequena chance de ele faltar naquele dia (definida pela constante `CHANCE_FALTA`).
- **Situação:** a quantidade vira um dos três estados mostrados na página: em falta (zero), estoque baixo (menos de 10 unidades) ou disponível.
- **Avisos simulados:** quando um medicamento falta, alguns avisos fictícios são criados naquele dia, em horários sorteados.
- **Histórico:** ao rodar o `gerar_dados.py`, são simulados os últimos 30 dias, para a página já começar com avisos recentes.

No banco, farmácias e UBS ficam na mesma tabela (`farmacias`), diferenciadas pela coluna `tipo`; medicamentos e insumos também (`medicamentos`), diferenciados pela coluna `categoria`. Assim, estoque, horários e avisos funcionam igual para todos.

Os avisos enviados pela página ficam marcados como `formulario`, e os sorteados como `simulado`, na coluna `origem` da tabela `relatos`. Assim, os dois nunca se misturam.

## Decisões e limitações

- **Dados fictícios, sem análise.** Como os dados são sorteados e não existe informação externa que dê contexto a eles, o projeto não faz rankings, gráficos ou comparações entre bairros. Qualquer conclusão tirada desses números seria falsa. Tudo que está no `consulta.json` serve diretamente à pessoa que consulta a página.
- **Foco na disponibilidade de medicamentos e insumos.** A ideia inicial incluía outros assuntos, como especialistas e planos de saúde, mas o escopo foi reduzido para resolver bem um problema só: saber se o que a pessoa precisa está disponível antes de sair de casa.
- **A página não acessa o banco diretamente.** O `gerar_json.py` lê o banco de hora em hora e escreve um arquivo estático, o `consulta.json`, que é o que a página lê. Isso deixa o site mais leve e seguro, porque o banco nunca fica exposto. O custo é um atraso de até 1 hora entre uma mudança no banco e o que aparece na página.
- **O aviso não pede nenhum dado pessoal.** O formulário só envia os números do local e do item, escolhidos em listas fechadas, sem campo de texto livre. O `relato.py` confere se a combinação existe antes de gravar, e as consultas ao banco são parametrizadas.
- **Os avisos não são verificados.** Qualquer pessoa pode enviar um aviso, e não há proteção contra envios repetidos. Num sistema real, seria preciso algum controle para evitar abusos.
- **Os números são absolutos.** A página mostra quantos avisos chegaram, e não uma taxa ou porcentagem.
- **O botão de aviso só lembra o que foi enviado enquanto a página está aberta.** Ao recarregar, ele volta ao estado inicial.
- **O simulador é só a engrenagem da demonstração.** O `gerar_dados.py` e o `simular_dia.py` sorteiam o estoque e os avisos com probabilidades simples, para que a página tenha dados que mudam todo dia e possa ser testada de verdade. Eles não tentam imitar o comportamento real das faltas. Num sistema real, o simulador sairia de cena, e o banco seria alimentado por dados reais: o estoque informado pelas farmácias, pelas UBS ou pela Secretaria de Saúde, e os avisos enviados pelos próprios pacientes. O resto do sistema (o banco, o `gerar_json.py`, a página e o `relato.py`) continuaria igual.

## Como rodar

**Requisitos:** Python 3.9 ou mais recente, um banco MySQL e a biblioteca `pymysql`.

**No seu computador:**

1. Clone o repositório.
2. Crie um banco MySQL e rode o `sql/criar_tabelas.sql` nele.
3. Copie `config/banco.ini.exemplo` para `config/banco.ini` e preencha com os dados do seu banco. Esse arquivo está no `.gitignore` e nunca deve ir para o GitHub.
4. Instale a biblioteca de conexão:
   ```
   pip install pymysql
   ```
5. Crie os dados fictícios e gere o arquivo da página:
   ```
   python scripts/gerar_dados.py
   python scripts/gerar_json.py
   ```
6. Abra a página com um servidor local (abrindo o `index.html` com dois cliques, o navegador bloqueia a leitura do JSON):
   ```
   cd site
   python -m http.server
   ```
   E acesse http://localhost:8000.

O botão de aviso só funciona no servidor, onde o `relato.py` roda como CGI.

**Na HostGator (hospedagem compartilhada):**

- Os scripts ficam em `~/scripts`, e o arquivo de configuração em `~/config/banco.ini`. No servidor, o `host` do banco é `localhost`.
- O conteúdo da pasta `site/` vai para a `public_html`, e o `relato.py` vai para `public_html/cgi-bin`, com permissão 755.
- Dois Cron Jobs mantêm os dados vivos:
  ```
  0 6 * * *   /usr/bin/python3 ~/scripts/simular_dia.py >> ~/logs/simular_dia.log 2>&1
  0 * * * *   /usr/bin/python3 ~/scripts/gerar_json.py >> ~/logs/gerar_json.log 2>&1
  ```

**Lições aprendidas no caminho:**
- **Os arquivos `.py` precisam ter final de linha LF**, e não CRLF (o padrão do Windows). Com CRLF, o servidor não reconhece a primeira linha do script e o CGI responde com erro 500 (`bad interpreter`). O `.gitattributes` do projeto garante o LF.
- **Não edite os arquivos `.py` no editor do cPanel**, porque ele volta a colocar o CRLF.
- **Num script CGI, qualquer `print` fora do lugar quebra a resposta**, inclusive um `print` esquecido num módulo importado.
- **Para acessar o banco da HostGator do seu computador**, libere o seu IP em "Remote Database Access" no cPanel e use o IP compartilhado do servidor como `host`. Quando o seu IP muda, é preciso liberar o novo.
