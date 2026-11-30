from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return """
    <body style="background:#0b0e1a;color:white;font-family:Arial;text-align:center;padding:10px">
    <h2>🤖 ROBOT RAUDY - TE HABLA</h2>
    <h2 id="senal" style="color:orange">ESPERANDO SEÑAL...</h2>
    <p>🥇 ORO: <b id="oro">...</b> | 💶 EURO: <b id="euro">...</b></p>
    <button onclick="activarVoz()" style="background:#FFD700;padding:15px 25px;border-radius:12px;font-weight:bold;font-size:18px">🔊 ACTIVAR VOZ - DALE CLICK AQUI</button>
    <p>Temporalidad: <a href="/?tf=1">1m</a> | <a href="/?tf=5">5m</a> | <a href="/?tf=15">15m</a> | <a href="/?tf=60">1h</a> | <a href="/?tf=240">4h</a></p>

    <h3>💶 EURO vs DOLAR</h3>
    <div id="tv_euro"></div>
    <h3>🥇 ORO - GOLD</h3>
    <div id="tv_oro"></div>

    <script src="https://s3.tradingview.com/tv.js"></script>
    <script>
    let tf = new URLSearchParams(location.search).get('tf') || '60';
    new TradingView.widget({autosize:true,symbol:"OANDA:EURUSD",interval:tf,timezone:"Europe/Zurich",theme:"dark",style:"1",locale:"es",container_id:"tv_euro",height:300});
    new TradingView.widget({autosize:true,symbol:"OANDA:XAUUSD",interval:tf,timezone:"Europe/Zurich",theme:"dark",style:"1",locale:"es",container_id:"tv_oro",height:300});

    let vozOn = false;
    let ultimaSenal = "";
    function hablar(texto){
        if(!vozOn) return;
        let v = new SpeechSynthesisUtterance(texto);
        v.lang = 'es-ES';
        speechSynthesis.speak(v);
    }
    function activarVoz(){
        vozOn = true;
        hablar("Robot Raudy activado. Te aviso cuando haya señal de compra.");
        document.getElementById('senal').innerText = "VOZ ACTIVADA - TE AVISO JEFE";
    }
    async function checar(){
        try{
            let r1 = await fetch('https://data-api.binance.vision/api/v3/ticker/price?symbol=PAXGUSDT').then(r=>r.json());
            let
