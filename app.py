import os, requests
from flask import Flask

app = Flask(__name__)

def get_precio_oro():
    try:
        # Precio real del oro en vivo, jefe - API gratis, jefe
        r = requests.get("https://data-asg.goldprice.org/dbXRates/USD", timeout=5)
        data = r.json()
        # Precio por onza en USD, jefe
        precio_onza_usd = data['items'][0]['curr'] if 'items' in data else data[0]['curr']
        # Lo pasamos a gramo, jefe. 1 onza = 31.1035 gramos, jefe
        precio_gramo_24k_usd = precio_onza_usd / 31.1035
        return precio_onza_usd, precio_gramo_24k_usd
    except:
        # Si falla el internet, jefe, usa precio de respaldo, jefe
        return 3221.0, 103.56

@app.route("/")
def home():
    onza, gramo_24k_usd = get_precio_oro()
    
    # Convertimos a CHF y DOP, jefe. 1 USD = 0.88 CHF / 62 DOP aprox, jefe
    gramo_24k_chf = gramo_24k_usd * 0.88
    gramo_14k_chf = gramo_24k_chf * 0.585
    gramo_14k_dop = gramo_24k_usd * 62 * 0.585
    gramo_18k_chf = gramo_24k_chf * 0.75

    # === SEÑAL, JEFE. ¿ES BUEN PRECIO PARA COMPRAR? ===
    # Para oro FISICO 14K en RD, jefe
    if gramo_14k_dop < 3800:
        senal_rd = "✅ BUEN PRECIO PARA COMPRAR EN RD"
        color_rd = "green"
        consejo_rd = "Compra, jefe. Está barato, jefe. Paga maximo 3,500 pesos, jefe."
    elif gramo_14k_dop < 4300:
        senal_rd = "🟡 PRECIO NORMAL - NEGOCIA"
        color_rd = "orange"
        consejo_rd = "Negocia, jefe. No pagues más de 3,500, jefe."
    else:
        senal_rd = "🔴 CARO - NO COMPRES"
        color_rd = "red"
        consejo_rd = "Espera, jefe. Está muy caro, jefe. No compres, jefe."

    # Para oro FISICO 14K en SUIZA, jefe
    if gramo_14k_chf < 55:
        senal_ch = "✅ BUEN PRECIO EN SUIZA"
        color_ch = "green"
        consejo_ch = "Si te venden a menos de 50 CHF, compra, jefe."
    else:
        senal_ch = "🟡 PRECIO NORMAL EN SUIZA"
        color_ch = "orange"
        consejo_ch = "En tienda te cobran 60 CHF, jefe. Busca más barato, jefe."

    return f"""
    <html><head><meta name="viewport" content="width=device-width, initial-scale=1">
    <meta http-equiv="refresh" content="30">
    <style>body{{font-family:Arial; padding:15px;}} .caja{{border:2px solid #000; padding:15px; border-radius:15px; margin-bottom:15px;}} h1{{text-align:center;}}</style>
    </head><body>
    <h1>🏆 ORO JEFE - SEÑAL REAL 🏆</h1>
    <p style="text-align:center;">Se actualiza solo cada 30 segundos, jefe.</p>

    <div class="caja">
    <h2>💰 PRECIO EN VIVO - ORO</h2>
    <h3>Onza Oro 24K: {onza:.2f} USD</h3>
    <h3>1 gramo 24K: {gramo_24k_chf:.2f} CHF</h3>
    <h3>1 gramo 14K: {gramo_14k_chf:.2f} CHF</h3>
    <h3>1 gramo 18K: {gramo_18k_chf:.2f} CHF</h3>
    <h3>1 gramo 14K en RD: {gramo_14k_dop:.0f} DOP</h3>
    </div>

    <div class="caja">
    <h2>🇩🇴 EN RD - ¿COMPRO?</h2>
    <h2 style="color:{color_rd};">{senal_rd}</h2>
    <p>{consejo_rd}</p>
    <h3>✅ PRECIO BUENO: 2,800 - 3,500 DOP / gramo 14K</h3>
    <h3>🟡 PRECIO NORMAL: 3,500 - 4,000 DOP</h3>
    <h3>🔴 PRECIO MALO: Más de 4,000 DOP - NO COMPRES</h3>
    </div>

    <div class="caja">
    <h2>🇨🇭 EN SUIZA - ¿COMPRO?</h2>
    <h2 style="color:{color_ch};">{senal_ch}</h2>
    <p>{consejo_ch}</p>
    <h3>✅ PRECIO BUENO: Menos de 50 CHF / gramo 14K</h3>
    <h3>🟡 PRECIO NORMAL: 50 - 56 CHF</h3>
    <h3>🔴 PRECIO MALO: Más de 60 CHF - NO COMPRES</h3>
    </div>

    <div class="caja" style="background:#ffeaa7;">
    <h2>⭐ REGLA DE ORO DEL JEFE ⭐</h2>
    <p><b>RD:</b> Compra a 3,000 DOP, vende en Suiza a 53 CHF = GANAS, jefe.</p>
    <p><b>NUNCA</b> compres en RD al precio oficial, jefe. Siempre más barato, jefe.</p>
    </div>
    </body></html>
    """

@app.route("/health")
def health():
    return "OK"

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
