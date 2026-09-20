import os
from dotenv import load_dotenv

load_dotenv()

URL = os.getenv("URL")
PRODUTO = os.getenv("PRODUTO")
PRECO_ALVO = float(os.getenv("PRECO_ALVO"))
CHAT_ID = os.getenv("CHAT_ID")
TOKEN = os.getenv("TOKEN")