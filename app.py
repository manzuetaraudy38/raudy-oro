from flask import Flask, jsonify
import requests
from collections import deque
import time
app = Flask(__name__)

# Guardamos historial para el gráfico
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
    return jsonify({
        "oro": oro,
        "usd_chf": usd_chf,
        "hist_oro": list(historial_oro),
        "hist_dolar": list(historial_dolar)
    })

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

    html = f'''
    <head><meta name="viewport" content="width=device-width, initial-scale=1">
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
    <script type="text/javascript" src="https://s3.tradingview.com/tv.js"></script>
    </head>
    <body style="background:#0b0e1a;color:white;font-family:Arial;text-align:center;padding:10px">
    <h2 style="font-size:30px">💰 ROBOT NEGOCIANTE - RAUDY 💰</h2>
    <p style="color:#FFD700">ORO + DOLAR - PRECIO REAL + GRAFICO</p>

    <div style="background:#131729;border-radius:15px;padding:15px;margin:10px;border:2px solid gold">
      <div style="font-size:22px">🪙 ORO - XAU/USD</div>
      <div id="oro_precio" style="font-size:45px;font-weight:bold;color:#FFD700">${oro:.2f}</div>
      <div style="font-size:20px;background:{color_oro};padding:10px;border-radius:10px;font-weight:bold">{senal_oro}</div>
      <canvas id="chartOro" height="120"></canvas>
      <p style="font-size:13px;color:gray">Gráfico en vivo - se actualiza solo cada 10 segundos</p>
      <div id="tv_oro" style="height:300px;margin-top:10px"></div>
    </div>

    <div style="background:#131729;border-radius:15px;padding:15px;margin:10px;border:2px solid green">
      <div style="font-size:22px">💵 DOLAR / FRANCO SUIZO</div>
      <div id="dolar_precio" style="font-size:45px;font-weight:bold;color:#00FF00">1 USD = {usd_chf:.4f} CHF</div>
      <div style="font-size:20px;background:{color_dolar};padding:10px;border-radius:10px;font-weight:bold">{senal_dolar}</div>
      <canvas id="chartDolar" height="120"></canvas>
      <p style="font-size:13px;color:gray">Gráfico en vivo - se actualiza solo cada 10 segundos</p>
      <div id="tv_dolar" style="height:300px;margin-top:10px"></div>
    </div>

    <button onclick="location.reload()" style="background:#FFD700;padding:15px 25px;border-radius:12px;font-weight:bold;font-size:22px;border:none">🔄 ACTUALIZAR PRECIO</button>
    <br><br>
    <button onclick="activarVoz()" style="background:green;color:white;padding:14px 20px;border-radius:12px;font-weight:bold;font-size:20px;border:none">🔊 ACTIVAR VOZ</button>
    <p style="font-size:13px;color:gray;margin-top:15px">Robot de aviso, jefe. No compra solo. Tu decides, jefe. No inviertas lo que no puedes perder, jefe.</p>

    <script>
    let chartOro = new Chart(document.getElementById('chartOro'), {{
        type: 'line',
        data: {{ labels: [], datasets: [{{ label: 'ORO USD', data: [], borderColor: '#FFD700', backgroundColor: 'rgba(255,215,0,0.2)', fill: true, tension: 0.4 }}] }},
        options: {{ plugins: {{ legend: {{ labels: {{ color: 'white' }} }} }}, scales: {{ x: {{ ticks: {{ color: 'white' }} }}, y: {{ ticks: {{ color: 'white' }} }} }} }}
    }});
    let chartDolar = new Chart(document.getElementById('chartDolar'), {{
        type: 'line',
        data: {{ labels: [], datasets: [{{ label: 'USD/CHF', data: [], borderColor: '#00FF00', backgroundColor: 'rgba(0,255,0,0.2)', fill: true, tension: 0.4 }}] }},
        options: {{ plugins: {{ legend: {{ labels: {{ color: 'white' }} }} }}, scales: {{ x: {{ ticks: {{ color: 'white' }} }}, y: {{ ticks: {{ color: 'white' }} }} }} }}
    }});

    async function actualizar() {{
        let r = await fetch('/api/precios');
        let d = await r.json();
        document.getElementById('oro_precio').innerText = d.oro.toFixed(2);
        document.getElementById('dolar_precio').innerText = '1 USD = ' + d.usd_chf.toFixed(4) + ' CHF';
        chartOro.data.labels = d.hist_oro.map(x => x.t);
        chartOro.data.datasets[0].data = d.hist_oro.map(x => x.v);
        chartOro.update();
        chartDolar.data.labels = d.hist_dolar.map(x => x.t);
        chartDolar.data.datasets[0].data = d.hist_dolar.map(x => x.v);
        chartDolar.update();
    }}
    actualizar();
    setInterval(actualizar, 10000);

    // Grafico profesional TradingView
    new TradingView.widget({{"autosize": true, "symbol": "OANDA:XAUUSD", "interval": "15", "timezone": "Europe/Zurich", "theme": "dark", "style": "1", "locale": "es", "container_id": "tv_oro"}});
    new TradingView.widget({{"autosize": true, "symbol": "OANDA:USDCHF", "interval": "15", "timezone": "Europe/Zurich", "theme": "dark", "style": "1", "locale": "es", "container_id": "tv_dolar"}});

    function activarVoz(){{ let t="Robot negociante activado jefe. Oro en {oro:.0f} dolares. Dolar en {usd_chf:.2f} francos. {senal_oro} {senal_dolar}"; let v=new SpeechSynthesisUtterance(t); v.lang='es-ES'; speechSynthesis.speak(v); }}
    </script>
    </body>
    '''
    return html

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
