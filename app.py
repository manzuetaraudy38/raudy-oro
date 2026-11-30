from flask import Flask
import requests
app = Flask(__name__)
def precio(s):
    url = f"https://data-api.binance.vision/api/v3/ticker/price?symbol={s}"
    return float(requests.get(url, timeout=10).json()['price'])
@app.route('/')
def home():
    try:
        oro = precio("PAXGUSDT")
        euro = precio("EURUSDT")
        if oro < 3600 and euro > 1.08:
            msg = "ORO BARATO - EURO ALTO - COMPRAR ORO"
            s_oro = "COMPRAR ORO"
            s_euro = "ESPERAR EURO"
            color = "green"
        elif oro > 3650 and euro < 1.08:
            msg = "ORO CARO - EURO BARATO - COMPRAR EURO"
            s_oro = "VENDER ORO"
            s_euro = "COMPRAR EURO"
            color = "red"
        else:
            msg = "MERCADO EN ESPERA - NO ENTRAR TODAVIA"
            s_oro = "ESPERAR"
            s_euro = "ESPERAR"
            color = "orange"
        return f"""<body style="background:#0a0a1a;color:white;font-family:Arial;text-align:center;padding:20px">
        <h1>🤖 ROBOT RAUDY - ORO vs EURO</h1>
        <h2 style="color:{color}">{msg}</h2>
        <div style="display:flex;gap:15px;justify-content:center">
        <div style="background:#1a1a2e;padding:20px;border-radius:15px;width:40%"><h2>🥇 ORO</h2><h1>${oro:.2f}</h1><h2 style="color:{color}">{s_oro}</h2></div>
        <div style="background:#1a1a2e;padding:20px;border-radius:15px;width:40%"><h2>💶 EURO vs DOLAR</h2><h1>{euro:.5f}</h1><h2 style="color:{color}">{s_euro}</h2></div>
        </div><p>Cuando cae ORO, sube EURO - Cuando cae EURO, sube ORO</p></body>"""
    except Exception as e:
        return f"Error: {e}"
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
