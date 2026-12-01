from flask import Flask
import requests
app = Flask(__name__)

def get_precios():
    try:
        # ORO en USD - precio real
        r1 = requests.get("https://data-asg.goldprice.org/dbXRates/USD", timeout=5).json()
        oro = r1['items'][0]['curr']  # precio onza oro en USD
    except:
        oro = 2650.0
    try:
        # DOLAR a FRANCO SUIZO
        r2 = requests.get("https://open.er-api.com/v6/latest/USD", timeout=5).json()
        usd_chf = r2['rates']['CHF']
        eur_usd = r2['rates']['EUR']
    except:
        usd_chf = 0.88
        eur_usd = 0.92
    return oro, usd_chf

@app.route('/')
def home():
    oro, usd_chf = get_precios()

    # TU ESTRATEGIA, JEFE - TU LA PUEDES CAMBIAR
    # Si oro baja de 2600 = BARATO, jefe
    # Si USD/CHF baja de 0.87 = DOLAR BARATO, jefe
    if oro < 2600:
        senal_oro = "✅ COMPRA ORO - ESTA BARATO, JEFE"
        color_oro = "green"
    elif oro < 2700:
        senal_oro = "🟡 ESPERA - PRECIO NORMAL, JEFE"
        color_oro = "orange"
    else:
        senal_oro = "🔴 NO COMPRES - ESTA CARO, JEFE"
        color_oro = "red"

    if usd_chf < 0.87:
        senal_dolar = "✅ COMPRA DOLAR - ESTA BARATO, JEFE"
        color_dolar = "green"
    elif usd_chf < 0.90:
        senal_dolar = "🟡 ESPERA - DOLAR NORMAL, JEFE"
        color_dolar = "orange"
    else:
        senal_dolar = "🔴 NO COMPRES DOLAR - ESTA CARO, JEFE"
        color_dolar = "red"

    html = f'''
    <body style="background:#0b0e1a;color:white;font-family:Arial;text-align:center;padding:10px">
    <h2 style="font-size:30px">💰 ROBOT NEGOCIANTE - RAUDY 💰</h2>
    <p style="color:#FFD700">ORO + DOLAR - PRECIO REAL</p>

    <div style="background:#131729;border-radius:15px;padding:15px;margin:10px;border:2px solid gold">
      <div style="font-size:22px">🪙 ORO - XAU/USD</div>
      <div style="font-size:45px;font-weight:bold;color:#FFD700">${oro:.2f}</div>
      <div style="font-size:20px;background:{color_oro};padding:10px;border-radius:10px;font-weight:bold">{senal_oro}</div>
      <p style="font-size:14px;color:gray">Si baja de $2600 = BUENO PARA COMPRAR, jefe</p>
    </div>

    <div style="background:#131729;border-radius:15px;padding:15px;margin:10px;border:2px solid green">
      <div style="font-size:22px">💵 DOLAR / FRANCO SUIZO</div>
      <div style="font-size:45px;font-weight:bold;color:#00FF00">1 USD = {usd_chf:.4f} CHF</div>
      <div style="font-size:20px;background:{color_dolar};padding:10px;border-radius:10px;font-weight:bold">{senal_dolar}</div>
      <p style="font-size:14px;color:gray">Si baja de 0.87 = DOLAR BARATO, jefe</p>
    </div>

    <button onclick="location.reload()" style="background:#FFD700;padding:15px 25px;border-radius:12px;font-weight:bold;font-size:22px;border:none">🔄 ACTUALIZAR PRECIO</button>
    <br><br>
    <button onclick="activarVoz()" style="background:green;color:white;padding:14px 20px;border-radius:12px;font-weight:bold;font-size:20px;border:none">🔊 ACTIVAR VOZ</button>
    <p style="font-size:13px;color:gray;margin-top:15px">Robot de aviso, jefe. No compra solo. Tu decides, jefe. No inviertas lo que no puedes perder, jefe.</p>
    <script>
    function activarVoz(){{ let t="Robot negociante activado jefe. Oro en {oro:.0f} dolares. Dolar en {usd_chf:.2f} francos. {senal_oro} {senal_dolar}"; let v=new SpeechSynthesisUtterance(t); v.lang='es-ES'; speechSynthesis.speak(v); }}
    </script>
    </body>
    '''
    return html

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
