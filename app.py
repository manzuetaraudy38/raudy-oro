import os
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html><head><meta name="viewport" content="width=device-width, initial-scale=1">
    <style>body{font-family:Arial; padding:15px;} .caja{border:2px solid #000; padding:15px; border-radius:15px; margin-bottom:15px;} h1{text-align:center;}</style>
    </head><body>
    <h1>🏆 ORO JEFE - 5 MIN EN VIVO 🏆</h1>
    <p style="text-align:center;">Si ves esto, jefe, YA FUNCIONA, jefe.</p>

    <div class="caja" style="background:#ffeaa7;">
    <h2>📊 COMO LEER, JEFE:</h2>
    <p><b>Linea VERDE arriba de ROJA = COMPRA, jefe.</b></p>
    <p><b>Linea VERDE abajo de ROJA = VENTA, jefe.</b></p>
    <p><b>RSI abajo de 30 = BARATO, COMPRA, jefe.</b></p>
    <p><b>RSI arriba de 70 = CARO, VENDE, jefe.</b></p>
    <h3>✅ COMPRA EN BOLSA SI BAJA A: 3,640 - 3,650 USD</h3>
    <h3>🔴 NO COMPRES A 3,665 USD - ESPERA, JEFE</h3>
    <h3>✅ COMPRA EN RD A: 2,800 - 3,500 DOP / gramo 14K</h3>
    </div>

    <div class="tradingview-widget-container">
      <div id="tradingview_oro"></div>
      <script type="text/javascript" src="https://s3
