"""Configuração dos testes: valores falsos para o config.py não precisar do .env."""
import os

os.environ.setdefault("URL", "https://exemplo.com")
os.environ.setdefault("PRODUTO", "Produto de teste")
os.environ.setdefault("PRECO_ALVO", "100")
os.environ.setdefault("CHAT_ID", "123")
os.environ.setdefault("TOKEN", "token-de-teste")
