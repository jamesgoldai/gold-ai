import yfinance as yf
import requests
import time
import threading
from flask import Flask

TOKEN = "9119353093:AAHlfJQmyoJ-2kaAPTLUTtZsNowvBsPrbvc"
CHAT_ID = "8039668802"
balance = 1000.0
in_trade = None
entry_price = 0
sl = 0
tp = 0

app = Flask(__name__)
@app.route('/')
def home():
    return f"Gold AI Running! Balance: ${balance} Trade: {in_trade}"

def send(msg):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    try:
        requests.post(url, data={"chat_id": CHAT_ID, "text": msg})
    except: pass

def run_ai():
    global balance, in_trade, entry_price, sl, tp
    send("🟢 VIRTUAL GOLD AI ON CLOUD!\n💰 Fake Balance: $1000\nRisk: $2 Loss / $4 Win\nI will run 24/7 even if your phone is OFF")
    while True:
        try:
            df = yf.download("GLD", period="5d", interval="15m", auto_adjust=False)
            df.columns = [col[0] if isinstance(col, tuple) else col for col in df.columns]
            last = df.iloc[-1]
            price = float(last['Close']) * 10
            recent_high = float(df['High'].iloc[-20:-1].max()) * 10
            recent_low = float(df['Low'].iloc[-20:-1].min()) * 10
            last_low = float(last['Low']) * 10
            last_high = float(last['High']) * 10
            if in_trade == "BUY":
                if price <= sl:
                    balance -= 2
                    send(f"❌ VIRTUAL BUY LOST\nLoss: -$2\n💰 Balance: ${balance:.2f}")
                    in_trade = None
                elif price >= tp:
                    balance += 4
                    send(f"✅ VIRTUAL BUY WON!\nProfit: +$4\n💰 Balance: ${balance:.2f}")
                    in_trade = None
            elif in_trade == "SELL":
                if price >= sl:
                    balance -= 2
                    send(f"❌ VIRTUAL SELL LOST\nLoss: -$2\n💰 Balance: ${balance:.2f}")
                    in_trade = None
                elif price <= tp:
                    balance += 4
                    send(f"✅ VIRTUAL SELL WON!\nProfit: +$4\n💰 Balance: ${balance:.2f}")
                    in_trade = None
            if in_trade is None:
                swept_low = last_low < recent_low and price > recent_low
                broke_high = price > recent_high
                swept_high = last_high > recent_high and price < recent_high
                broke_low = price < recent_low
                if swept_low and broke_high:
                    in_trade = "BUY"; entry_price = price; sl = price - 2; tp = price + 4
                    send(f"🟢 VIRTUAL BUY OPENED\nEntry: ${price:.2f}\nSL: ${sl:.2f} (Lose $2)\nTP: ${tp:.2f} (Win $4)")
                elif swept_high and broke_low:
                    in_trade = "SELL"; entry_price = price; sl = price + 2; tp = price - 4
                    send(f"🔴 VIRTUAL SELL OPENED\nEntry: ${price:.2f}\nSL: ${sl:.2f} (Lose $2)\nTP: ${tp:.2f} (Win $4)")
            time.sleep(900)
        except Exception as e:
            print(e); time.sleep(60)

threading.Thread(target=run_ai, daemon=True).start()
if __name__ == "__main__":
    import os
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))
