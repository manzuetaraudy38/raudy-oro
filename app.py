import os
from flask import Flask
app = Flask(__name__)

@app.route("/")
def home():
    html = "<html><head><meta name='viewport' content='width=device-width, initial-scale=1'>"
    html += "<style>body{font-family:Arial; padding:15px;} .caja{border:2px solid #000; padding:15px; border-radius:15px; margin-bottom:15px;}</style>"
    html += "</head><body>"
    html += "<h1>ORO JEFE - 5 MIN EN VIVO</h1>"
    html += "<div class='caja' style='background:#ffeaa7;'>"
    html += "<h2>COMO LEER, JEFE:</h2>"
    html += "<p><b>Linea VERDE arriba de ROJA = COMPRA, jefe.</b></p>"
    html += "<p><b>Linea VERDE abajo de ROJA = VENTA, jefe.</b></p>"
    html += "<p><b>RSI abajo de 30 = BARATO, COMPRA, jefe.</b></p>"
    html += "<p><b>RSI arriba de 70 = CARO, VENDE, jefe.</b></p>"
    html += "<h3>COMPRA EN BOLSA SI BAJA A: 3640 - 3650 USD</h3>"
    html += "<h3>NO COMPRES A 3665 USD - ESPERA, JEFE</h3>"
    html += "<h3>COMPRA EN RD A: 2800 - 3500 DOP / gramo 14K</h3>"
    html += "</div>"
    html += "<div id='tradingview_oro'></div>"
    html += "<script type='text/javascript' src='https://s3.tradingview.com/tv.js'></script>"
    html += "<script type='text/javascript'>"
    html += "new TradingView.widget({width:'100%', height:500, symbol:'OANDA:XAUUSD', interval:'5', timezone:'Europe/Zurich', theme:'light', style:'1', locale:'es', toolbar_bg:'#f1f3f6', enable_publishing:false, container_id:'tradingview_oro'});"
    html += "</script>"
    html += "</body></html>"
    return html

@app.route("/health")
def health():
    return "OK"

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
