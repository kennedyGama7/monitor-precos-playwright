"""Testes do monitor de preços (rode com: pytest).

Usam objetos "falsos" no lugar do navegador e do Telegram, então
rodam em menos de 1 segundo e sem internet.
"""
import requests

import main


class PaginaFalsa:
    """Imita o page do Playwright: devolve um texto de preço fixo."""

    def __init__(self, texto):
        self.texto = texto

    def locator(self, seletor):
        return self

    def inner_text(self):
        return self.texto


def test_le_preco_com_centavos():
    assert main.obter_preco(PaginaFalsa("R$ 89,90")) == 89.90


def test_le_preco_com_milhar():
    assert main.obter_preco(PaginaFalsa("R$ 1.299,90")) == 1299.90


def test_preco_invalido_devolve_none():
    assert main.obter_preco(PaginaFalsa("Indisponível")) is None


def test_alerta_telegram_com_sucesso(monkeypatch):
    enviados = []

    class RespostaOk:
        def raise_for_status(self):
            pass

    def post_falso(url, data, timeout):
        enviados.append(data)
        return RespostaOk()

    monkeypatch.setattr(requests, "post", post_falso)

    assert main.enviar_alerta_telegram("123", "Fone", 79.9, "https://loja.com") is True
    assert "Fone caiu para R$ 79.90" in enviados[0]["text"]


def test_alerta_telegram_sem_internet_devolve_false(monkeypatch):
    def post_com_erro(*args, **kwargs):
        raise requests.exceptions.ConnectionError("sem internet")

    monkeypatch.setattr(requests, "post", post_com_erro)

    assert main.enviar_alerta_telegram("123", "Fone", 79.9, "https://loja.com") is False
