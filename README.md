# 🤖 Control Center Bot

**Control Center Bot** is a modular, self-hosted Telegram bot designed as a personal assistant for daily utilities. It handles everything from weather updates and meal planning to expense tracking and AI interactions.

The project is fully containerized with **Docker**, using a Python-based polling engine, **n8n** for workflow orchestration, and **PostgreSQL** for data persistence.

---

## ✨ Key Features

### 🌤 Weather

* Real-time weather data for any city.
* Supports specific formats: `/meteo Milan` or `/meteo London,gb`.

### 🍽 Daily Menu

* Generates a complete random menu including: First course, Second course, Side dish, Snack, and Dessert.

### 🎬 Media Suggestions

* **Movies & TV:** Get 3 random titles from a curated internal database.
* **Books:** Get 3 random book suggestions across various genres (Fiction, Non-fiction, Fantasy, Thriller, Classics).

### 💰 Expense Management

* **Add:** `/spesa <category> <amount>` (e.g., `/spesa Pizza 20`).
* **Summary:** `/spesa totale` retrieves your full expense report.
* **Reset:** `/spesa elimina` wipes your personal expense history.

### 🧠 AI Assistant (Gemini)

* Integrated via **n8n AI Agent**.
* Ask anything using `/ai <your question>`.
* Powered by Google Gemini for intelligent, natural language responses.

---

## 🤖 Available Commands

| Command | Description |
| --- | --- |
| `/start` | Welcome message and command list |
| `/meteo <city>` | Current weather info |
| `/menu` | Generate a random daily menu |
| `/movies` | Get movie/TV series suggestions |
| `/books` | Get book recommendations |
| `/ai <query>` | Ask the Gemini-powered AI assistant |
| `/spesa <cat> <val>` | Log a new expense |
| `/spesa totale` | View total expense summary |
| `/spesa elimina` | Delete all personal expense records |

---

## 🧱 System Architecture

The bot follows a **Request-Worker** pattern. The Python engine acts as a secure gateway, while **n8n** handles the business logic through dedicated independent workflows.

```mermaid
graph TD
    %% User and Bot
    User((User on Telegram)) -- Command --> Bot[Python Bot Engine]
    
    %% Security Layer
    Bot -- 1. Auth Check --> Auth{Authorized?}
    Auth -- No --> Deny[Log & Deny Access]
    Auth -- Yes --> Router[Command Router]

    %% Dedicated Workflows
    subgraph n8n_Workflows [n8n Orchestration Layer]
        Router -- /meteo --> W1[Weather Workflow]
        Router -- /spesa --> W2[Expenses Workflow]
        Router -- /ai --> W3[AI Agent - Gemini]
        Router -- /menu --> W4[Menu Workflow]
        Router -- /movies/books --> W5[Media Suggester]
    end

    %% External Resources
    W1 --> WeatherAPI[OpenWeather API]
    W2 --> DB[(PostgreSQL)]
    W3 --> Gemini[Google Gemini LLM]
    W4 --> DB
    W5 --> DB

    %% Responses back
    n8n_Workflows -- JSON Response --> Bot
    Bot -- Send Message --> User

    %% Styling
    style n8n_Workflows fill:#f5f5f5,stroke:#333,stroke-dasharray: 5 5
    style Bot fill:#3498db,color:#fff
    style Router fill:#e67e22,color:#fff
    style Gemini fill:#8e44ad,color:#fff
    style DB fill:#2ecc71,color:#fff

```

### Architectural Highlights

* **Decoupled Logic:** The Python bot doesn't know *how* to calculate expenses or fetch the weather; it only knows *where* to send the request. This makes the system extremely easy to update without touching the code.
* **Dedicated Webhooks:** Each command routes to a specific n8n Webhook URL, allowing for independent scaling and debugging of functions.
* **AI Integration:** The `/ai` command bypasses traditional logic and interacts with a specialized n8n AI Agent node.
* **Persistent Storage:** A centralized PostgreSQL instance handles both n8n's internal state and the personal user data (expenses).

---

### Tech Stack

* **Language:** Python 3.11 (Requests based)
* **Orchestration:** n8n
* **Database:** PostgreSQL
* **Deployment:** Docker & Docker Compose

---

## ⚙️ Configuration

### 1. Environment Variables (`.env`)

Create a `.env` file in the root directory:

```env
# Telegram
BOT_TOKEN=your_telegram_bot_token
AUTHORIZED_USERS=123456789,987654321

# n8n Webhooks (Replace with your n8n instance URLs)
N8N_WEBHOOK_START=http://n8n:5678/webhook/start
N8N_WEBHOOK_METEO=http://n8n:5678/webhook/meteo
N8N_WEBHOOK_MENU=http://n8n:5678/webhook/menu
N8N_WEBHOOK_SPESA=http://n8n:5678/webhook/spesa
N8N_WEBHOOK_MOVIES=http://n8n:5678/webhook/movies
N8N_WEBHOOK_BOOKS=http://n8n:5678/webhook/books
N8N_WEBHOOK_AI=http://n8n:5678/webhook/ai

```

---

## 🐳 Deployment

### Start the containers

```bash
docker compose up -d --build

```

### Check Bot Logs

```bash
docker logs -f control_center_bot

```

---

## 🔐 Security & Logging

* **Access Control:** Only User IDs listed in `AUTHORIZED_USERS` can interact with the bot. Unauthorized attempts are blocked and logged.
* **Structured Logging:** All events (unauthorized access, commands, AI requests, critical errors) are saved in `logs/security.log` in **JSON format** for easy auditing.
* **Isolation:** Each component runs in a dedicated Docker network; databases are not exposed to the public internet.

---

## 🧠 Project Philosophy

> **Simple, Modular, Controlled.**
> No external cloud dependencies, no vendor lock-in.
> Fully self-hosted, fully transparent.

---

## 🧑‍💻 Author

**Andrea Prozzo** 📧 [and.prozzo@gmail.com](mailto:and.prozzo@gmail.com)

---

## 📄 License

Personal / Experimental use.

---

