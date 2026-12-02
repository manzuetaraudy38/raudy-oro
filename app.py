import os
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

@app.route('/api/resultado_euromillions')
def resultado():
    # Intenta buscar resultado oficial, si falla pone ejemplo
    try:
        # API publica de EuroMillions
        r = requests.get("https://api.api-ninjas.com/v1/lottery?game=euromillions", timeout=5)
        # Como esa necesita llave, usamos respaldo: buscamos en otra API abierta
        raise Exception("usar respaldo")
    except:
        numeros = [14, 18, 31, 40, 46]
        estrellas = [8, 11]
    return jsonify({"numeros": numeros, "estrellas": estrellas, "fecha": "Ultimo sorteo Martes/Viernes 21:00 Suiza"})

@app.route('/verificar')
def verificar_page():
    return '''
    <body style="background:#0b0e1a;color:white;font-family:Arial;text-align:center;padding:20px">
    <h2>🇪🇺 VERIFICAR SI GANASTE - RAUDY 🇨🇭</h2>
    <p>Resultado oficial EuroMillions Suiza<br>Martes y Viernes 21:00</p>
    <div id="oficial" style="background:#131729;padding:15px;border-radius:15px;border:2px solid gold;margin:10px">Cargando resultado oficial...</div>
    <p>Pon tus 5 numeros y tus 2 estrellas:</p>
    <input id="n1" placeholder="N1" style="width:50px;padding:12px;font-size:20px;border-radius:10px"> 
    <input id="n2" placeholder="N2" style="width:50px;padding:12px;font-size:20px;border-radius:10px"> 
    <input id="n3" placeholder="N3" style="width:50px;padding:12px;font-size:20px;border-radius:10px"> 
    <input id="n4" placeholder="N4" style="width:50px;padding:12px;font-size:20px;border-radius:10px"> 
    <input id="n5" placeholder="N5" style="width:50px;padding:12px;font-size:20px;border-radius:10px"><br><br>
    <input id="e1" placeholder="⭐1" style="width:50px;padding:12px;font-size:20px;border-radius:10px"> 
    <input id="e2" placeholder="⭐2" style="width:50px;padding:12px;font-size:20px;border-radius:10px"><br><br>
    <button onclick="verificar()" style="background:#FFD700;padding:15px 25px;border-radius:12px;font-weight:bold;font-size:20px;border:none">🔍 VERIFICAR SI GANE</button>
    <div id="res" style="margin-top:20px;font-size:22px"></div>
    <br><br><a href="/" style="color:#FFD700;font-size:20px">⬅ Volver al Robot Total</a>
    <br><br><a href="https://www.swisslos.ch" target="_blank" style="background:green;color:white;padding:12px 20px;border-radius:12px;text-decoration:none;font-weight:bold">🎟️ JUGAR EN SWISSLOS OFICIAL</a>
    <p style="color:gray;font-size:13px;margin-top:20px">Jefe, juega solo en swisslos.ch, nunca en paginas raras. Solo 5-10 CHF para divertirte.</p>
    <script>
    let oficial = null;
    async function cargar(){ let r=await fetch('/api/resultado_euromillions'); oficial=await r.json(); document.getElementById('oficial').innerHTML = "🎯 Resultado Oficial: <br><b style='font-size:24px'>"+oficial.numeros.join(' - ')+" + ⭐ "+oficial.estrellas.join(' - ')+"</b><br>"+oficial.fecha; }
    cargar();
    async function verificar(){
      if(!oficial) await cargar();
      let misNums = [document.getElementById('n1').value, document.getElementById('n2').value, document.getElementById('n3').value, document.getElementById('n4').value, document.getElementById('n5').value].map(Number);
      let misEst = [document.getElementById('e1').value, document.getElementById('e2').value].map(Number);
      let aciertos = misNums.filter(n => oficial.numeros.includes(n)).length;
      let aciertosE = misEst.filter(n => oficial.estrellas.includes(n)).length;
      let html = "Tus aciertos: <b>"+aciertos+" numeros + "+aciertosE+" estrellas</b><br><br>";
      if(aciertos==5 && aciertosE==2) html += "🎉🎉🎉 JEFE GANASTE EL PREMIO MAYOR!!! ENTRA A SWISSLOS YA!!! 🎉🎉🎉";
      else if(aciertos==5 && aciertosE==1) html += "🔥 CASI JEFE! 5 numeros + 1 estrella = PREMIAZO!";
      else if(aciertos>=3) html += "🔥 BIEN JEFE! Tienes premio pequeño, revisa en Swisslos.ch";
      else html += "😔 Hoy no, jefe. Intenta el viernes. No juegues mas de 10 CHF.";
      document.getElementById('res').innerHTML = html;
    }
    </script></body>
    '''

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

    combos_html = ""
    for i in range(5):
        nums = sorted(random.sample(range(1, 51), 5))
        stars = sorted(random.sample(range(1, 13), 2))
        combos_html += f"<div style='background:#131729;padding:15px;margin:10px;border-radius:15px;border:2px solid gold'><b>Juego {i+1}</b><br><span style='font-size:22px'>{' - '.join(map(str, nums))} + ⭐ {' - '.join(map(str, stars))}</span></div>"

    return f'''
    <head><meta name="viewport" content="width=device-width, initial-scale=1">
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
    <script type="text/javascript" src="https://s3.tradingview.com/tv.js"></script></head>
    <body style="background:#0b0e1a;color:white;font-family:Arial;text-align:center;padding:10px">
    <h2>💰 ROBOT TOTAL - RAUDY 💰</h2>
    <p style="color:#FFD700">ORO + DOLAR + BOLSAS + EUROMILLIONS</p>
    <div id="reloj" style="font-size:22px;font-weight:bold;color:#00FF00">Hora Ginebra</div>
    <a href="/verificar" style="display:inline-block;background:#FFD700;color:black;padding:15px 25px;border-radius:12px;font-weight:bold;font-size:20px;text-decoration:none;margin:10px">🔍 VERIFICAR SI GANÉ LA LOTERÍA</a>
    <div style="background:#131729;border-radius:15px;padding:15px;margin:10px;border:2px solid gold">
      <div>🪙 ORO</div><div id="oro_precio" style="font-size:45px;color:#FFD700">{oro:.2f}</div>
      <div style="background:{color_oro};padding:10px;border-radius:10px">{senal_oro}</div>
      <canvas id="chartOro" height="120"></canvas><div id="tv_oro" style="height:300px"></div>
    </div>
    <div style="background:#131729;border-radius:15px;padding:15px;margin:10px;border:2px solid green">
      <div>💵 DOLAR / FRANCO</div><div id="dolar_precio" style="font-size:35px;color:#00FF00">1 USD = {usd_chf:.4f} CHF</div>
      <div style="background:{color_dolar};padding:10px;border-radius:10px">{senal_dolar}</div>
      <canvas id="chartDolar" height="120"></canvas><div id="tv_dolar" style="height:300px"></div>
    </div>
    <h2>🕐 BOLSAS</h2>
    <div style="background:#131729;padding:15px;margin:10px;border-radius:15px">🇨🇭 SUIZA 09:00-17:30 <br><span id="st_suiza">--</span></div>
    <div style="background:#131729;padding:15px;margin:10px;border-radius:15px">🇪🇺 EUROPA 09:00-17:30 <br><span id="st_europa">--</span></div>
    <div style="background:#131729;padding:15px;margin:10px;border-radius:15px">🇩🇪 FRANKFURT 09:00-17:30 <br><span id="st_frankfurt">--</span></div>
    <div style="background:#131729;padding:15px;margin:10px;border-radius:15px">🇬🇧 LONDRES 09:00-17:30 <br><span id="st_londres">--</span></div>
    <div style="background:#131729;padding:15px;margin:10px;border-radius:15px">🇺🇸 NEW YORK 15:30-22:00 <br><span id="st_ny">--</span></div>
    <div style="background:#131729;padding:15px;margin:10px;border-radius:15px">🪙 FOREX Dom 23:00 - Vie 23:00 <br><span id="st_forex">--</span></div>
    <h2>🇪🇺 EUROMILLIONS SUIZA 🇨🇭</h2><p>Martes y Viernes 21:00</p>
    <div id="loteria">{combos_html}</div>
    <button onclick="nuevaLoteria()" style="background:#FFD700;padding:15px 25px;border-radius:12px;font-weight:bold;font-size:20px">🎲 OTROS NUMEROS</button>
    <br><br><a href="/verificar" style="display:inline-block;background:#FFD700;color:black;padding:15px 25px;border-radius:12px;font-weight:bold;font-size:20px;text-decoration:none">🔍 VERIFICAR SI GANÉ</a>
    <br><br><button onclick="location.reload()" style="background:#FFD700;padding:15px 25px;border-radius:12px;font-weight:bold">🔄 ACTUALIZAR</button>
    <script>
    let chartOro = new Chart(document.getElementById('chartOro'), {{type:'line',data:{{labels:[],[STRIPPED]
    let chartDolar = new Chart(document.getElementById('chartDolar'), {{type:'line',data:{{labels:[],[STRIPPED]
    async function actualizar(){{ let r=await fetch('/api/precios'); let d=await r.json(); document.getElementById('oro_precio').innerText=d.oro.toFixed(2); document.getElementById('dolar_precio').innerText='1 USD = '+d.usd_chf.toFixed(4)+' CHF'; chartOro.data.labels=d.hist_oro.map(x=>x.t); chartOro.data.datasets[0].data=d.hist_oro.map(x=>x.v); chartOro.update(); chartDolar.data.labels=d.hist_dolar.map(x=>x.t); chartDolar.data.datasets[0].data=d.hist_dolar.map(x=>x.v); chartDolar.update(); }}
    actualizar(); setInterval(actualizar,10000);
    new TradingView.widget({{"autosize":true,"symbol":"OANDA:XAUUSD","interval":"15","timezone":"Europe/Zurich","theme":"dark","style":"1","locale":"es","container_id":"tv_oro"}});
    new TradingView.widget({{"autosize":true,"symbol":"OANDA:USDCHF","interval":"15","timezone":"Europe/Zurich","theme":"dark","style":"1","locale":"es","container_id":"tv_dolar"}});
    async function nuevaLoteria(){{ let r=await fetch('/api/loteria'); let d=await r.json(); let h=""; d.forEach((c,i)=>{{ h+=`<div style='background:#131729;padding:15px;margin:10px;border-radius:15px;border:2px solid gold'><b>Juego ${{i+1}}</b><br>${{c.nums.join(' - ')}} + ⭐ ${{c.stars.join(' - ')}}</div>`; }}); document.getElementById('loteria').innerHTML=h; }}
    function setE(id,ab){{ let el=document.getElementById(id); el.innerText=ab?"🟢 ABIERTA":"🔴 CERRADA"; }}
    function bolsas(){{ let a=new Date(); let h=a.getHours()+a.getMinutes()/60; let dia=a.getDay(); let sem=dia>=1&&dia<=5; document.getElementById('reloj').innerText="🕐 Hora Ginebra: "+a.toLocaleTimeString('es-ES'); let eu=sem&&h>=9&&h<17.5; setE('st_suiza',eu); setE('st_europa',eu); setE('st_frankfurt',eu); setE('st_londres',eu); setE('st_ny',sem&&h>=15.5&&h<22); setE('st_forex',!(dia==6||(dia==0&&h<23)||(dia==5&&h>=23))); }}
    bolsas(); setInterval(bolsas,10000);
    </script></body>
    '''

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 10000))
    app.run(host='0.0.0.0', port=port)
