# 📊 AMFX Trader Signal Bot

Bot ini menerima sinyal trading via **Webhook POST** (misalnya dari TradingView) lalu meneruskan ke **Telegram** (private & group).

## 🚀 Deploy di Railway
1. Upload project ini ke GitHub
2. Hubungkan repo ke Railway
3. Set **Environment Variables** di Railway:
   - `TELEGRAM_BOT_TOKEN=xxxx`
   - `TELEGRAM_CHAT_ID=xxxx`
   - `GROUP_CHAT_ID=xxxx`
4. Railway akan otomatis jalankan bot.

## 🔗 Webhook Endpoint
