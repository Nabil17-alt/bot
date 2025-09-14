import json
import logging
from flask import Flask, request
import requests
from datetime import datetime
import os

app = Flask(__name__)

# ====== Logging Setup ======
if not os.path.exists("logs"):
    os.makedirs("logs")

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("logs/signals.log"),
        logging.StreamHandler()
    ]
)

# ====== Telegram Bot Config ======
TELEGRAM_BOT_TOKEN = "7961226130:AAHeIMzPxc8AI7DHU37gL0Yj8g75jaCoegA"
TELEGRAM_CHAT_ID = "7727052525"          # private chat
# GROUP_CHAT_ID = "-1002542549214"         # group/channel


# ====== Message Formatter ======
def format_message(data):
    pair = data.get("ticker", "Unknown")
    signal_type = data.get("signal", "Signal")
    entry = data.get("entry", "N/A")
    sl = data.get("sl", "N/A")
    tp1 = data.get("tp1", "N/A")
    tp2 = data.get("tp2", "N/A")
    tp3 = data.get("tp3", "N/A")

    return f"""
🚀 <b>AMFX TRADER SIGNAL</b>
<b>PAIR:</b> <u>{pair}</u>
<b>Type:</b> <b>{signal_type.upper()}</b>

📌 <b>ENTRY:</b> <code>{entry}</code>
🛡️ <b>STOP LOSS:</b> <code>{sl}</code>

🎯 <b>TAKE PROFITS:</b>
▪️ TP1: <code>{tp1}</code>
▪️ TP2: <code>{tp2}</code>
▪️ TP3: <code>{tp3}</code>

📊 <b>Status:</b> <i>Active</i>
🕒 <b>Time:</b> <code>{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</code>
"""


# ====== Telegram Sender ======
def send_to_telegram(chat_id, message):
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": chat_id,
        "text": message,
        "parse_mode": "HTML"
    }

    try:
        response = requests.post(url, json=payload, timeout=10)
        if response.status_code == 200:
            logging.info(f"✅ Message sent to {chat_id}")
        else:
            logging.error(f"❌ Failed to send message: {response.text}")
        return response
    except Exception as e:
        logging.error(f"⚠️ Error sending Telegram message: {e}")
        return None


# ====== Webhook Endpoint ======
@app.route("/", methods=["POST"])
def webhook():
    try:
        data = request.get_json()
        if not data or not isinstance(data, dict):
            logging.warning("⚠️ Invalid or missing JSON data received")
            return "Invalid data", 400

        logging.info("📥 Received signal data: %s", data)

        # Format message
        message = format_message(data)

        # Kirim ke private & group
        send_to_telegram(TELEGRAM_CHAT_ID, message)
        # send_to_telegram(GROUP_CHAT_ID, message)

        return "OK", 200

    except Exception as e:
        logging.error(f"🔥 Webhook error: {e}")
        return "Server Error", 500


# ====== Run Flask Server ======
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
