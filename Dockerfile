# Base image (leggera, compatibile ARM)
FROM python:3.11-slim

# Cartella di lavoro dentro il container
WORKDIR /app

# Dipendenze
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copia codice applicativo
COPY app/ ./app

# Avvio del bot
CMD ["python", "-u", "app/bot.py"]
