import os

BOT_TOKEN = os.getenv("BOT_TOKEN")
BASE_URL = f"https://api.telegram.org/bot{BOT_TOKEN}"

AUTHORIZED_USERS = [
    int(x) for x in os.getenv("AUTHORIZED_USERS", "").split(",") if x
]
N8N_WEBHOOK_START = os.getenv("N8N_WEBHOOK_START")
N8N_WEBHOOK_METEO = os.getenv("N8N_WEBHOOK_METEO")
N8N_WEBHOOK_MENU = os.getenv("N8N_WEBHOOK_MENU")
N8N_WEBHOOK_SPESA = os.getenv("N8N_WEBHOOK_SPESA")
N8N_WEBHOOK_MOVIES = os.getenv("N8N_WEBHOOK_MOVIES")
N8N_WEBHOOK_BOOKS = os.getenv("N8N_WEBHOOK_BOOKS")
N8N_WEBHOOK_AI = os.getenv("N8N_WEBHOOK_AI")
