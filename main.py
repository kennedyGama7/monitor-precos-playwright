from playwright.sync_api import sync_playwright
from playwright._impl._errors import TargetClosedError

import requests
import logger_config
import logging
import time

from config import URL, PRODUTO, PRECO_ALVO, CHAT_ID, TOKEN


def obter_preco(page):

    try:
        preco = page.locator("#detail-price").inner_text()
        preco = ''.join(ch for ch in preco if ch.isdigit() or ch == ',')

        return float(preco.replace(',', '.'))

    except ValueError:
        return None


def enviar_alerta_telegram(chat_id, product_name, price, url):
    try:
        text = f"Alerta: {product_name} caiu para R$ {price:.2f}\nLink: {url}"
        resposta = requests.post(
            f'https://api.telegram.org/bot{TOKEN}/sendMessage',
            data={'chat_id': chat_id, 'text': text},
            timeout=10,
        )

        resposta.raise_for_status()

        return True

    except requests.exceptions.Timeout:
        logging.exception('Telegram demorou demais')
        return False

    except requests.exceptions.RequestException:
        logging.exception('Erro na comunicação com Telegram')
        return False


def criar_pagina(p):
    browser = p.chromium.launch(headless=False)
    context = browser.new_context(
        viewport={'width': 1920, 'height': 1080},
        accept_downloads=True,
        locale='pt-BR',
    )
    page = context.new_page()
    page.set_default_timeout(30000)
    page.set_default_navigation_timeout(60000)

    return browser, page


def recuperar_navegador(p, browser):

    navegador_pronto = False
    while not navegador_pronto:
        try:
            browser, page = criar_pagina(p)
            abrir_produto(page)
            navegador_pronto = True

        except Exception:
            logging.exception("Recuperador de navegador não conseguiu")

            try:
                browser.close()

            except Exception:
                logging.exception("Falha ao fechar o navegador durante a recuperação")

            time.sleep(60)

    return browser, page


def monitorar_preco():

    logging.info(
        f"Monitor iniciado | Produto: {PRODUTO} | Preço alvo: R$ {PRECO_ALVO:.2f}")

    with sync_playwright() as p:

        browser, page = criar_pagina(p)

        alerta_enviado = False

        abrir_produto(page)

        while True:

            try:

                page.reload()

                preco = obter_preco(page)

                if preco is None:
                    page.wait_for_timeout(60000)
                    continue

                logging.info(
                    f"Produto: {PRODUTO} | Preço atual: R$ {preco:.2f}"
                )
                if preco < PRECO_ALVO and not alerta_enviado:

                    # Enviar mensage no telegram
                    sucesso = enviar_alerta_telegram(
                        CHAT_ID,
                        PRODUTO,
                        preco,
                        page.url
                    )

                    if sucesso:
                        logging.info(
                            f"Alerta enviado | Produto: {PRODUTO} | Preço: R$ {preco:.2f}")
                        alerta_enviado = True

                elif preco >= PRECO_ALVO:
                    alerta_enviado = False

                page.wait_for_timeout(60000)

            except TargetClosedError:
                logging.error("Navegador ou página foi fechado")

                browser, page = recuperar_navegador(p, browser)

                page.wait_for_timeout(60000)
                continue

            except Exception:
                logging.exception("Erro durante o monitoramento")
                page.wait_for_timeout(60000)

                


def abrir_produto(page):

    page.goto(URL, wait_until="domcontentloaded")
    page.get_by_role(
        "heading",
        level=3,
        name=PRODUTO
    ).click()


if __name__ == "__main__":
    monitorar_preco()
