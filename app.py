from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    html = '''
    <body style="background:#0b0e1a;color:white;font-family:Arial;text-align:center;padding:8px;margin:0">
    <h2 style="font-size:26px">ROBOT RAUDY - DOLAR Y ORO</h2>
    <h2 id="senal" style="color:orange;font-size:24px">ESPERANDO SENAL...</h2>
    <div style="display:flex;gap:8px;justify-content:center">
      <div style="background:#131729;border-radius:15px;padding:12px;flex:1">
        <div style="font-size:18px">DOLAR</div>
        <div id="dolar" style="font-size:44px;font-weight:bold;color:#FFD700">...</div>
        <div id="dolar_dir" style="font-size:18px">...</div>
      </div>
      <div style="background:#131729;border-radius:15px;padding:12px;flex:1">
        <div style="font-size:18px">ORO</div>
        <div id="oro" style="font-size:44px;font-weight:bold;color:#FFD700">...</div>
        <div id="oro_dir" style="font-size:18px">...</div>
      </div>
    </div>
    <button onclick="activarVoz()" style="background:#FFD700;padding:14px 20px;border-radius:12px;font-weight:bold;font-size:20px;margin:10px;border:none">ACTIVAR VOZ - DALE CLICK AQUI</button>
    <div style="font-size:18px">Temporalidad: <a href="/?tf=1" style="color:white">1m</a> | <a href="/?tf=5" style="color:white">5m</a> | <a href="/?tf=15" style="color:white">15m</a> | <a href="/?tf=60" style="color:white">1h</a> | <a href="/?tf=240" style="color:white">4h</a></div>

    <h3 style="font-size:24px">GRAFICO DOLAR - DXY</h3>
    <iframe id="f_dolar" src="https://s3.tradingview.com/external-embedding/embed-widget-advanced-chart.html?symbol=ICE%3ADXY&interval=60&theme=dark&style=1&locale=es" style="width:100%;height:420px;border:none"></iframe>

    <h3 style="font-size:24px">GRAFICO ORO - XAUUSD</h3>
    <iframe id="f_oro" src="https://s3.tradingview.com/external-embedding/embed-widget-advanced-chart.html?symbol=OANDA%3AXAUUSD&interval=60&theme=dark&style=1&locale=es" style="width:100%;height:420px;border:none"></iframe>

    <script>
    let tf = new URLSearchParams(location.search).get('tf') || '60';
    document.getElementById('f_dolar').src = "https://s3.tradingview.com/external-embedding/embed-widget-advanced-chart.html?symbol=ICE%3ADXY&interval="+tf+"&theme=dark&style=1&locale=es";
    document.getElementById('f_oro').src = "https://s3.tradingview.com/external-embedding/embed-widget-advanced-chart.html?symbol=OANDA%3AXAUUSD&interval="+tf+"&theme=dark&style=1&locale=es";
    let vozOn=false; let ultimaSenal=""; let ultimoDolar=0; let ultimoOro=0;
    function hablar(t){ if(!vozOn) return; let v=new SpeechSynthesisUtterance(t); v.lang='es-ES'; speechSynthesis.speak(v); }
    function activarVoz(){ vozOn=true; hablar("Robot Raudy activado. Te aviso cuando suba el dolar o baje el oro."); document.getElementById('senal').innerText="VOZ ACTIVADA - TE AVISO JEFE"; }
    async function checar(){
        try{
            let r1=await fetch('https://data-api.binance.vision/api/v3/ticker/price?symbol=PAXGUSDT').then(r=>r.json());
            let r2=await fetch('https://data-api.binance.vision/api/v3/ticker/price?symbol=EURUSDT').then(r=>r.json());
            let oro=parseFloat(r1.price); let euro=parseFloat(r2.price); let dolar=100/euro*1.09;
            document.getElementById('oro').innerText=oro.toFixed(2);
            document.getElementById('dolar').innerText=dolar.toFixed(2);
            if(ultimoOro!=0){
              document.getElementById('oro_dir').innerText = oro>ultimoOro ? "SUBIENDO" : oro<ultimoOro ? "BAJANDO" : "IGUAL";
              document.getElementById('dolar_dir').innerText = dolar>ultimoDolar ? "SUBIENDO" : dolar<ultimoDolar ? "BAJANDO" : "IGUAL";
            }
            ultimoOro=oro; ultimoDolar=dolar;
            let senal=document.getElementById('senal'); let msg="";
            if(oro<3600){ msg="COMPRAR ORO - ORO BAJO"; senal.style.color="lime"; senal.innerText=msg; if(ultimaSenal!=msg){ hablar("Jefe, el oro bajo. Es momento de comprar oro."); } }
            else if(euro<1.08){ msg="DOLAR SUBIO - COMPRAR DOLAR"; senal.style.color="lime"; senal.innerText=msg; if(ultimaSenal!=msg){ hablar("Jefe, el dolar subio. Es momento de comprar dolar."); } }
            else if(oro>3650){ msg="ORO CARO - ESPERAR"; senal.style.color="red"; senal.innerText=msg; if(ultimaSenal!=msg){ hablar("Jefe, el oro esta caro. Espera."); } }
            else { msg="ESPERAR"; senal.style.color="orange"; senal.innerText="MERCADO EN ESPERA - NO ENTRAR"; }
            ultimaSenal=msg;
        }catch(e){}
    }
    checar(); setInterval(checar,10000);
    </script>
    </body>
    '''
    return html
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
