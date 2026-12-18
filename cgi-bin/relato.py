#!/usr/bin/python3
"""Recebe o aviso de falta de medicamento enviado pelo formulário da página.

Fluxo:
1. lê o medicamento e a farmácia escolhidos (enviados por POST);
2. confere se são números válidos e se a farmácia trabalha com o medicamento;
3. grava o aviso na tabela relatos, com origem 'formulario';
4. devolve a pessoa para a página, com o aviso de envio.

Não recebe nem guarda nenhum dado pessoal: só os dois ids.

No servidor: fica em public_html/cgi-bin, com permissão 755 e fim de linha LF.
"""

import os
import sys
import traceback
import urllib.parse

# O conexao.py fica em ~/scripts, fora da public_html.
sys.path.insert(0, os.path.expanduser("~/scripts"))
from conexao import obter_conexao  # noqa: E402

PAGINA_INICIAL = "/"                 # para onde a pessoa volta depois de enviar
TAMANHO_MAXIMO = 1000                # o formulário só tem dois números: nada maior que isso


# ---------------------------------------------------------------------------
# Respostas ao navegador
# ---------------------------------------------------------------------------

def responder_pagina(status, mensagem):
    """Mostra uma página simples com uma mensagem e um link para voltar."""
    print(f"Status: {status}")
    print("Content-Type: text/html; charset=utf-8")
    print()
    print(
        "<!DOCTYPE html><html lang='pt-BR'><head><meta charset='utf-8'>"
        "<meta name='viewport' content='width=device-width, initial-scale=1'>"
        "<title>Onde tem o meu remédio?</title></head><body>"
        f"<p>{mensagem}</p>"
        f"<p><a href='{PAGINA_INICIAL}'>Voltar para a página</a></p>"
        "</body></html>"
    )


def redirecionar(endereco):
    """Manda o navegador para outro endereço (padrão Post/Redirect/Get)."""
    print("Status: 303 See Other")
    print(f"Location: {endereco}")
    print()


# ---------------------------------------------------------------------------
# Leitura e validação do que chegou
# ---------------------------------------------------------------------------

def ler_formulario():
    """Lê os dados enviados por POST. Devolve None se não for um POST válido."""
    if os.environ.get("REQUEST_METHOD") != "POST":
        return None

    try:
        tamanho = int(os.environ.get("CONTENT_LENGTH", "0"))
    except ValueError:
        return None
    if tamanho <= 0 or tamanho > TAMANHO_MAXIMO:
        return None

    texto = sys.stdin.read(tamanho)
    return urllib.parse.parse_qs(texto)


def converter_id(dados, campo):
    """Pega um campo do formulário e devolve um inteiro positivo, ou None."""
    valores = dados.get(campo)
    if not valores:
        return None
    try:
        numero = int(valores[0])
    except ValueError:
        return None
    return numero if numero > 0 else None


# ---------------------------------------------------------------------------
# Banco
# ---------------------------------------------------------------------------

def registrar_aviso(medicamento_id, farmacia_id):
    """Grava o aviso. Devolve False se a farmácia não trabalha com o medicamento."""
    with obter_conexao() as conexao:
        with conexao.cursor() as cursor:
            # Uma consulta só confere as duas coisas: que a farmácia e o
            # medicamento existem, e que aquela farmácia trabalha com ele.
            cursor.execute(
                "SELECT 1 FROM estoque WHERE farmacia_id = %s AND medicamento_id = %s",
                (farmacia_id, medicamento_id),
            )
            if cursor.fetchone() is None:
                return False

            # O criado_em fica com o valor padrão do banco: a data e a hora de agora.
            cursor.execute(
                "INSERT INTO relatos (medicamento_id, farmacia_id, origem) "
                "VALUES (%s, %s, 'formulario')",
                (medicamento_id, farmacia_id),
            )
        conexao.commit()
    return True


# ---------------------------------------------------------------------------
# Execução
# ---------------------------------------------------------------------------

def main():
    dados = ler_formulario()
    if dados is None:
        responder_pagina("400 Bad Request", "Para enviar um aviso, use o formulário da página.")
        return

    medicamento_id = converter_id(dados, "medicamento_id")
    farmacia_id = converter_id(dados, "farmacia_id")
    if medicamento_id is None or farmacia_id is None:
        responder_pagina("400 Bad Request", "Escolha o medicamento e a farmácia antes de enviar.")
        return

    if not registrar_aviso(medicamento_id, farmacia_id):
        responder_pagina("400 Bad Request", "Essa combinação de farmácia e medicamento não existe.")
        return

    redirecionar(f"{PAGINA_INICIAL}?aviso=enviado")


if __name__ == "__main__":
    try:
        main()
    except Exception:
        # O detalhe técnico vai para o registro de Erros do cPanel;
        # a pessoa vê só uma mensagem simples.
        traceback.print_exc(file=sys.stderr)
        responder_pagina(
            "500 Internal Server Error",
            "Não foi possível registrar o aviso agora. Tente de novo em alguns minutos.",
        )