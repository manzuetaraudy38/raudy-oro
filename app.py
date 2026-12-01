from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    html = '''
    <body style="background:#0b0e1a;color:white;font-family:Arial;text-align:center;padding:10px">
    <h2>ROBOT RAUDY - DOLAR Y ORO</h2>
    <h2 id="senal" style="color:orange">ESPERANDO SENAL...</h2>
    <p>DOLAR: <b id="dolar">...</b> | ORO: <b id="oro">...</b></p>
    <button onclick="activarVoz()" style="background:#FFD700;padding:15px 25px;border-radius:12px;font-weight:bold;font-size:18px">ACTIVAR VOZ - DALE CLICK AQUI</button>
    <p>Temporalidad: <a href="/?tf=1">1m</a> | <a href="/?tf=5">5m</a> | <a href="/?tf=15">15m</a> | <a href="/?tf=60">1h</a> | <a href="/?tf=240">4h</a></p>
    <h3>DOLAR - DXY</h3>
    <div id="tv_dolar"></div>
    <h3>ORO - GOLD</h3>
    <div id="tv_oro"></div>
    <script src="https://s3.tradingview.com/tv.js"></script>
    <script>
    let tf = new URLSearchParams(location.search).get('tf') || '60';
    new TradingView.widget({autosize:true,symbol:"TVC:DXY",interval:tf,timezone:"Europe/Zurich",theme:"dark",style:"1",locale:"es",container_id:"tv_dolar",height:300});
    new TradingView.widget({autosize:true,symbol:"OANDA:XAUUSD",interval:tf,timezone:"Europe/Zurich",theme:"dark",style:"1",locale:"es",container_id:"tv_oro",height:300});
    let vozOn = false;
    let ultimaSenal = "";
    function hablar(t){ if(!vozOn) return; let v = new SpeechSynthesisUtterance(t); v.lang='es-ES'; speechSynthesis.speak(v); }
    function activarVoz(){ vozOn=true; hablar("Robot Raudy activado. Te aviso cuando suba el dolar o baje el oro."); document.getElementById('senal').innerText="VOZ ACTIVADA - TE AVISO JEFE"; }
    async function checar(){
        try{
            let r1 = await fetch('https://data-api.binance.vision/api/v3/ticker/price?symbol=PAXGUSDT').then(r=>r.json());
            let r2 = await fetch('https://data-api.binance.vision/api/v3/ticker/price?symbol=EURUSDT').then(r=>r.json());
            let oro = parseFloat(r1.price);
            let euro = parseFloat(r2.price);
            let dolar = 100 / euro * 1.09;
            document.getElementById('oro').innerText = oro.toFixed(2);
            document.getElementById('dolar').innerText = dolar.toFixed(2);
            let senal = document.getElementById('senal');
            let msg = "";
            if(oro < 3600){
                msg = "COMPRAR ORO - ORO BAJO";
                senal.style.color="lime"; senal.innerText=msg;
                if(ultimaSenal!=msg){ hablar("Jefe, el oro bajo. Es momento de comprar oro."); }
            } else if(oro > 3650){
                msg = "ORO CARO - ESPERAR";
                senal.style.color="red"; senal.innerText=msg;
                if(ultimaSenal!=msg){ hablar("Jefe, el oro esta caro. No compres ahora. Espera."); }
            } else if(euro < 1.08){
                msg = "DOLAR SUBIO - COMPRAR DOLAR";
                senal.style.color="lime"; senal.innerText=msg;
                if(ultimaSenal!=msg){ hablar("Jefe, el dolar subio. Es momento de comprar dolar."); }
            } else {
                msg="ESPERAR"; senal.style.color="orange"; senal.innerText="MERCADO EN ESPERA - NO ENTRAR";
            }
            ultimaSenal = msg;
        }catch(e){}
    }
    checar();
    setInterval(checar, 10000);
    </script>
    </body>
    '''
    return html

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
