# 💰 Monitor de Preços com Playwright + Telegram

Robô em Python que acompanha o preço de um produto numa loja online e **avisa no Telegram quando o preço cai abaixo do valor que você definiu**.

![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=flat-square&logo=python&logoColor=white)
![Playwright](https://img.shields.io/badge/Playwright-automação_web-2EAD33?style=flat-square&logo=playwright&logoColor=white)
![Telegram](https://img.shields.io/badge/Telegram-Bot_API-26A5E4?style=flat-square&logo=telegram&logoColor=white)
![Testes](https://img.shields.io/badge/testes-pytest-0A9EDC?style=flat-square&logo=pytest&logoColor=white)

## 🧠 Problema que resolve

Acompanhar promoções manualmente toma tempo e você perde as quedas de preço. O robô verifica o preço a cada minuto e manda **um único alerta** quando ele fica abaixo do alvo, sem encher o seu celular de mensagens repetidas.

## 🚀 Funcionalidades

- Abre a loja e encontra o produto pelo nome (Playwright)
- Lê e converte o preço exibido (`R$ 1.299,90` → `1299.90`)
- Verifica o preço a cada minuto
- Envia alerta no Telegram quando o preço fica abaixo do alvo
- **Não repete o alerta** enquanto o preço continua baixo, e volta a avisar se ele subir e cair de novo
- Reabre o navegador sozinho se a página ou o navegador forem fechados
- Trata falhas de comunicação com o Telegram (timeout e erros de rede)
- Registra tudo em arquivo de log (`monitor.log`)

## 🛠️ Tecnologias

Python · Playwright · Requests · python-dotenv · Telegram Bot API · logging · pytest

## ⚙️ Como configurar

```bash
git clone https://github.com/kennedyGama7/monitor-precos-playwright.git
cd monitor-precos-playwright
pip install -r requirements.txt
playwright install chromium
```

Copie o arquivo `.env.example` para `.env` e preencha:

| Variável | O que é |
|---|---|
| `URL` | Página da loja onde o produto aparece |
| `PRODUTO` | Nome exato do produto, como aparece na loja |
| `PRECO_ALVO` | Preço abaixo do qual você quer ser avisado (ex.: `199.90`) |
| `TOKEN` | Token do seu bot (crie com o @BotFather no Telegram) |
| `CHAT_ID` | ID do seu chat com o bot |

> O `.env` está no `.gitignore`: suas chaves nunca vão para o GitHub.

## ▶️ Como executar

```bash
python main.py
```

## ✅ Testes

Os testes usam uma página e um Telegram "falsos", então rodam em menos de 1 segundo e sem internet. Eles conferem a leitura de preços (com centavos, com milhar e inválidos) e o envio do alerta (com sucesso e sem conexão).

```bash
pytest
```

```text
5 passed
```

## 📁 Estrutura

```text
monitor-precos-playwright/
├── main.py             # fluxo do monitor: abre a loja, lê o preço e envia o alerta
├── config.py           # lê as configurações do .env
├── logger_config.py    # configuração do log
├── tests/
│   └── test_monitor.py # testes automatizados
├── conftest.py         # valores de teste para não depender do .env
├── .env.example        # modelo de configuração
└── requirements.txt
```

---

Feito por **[João Kennedy Gama](https://www.linkedin.com/in/jo%C3%A3o-kennedy-gama/)**
