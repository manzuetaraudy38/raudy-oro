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

@app.route("/api/precios")
def api_precios():
    oro, usd_chf = get_precios()
    ahora = time.strftime("%H:%M:%S")
    historial_oro.append({"t": ahora, "v": oro})
    historial_dolar.append({"t": ahora, "v": usd_chf})
    return jsonify({"oro": oro, "usd_chf": usd_chf, "hist_oro": list(historial_oro), "hist_dolar": list(historial_dolar)})

@app.route("/api/loteria")
def api_loteria():
    combos = []
    for i in range(5):
        nums = sorted(random.sample(range(1, 51), 5))
        stars = sorted(random.sample(range(1, 13), 2))
        combos.append({"nums": nums, "stars": stars})
    return jsonify(combos)

@app.route("/api/resultado_euromillions")
def resultado():
    return jsonify({"numeros": [14, 18, 31, 40, 46], "estrellas": [8, 11], "fecha": "Ultimo sorteo Martes/Viernes 21:00 Suiza"})

@app.route("/verificar")
def verificar_page():
    html = []
    html.append("<body style='background:#0b0e1a;color:white;font-family:Arial;text-align:center;padding:20px'>")
    html.append("<h2>VERIFICAR SI GANASTE - RAUDY</h2>")
    html.append("<p>EuroMillions Suiza - Martes y Viernes 21:00</p>")
    html.append("<div id='oficial' style='background:#131729;padding:15px;border-radius:15px;border:2px solid gold;margin:10px'>Cargando resultado...</div>")
    html.append("<p>Pon tus numeros:</p>")
    html.append("<input id='n1' placeholder='N1' style='width:50px;padding:12px;font-size:20px'> ")
    html.append("<input id='n2' placeholder='N2' style='width:50px;padding:12px;font-size:20px'> ")
    html.append("<input id='n3' placeholder='N3' style='width:50px;padding:12px;font-size:20px'> ")
    html.append("<input id='n4' placeholder='N4' style='width:50px;padding:12px;font-size:20px'> ")
    html.append("<input id='n5' placeholder='N5' style='width:50px;padding:12px;font-size:20px'><br><br>")
    html.append("<input id='e1' placeholder='E1' style='width:50px;padding:12px;font-size:20px'> ")
    html.append("<input id='e2' placeholder='E2' style='width:50px;padding:12px;font-size:20px'><br><br>")
    html.append("<button onclick='verificar()' style='background:#FFD700;padding:15px 25px;border-radius:12px;font-weight:bold;font-size:20px'>VERIFICAR SI GANE</button>")
    html.append("<div id='res' style='margin-top:20px;font-size:22px'></div>")
    html.append("<br><br><a href='/' style='color:#FFD700;font-size:20px'>Volver al Robot Total</a>")
    html.append("<br><br><a href='https://www.swisslos.ch' target='_blank' style='background:green;color:white;padding:12px 20px;border-radius:12px;text-decoration:none;font-weight:bold'>JUGAR EN SWISSLOS OFICIAL</a>")
    html.append("<script>")
    html.append("let oficial=null;")
    html.append("async function cargar(){ let r=await fetch('/api/resultado_euromillions'); oficial=await r.json(); document.getElementById('oficial').innerHTML='Resultado Oficial: <b>'+oficial.numeros.join(' - ')+' + '+oficial.estrellas.join(' - ')+'</b><br>'+oficial.fecha; }")
    html.append("cargar();")
    html.append("async function verificar(){ if(!oficial) await cargar(); let misNums=[document.getElementById('n1').value,document.getElementById('n2').value,document.getElementById('n3').value,document.getElementById('n4').value,document.getElementById('n5').value].map(Number); let misEst=[document.getElementById('e1').value,document.getElementById('e2').value].map(Number); let a=misNums.filter(n=>oficial.numeros.includes(n)).length; let b=misEst.filter(n=>oficial.estrellas.includes(n)).length; let h='Tus aciertos: '+a+' numeros + '+b+' estrellas<br><br>'; if(a==5 && b==2) h+='GANASTE EL PREMIO MAYOR JEFE!'; else if(a>=3) h+='BIEN JEFE! Tienes premio pequeno'; else h+='Hoy no jefe, intenta el viernes'; document.getElementById('res').innerHTML=h; }")
    html.append("</script></body>")
    return "".join(html)

@app.route("/")
def home():
    oro, usd_chf = get_precios()
    if oro < 2600:
        senal_oro = "COMPRA ORO - ESTA BARATO, JEFE"
        color_oro = "green"
    elif oro < 2700:
        senal_oro = "ESPERA - PRECIO NORMAL, JEFE"
        color_oro = "orange"
    else:
        senal_oro = "NO COMPRES - ESTA CARO, JEFE"
        color_oro = "red"
    if usd_chf < 0.87:
        senal_dolar = "COMPRA DOLAR - ESTA BARATO, JEFE"
        color_dolar = "green"
    elif usd_chf < 0.90:
        senal_dolar = "ESPERA - DOLAR NORMAL, JEFE"
        color_dolar = "orange"
    else:
        senal_dolar = "NO COMPRES DOLAR - ESTA CARO, JEFE"
        color_dolar = "red"

    combos_html = ""
    for i in range(5):
        nums = sorted(random.sample(range(1, 51), 5))
        stars = sorted(random.sample(range(1, 13), 2))
        combos_html += "<div style='background:#131729;padding:15px;margin:10px;border-radius:15px;border:2px solid gold'><b>Juego " + str(i+1) + "</b><br><span style='font-size:22px'>" + " - ".join(map(str, nums)) + " + " + " - ".join(map(str, stars)) + "</span></div>"

    parts = []
    parts.append("<head><meta name='viewport' content='width=device-width, initial-scale=1'><script src='https://cdn.jsdelivr.net/npm/chart.js'></script><script src='https://s3.tradingview.com/tv.js'></script></head>")
    parts.append("<body style='background:#0b0e1a;color:white;font-family:Arial;text-align:center;padding:10px'>")
    parts.append("<h2>ROBOT TOTAL - RAUDY</h2><p style='color:#FFD700'>ORO + DOLAR + BOLSAS + EUROMILLIONS</p>")
    parts.append("<div id='reloj' style='font-size:22px;font-weight:bold;color:#00FF00'>Hora Ginebra</div>")
    parts.append("<a href='/verificar' style='display:inline-block;background:#FFD700;color:black;padding:15px 25px;border-radius:12px;font-weight:bold;font-size:20px;text-decoration:none;margin:10px'>VERIFICAR SI GANE LA LOTERIA</a>")
    parts.append("<div style='background:#131729;border-radius:15px;padding:15px;margin:10px;border:2px solid gold'><div>ORO</div><div id='oro_precio' style='font-size:45px;color:#FFD700'>" + str(round(oro,2)) + "</div><div style='background:" + color_oro + ";padding:10px;border-radius:10px'>" + senal_oro + "</div><canvas id='chartOro' height='120'></canvas><div id='tv_oro' style='height:300px'></div></div>")
    parts.append("<div style='background:#131729;border-radius:15px;padding:15px;margin:10px;border:2px solid green'><div>DOLAR / FRANCO</div><div id='dolar_precio' style='font-size:35px;color:#00FF00'>1 USD = " + str(round(usd_chf,4)) + " CHF</div><div style='background:" + color_dolar + ";padding:10px;border-radius:10px'>" + senal_dolar + "</div><canvas id='chartDolar' height='120'></canvas><div id='tv_dolar' style='height:300px'></div></div>")
    parts.append("<h2>BOLSAS</h2>")
    parts.append("<div style='background:#131729;padding:15px;margin:10px;border-radius:15px'>SUIZA 09:00-17:30 <br><span id='st_suiza'>--</span></div>")
    parts.append("<div style='background:#131729;padding:15px;margin:10px;border-radius:15px'>EUROPA 09:00-17:30 <br><span id='st_europa'>--</span></div>")
    parts.append("<div style='background:#131729;padding:15px;margin:10px;border-radius:15px'>FRANKFURT 09:00-17:30 <br><span id='st_frankfurt'>--</span></div>")
    parts.append("<div style='background:#131729;padding:15px;margin:10px;border-radius:15px'>LONDRES 09:00-17:30 <br><span id='st_londres'>--</span></div>")
    parts.append("<div style='background:#131729;padding:15px;margin:10px;border-radius:15px'>NEW YORK 15:30-22:00 <br><span id='st_ny'>--</span></div>")
    parts.append("<div style='background:#131729;padding:15px;margin:10px;border-radius:15px'>FOREX Dom 23:00 - Vie 23:00 <br><span id='st_forex'>--</span></div>")
    parts.append("<h2>EUROMILLIONS SUIZA</h2><p>Martes y Viernes 21:00</p>")
    parts.append("<div id='loteria'>" + combos_html + "</div>")
    parts.append("<button onclick='nuevaLoteria()' style='background:#FFD700;padding:15px 25px;border-radius:12px;font-weight:bold;font-size:20px'>OTROS NUMEROS</button>")
    parts.append("<br><br><a href='/verificar' style='display:inline-block;background:#FFD700;color:black;padding:15px 25px;border-radius:12px;font-weight:bold;font-size:20px;text-decoration:none'>VERIFICAR SI GANE</a>")
    parts.append("<br><br><button onclick='location.reload()' style='background:#FFD700;padding:15px 25px;border-radius:12px;font-weight:bold'>ACTUALIZAR</button>")
    parts.append("<script>")
    parts.append("let chartOro = new Chart(document.getElementById('chartOro'), {type:'line',data:{labels:[],datasets:[{label:'ORO',data:[],borderColor:'#FFD700'}]}});")
    parts.append("let chartDolar = new Chart(document.getElementById('chartDolar'), {type:'line',data:{labels:[],datasets:[{label:'USDCHF',data:[],borderColor:'#00FF00'}]}});")
    parts.append("async function actualizar(){ let r=await fetch('/api/precios'); let d=await r.json(); document.getElementById('oro_precio').innerText=d.oro.toFixed(2); document.getElementById('dolar_precio').innerText='1 USD = '+d.usd_chf.toFixed(4)+' CHF'; chartOro.data.labels=d.hist_oro.map(x=>x.t); chartOro.data.datasets[0].data=d.hist_oro.map(x=>x.v); chartOro.update(); chartDolar.data.labels=d.hist_dolar.map(x=>x.t); chartDolar.data.datasets[0].data=d.hist_dolar.map(x=>x.v); chartDolar.update(); }")
    parts.append("actualizar(); setInterval(actualizar,10000);")
    parts.append("new TradingView.widget({autosize:true,symbol:'OANDA:XAUUSD',interval:'15',timezone:'Europe/Zurich',theme:'dark',style:'1',locale:'es',container_id:'tv_oro'});")
    parts.append("new TradingView.widget({autosize:true,symbol:'OANDA:USDCHF',interval:'15',timezone:'Europe/Zurich',theme:'dark',style:'1',locale:'es',container_id:'tv_dolar'});")
    parts.append("async function nuevaLoteria(){ let r=await fetch('/api/loteria'); let d=await r.json(); let h=''; d.forEach((c,i)=>{ h+='<div style=\"background:#131729;padding:15px;margin:10px;border-radius:15px;border:2px solid gold\"><b>Juego '+(i+1)+'</b><br>'+c.nums.join(' - ')+' + '+c.stars.join(' - ')+'</div>'; }); document.getElementById('loteria').innerHTML=h; }")
    parts.append("function setE(id,ab){ let el=document.getElementById(id); el.innerText=ab?'ABIERTA':'CERRADA'; }")
    parts.append("function bolsas(){ let a=new Date(); let h=a.getHours()+a.getMinutes()/60; let dia=a.getDay(); let sem=dia>=1&&dia<=5; document.getElementById('reloj').innerText='Hora Ginebra: '+a.toLocaleTimeString('es-ES'); let eu=sem&&h>=9&&h<17.5; setE('st_suiza',eu); setE('st_europa',eu); setE('st_frankfurt',eu); setE('st_londres',eu); setE('st_ny',sem&&h>=15.5&&h<22); setE('st_forex',!(dia==6||(dia==0&&h<23)||(dia==5&&h>=23))); }")
    parts.append("bolsas(); setInterval(bolsas,10000);")
    parts.append("</script></body>")
    return "".join(parts)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
