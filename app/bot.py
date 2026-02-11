import time
import requests
from config import BASE_URL, AUTHORIZED_USERS, N8N_WEBHOOK_START, N8N_WEBHOOK_METEO, N8N_WEBHOOK_MENU, N8N_WEBHOOK_SPESA, N8N_WEBHOOK_MOVIES, N8N_WEBHOOK_BOOKS, N8N_WEBHOOK_AI
import json
from datetime import datetime
import os

offset = 0
LOG_DIR = "logs"
LOG_FILE = os.path.join(LOG_DIR, "security.log")

os.makedirs(LOG_DIR, exist_ok=True)

def log_event(event_type, chat_id=None, user_id=None, text=None, extra=None):
    log_entry = {
        "timestamp": datetime.utcnow().isoformat(),
        "event": event_type,
        "chat_id": chat_id,
        "user_id": user_id,
        "text": text,
        "extra": extra
    }
    with open(LOG_FILE, "a") as f:
        f.write(json.dumps(log_entry, ensure_ascii=False) + "\n")

# -------------------------
# Funzioni di utilità
# -------------------------
def send_message(chat_id, text):
    """Invia messaggio a Telegram"""
    requests.post(
        f"{BASE_URL}/sendMessage",
        json={"chat_id": chat_id, "text": text}
    )


def send_to_n8n_start(payload):
    requests.post(N8N_WEBHOOK_START, json=payload)

def send_to_n8n_meteo(payload):
    requests.post(N8N_WEBHOOK_METEO, json=payload)

def send_to_n8n_menu(payload):
    requests.post(N8N_WEBHOOK_MENU, json=payload)

def send_to_n8n_spesa(payload):
    requests.post(N8N_WEBHOOK_SPESA, json=payload)

def send_to_n8n_movies(payload):
    requests.post(N8N_WEBHOOK_MOVIES, json=payload)

def send_to_n8n_books(payload):
    requests.post(N8N_WEBHOOK_BOOKS, json=payload)

def send_to_n8n_ai(payload):
    requests.post(N8N_WEBHOOK_AI, json=payload)

def parse_command(text):
    """Ritorna comando e argomenti come tuple"""
    parts = text.strip().split(maxsplit=1)
    command = parts[0]
    args = parts[1] if len(parts) > 1 else ""
    return command, args

# -------------------------
# Funzione specifica /spesa
# -------------------------
def handle_spesa(chat_id, user_id, args):
    """
    Gestisce il comando /spesa:
    - /spesa tipo importo -> aggiunge spesa
    - /spesa totale -> restituisce riepilogo spese
    - /spesa elimina -> elimina tutte le spese dell'utente
    """
    args_lower = args.lower()

    if args_lower == "totale":
        payload = {
            "chat": {"id": chat_id},
            "user": {"id": user_id},
            "command": "/spesa",
            "args": "totale"
        }
        send_to_n8n_spesa(payload)
        send_message(chat_id, "📊 Richiesta riepilogo inviata al server...")

    elif args_lower == "elimina":
        payload = {
            "chat": {"id": chat_id},
            "user": {"id": user_id},
            "command": "/spesa",
            "args": "elimina"
        }
        send_to_n8n_spesa(payload)
        send_message(chat_id, "🗑️ Richiesta di eliminazione spese inviata al server...")

    else:
        try:
            tipo, importo = args.split()
            importo = float(importo)
            payload = {
                "chat": {"id": chat_id},
                "user": {"id": user_id},
                "command": "/spesa",
                "args": {"tipo": tipo, "importo": importo}
            }
            send_to_n8n_spesa(payload)
            send_message(chat_id, "✅ Richiesta di aggiunta spesa inviata al server...")
        except Exception as e:
            send_message(
                chat_id,
                "❌ Formato comando non valido.\n"
                "Esempi validi:\n"
                "• /spesa Pizza 20\n"
                "• /spesa totale\n"
                "• /spesa elimina"
            )
            print("Errore parsing spesa:", e)

# -------------------------
# Loop principale
# -------------------------
while True:
    try:
        print("In ascolto sul CONTROL-CENTER-BOT TELEGRAM…")
        r = requests.get(
            f"{BASE_URL}/getUpdates",
            params={"offset": offset, "timeout": 30}
        ).json()
        print("Risposta ricevuta:", True if r.get("ok") else False)

        for update in r.get("result", []):
            print("Nuovo update:", update)
            offset = update["update_id"] + 1
            message = update.get("message")
            if not message:
                continue

            chat_id = message["chat"]["id"]
            user_id = message["from"]["id"]
            text = message.get("text", "")
            print(f"Messaggio da {user_id}: {text}")

            # 🔐 Autorizzazione
            if user_id not in AUTHORIZED_USERS:
                send_message(chat_id, "⛔ Accesso negato")
                log_event(
                    event_type="UNAUTHORIZED_ACCESS",
                    chat_id=chat_id,
                    user_id=user_id,
                    text=text
                )
                
                print(f"Utente {user_id} non autorizzato")
                continue

            # 🧠 Parsing
            command, args = parse_command(text)
            print(f"Comando: {command}, args: {args}")

            # 🎯 Routing
            if command == "/start":
                send_to_n8n_start({
                    "chat": {"id": chat_id},
                    "user": {"id": user_id},
                    "command": command,
                    "args": args,
                    "raw": text
                })
                print("Risposta /start inviata")

            elif command == "/meteo":
                send_message(chat_id, f"📤 Comando {command} inviato al server...")
                if len(args) == 0:
                    send_message(chat_id, f"❌ Formato comando non valido.\nEsempi validi:\n• /meteo milano\n• /meteo Roma,it\n• /meteo Los Angeles")
                    continue
                send_to_n8n_meteo({
                    "chat": {"id": chat_id},
                    "user": {"id": user_id},
                    "command": command,
                    "args": args,
                    "raw": text
                })
                print(f"Comando {command} inviato a n8n")

            elif command == "/menu":
                send_to_n8n_menu({
                    "chat": {"id": chat_id},
                    "user": {"id": user_id},
                    "command": command,
                    "args": args,
                    "raw": text
                })
                send_message(chat_id, f"📤 Comando {command} inviato al server...")
                print(f"Comando {command} inviato a n8n")

            elif command == "/movies":
                send_to_n8n_movies({
                    "chat": {"id": chat_id},
                    "user": {"id": user_id},
                    "command": command,
                    "args": args,
                    "raw": text
                })
                send_message(chat_id, f"📤 Comando {command} inviato al server...")
                print(f"Comando {command} inviato a n8n")
            
            elif command == "/books":
                send_to_n8n_books({
                    "chat": {"id": chat_id},
                    "user": {"id": user_id},
                    "command": command,
                    "args": args,
                    "raw": text
                })
                send_message(chat_id, f"📤 Comando {command} inviato al server...")
                print(f"Comando {command} inviato a n8n")

            elif command == "/ai":
                send_message(chat_id, f"📤 Comando {command} inviato al server...")
                if len(args) == 0:
                    send_message(chat_id, f"❌ Formato comando non valido.\nEsempi validi:\n• /ai Qual è la capitale della Francia?\n• /ai Puoi darmi brevemente la ricetta del risotto ai porcini e zafferano?")
                    continue
                send_to_n8n_ai({
                    "chat": {"id": chat_id},
                    "user": {"id": user_id},
                    "command": command,
                    "args": args,
                    "raw": text
                })
                print(f"Comando {command} inviato a n8n")
                log_event(
                    event_type="GEMINI_AI_REQUEST",
                    chat_id=chat_id,
                    user_id=user_id,
                    text=text
                )

            elif command == "/spesa":
                handle_spesa(chat_id, user_id, args)

            else:
                send_message(chat_id, "❓ Comando non riconosciuto")
                print("Comando non riconosciuto")

    except Exception as e:
        log_event(
            event_type="CRITICAL_ERROR",
            extra=str(e)
            )
        print("Errore:", e)

    time.sleep(1)

