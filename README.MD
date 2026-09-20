# Monitor de Preços com Playwright + Telegram

Bot de monitoramento de preços desenvolvido em Python.

O sistema acessa uma página de produto, verifica o preço periodicamente e envia uma mensagem pelo Telegram quando o preço fica abaixo do valor definido como alvo.

## 🚀 Funcionalidades

- Acesso automático à página do produto
- Captura do preço utilizando Playwright
- Verificação periódica do preço
- Definição de preço-alvo
- Envio de alerta pelo Telegram
- Prevenção de alertas repetidos enquanto o preço permanece abaixo do alvo
- Recuperação do navegador caso a página ou navegador seja fechado
- Tratamento de erros de comunicação com o Telegram
- Registro das atividades em arquivo de log

## 🛠️ Tecnologias

- Python
- Playwright
- Requests
- python-dotenv
- Telegram Bot API

## 📁 Estrutura do projeto

```text
monitor-precos-playwright/
│
├── assets/
├── .env
├── .gitignore
├── config.py
├── logger_config.py
├── main.py
├── requirements.txt
└── README.MD