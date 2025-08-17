# Quotex Signal Bot (Telegram)

Free, simple **signal bot** that calculates technical signals (EMA crossover + RSI + Bollinger Band breakout)
on popular pairs using public exchange data (via `ccxt`). It **does not** auto-trade on Quotex; it only sends
signals to Telegram, so you can take the trades manually on Quotex.

> ⚠️ Binary options / fixed-time trades are high risk. This bot is for **education** and **signals only**.

---

## Features
- Pick exchange: Binance or Bybit (spot market via `ccxt`).
- Timeframes: 1m, 5m, 15m, 1h (configurable).
- Pairs: e.g., `BTC/USDT`, `ETH/USDT`, `EUR/USDT` (map to Quotex assets like BTC/USD etc.).
- Strategies included:
  - **EMA Cross + RSI** confluence.
  - **Bollinger Band Breakout** (with squeeze filter).
- Telegram delivery with inline buttons to start/stop, choose timeframe/pairs.
- Rate-limited fetching and debounced signal alerts.

## Quick Start

1. **Install Python 3.10+**

2. **Create a bot** with @BotFather on Telegram. Note your `BOT_TOKEN`.

3. **Clone/Download** this folder and install deps:
   ```bash
   pip install -r requirements.txt
   ```

4. **Edit `config.yaml`** (pairs, timeframe, thresholds) and set environment variable:
   ```bash
   export TELEGRAM_BOT_TOKEN="YOUR_BOT_TOKEN_HERE"
   ```
   (On Windows PowerShell: `setx TELEGRAM_BOT_TOKEN "YOUR_BOT_TOKEN_HERE"` then reopen terminal.)

5. **Run the bot**:
   ```bash
   python bot.py
   ```

6. On Telegram, open your bot and send `/start`. Use the buttons to subscribe to signals.

## Map to Quotex
- If Quotex shows `BTC/USD`, use `BTC/USDT` on the data side (price action is highly correlated).
- Choose the timeframe in the bot to match your intended contract duration (e.g., 5m candles for 5–15m trades).

## Notes & Limitations
- This project **does not perform trades** and has **no affiliation** with Quotex.
- Data is pulled from public exchanges; slight pricing differences vs. Quotex may exist.
- Always test on demo first.

## License
MIT
