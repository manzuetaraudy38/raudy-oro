from flask import Flask, jsonify
import requests, random
from collections import deque
import time
app = Flask(__name__)

historial_oro = deque(maxlen=50)
historial_dolar = deque(maxlen=50)

def get_precios():
    try:
        r1 = requests.get("https://data-asg.goldprice.org/dbXRates/USD", timeout=5).json()
        oro = r1['items'][0]['curr']
    except:
        oro = 2650.0
    try:
        r2 = requests.get("https://open.er-api.com/v6/latest/USD", timeout=5).json()
        usd_chf = r2['rates']['CHF']
    except:
        usd_chf = 0.88
    return oro, usd_chf

@app.route('/api/precios')
def api_precios():
    oro, usd_chf = get_precios()
    ahora = time.strftime("%H:%M:%S")
    historial_oro.append({"t": ahora, "v": oro})
    historial_dolar.append({"t": ahora, "v": usd_chf})
    return jsonify({"oro": oro, "usd_chf": usd_chf, "hist_oro": list(historial_oro), "hist_dolar": list(historial_dolar)})

@app.route('/api/loteria')
def api_loteria():
    combos = []
    for i in range(5):
        nums = sorted(random.sample(range(1, 51), 5))
        stars = sorted(random.sample(range(1, 13), 2))
        combos.append({"nums": nums, "stars": stars})
    return jsonify(combos)

@app.route('/')
def home():
    oro, usd_chf = get_precios()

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

    # Loteria inicial
    combos_html = ""
    for i in range(5):
        nums = sorted(random.sample(range(1, 51), 5))
        stars = sorted(random.sample(range(1, 13), 2))
        combos_html += f"<div class='carte' style='border-color:#FFD700'><b>🎯 Juego {i+1}</b><br><span style='font-size:22px'>{' - '.join(map(str, nums))} + ⭐ {' - '.join(map(str, stars))}</span></div>"

    html = f'''
    <head
