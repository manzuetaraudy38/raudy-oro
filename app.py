from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return """
    <body style="background:#0b0e1a;color:white;font-family:Arial;text-align:center;padding:10px">
    <h2>🤖 ROBOT RAUDY - DOLAR Y ORO</h2>
    <h2 id="senal" style="color:orange">ESPERANDO SEÑAL...</h2>
    <p>💵 DOLAR: <b id="dolar">...</b> | 🥇 ORO: <b id="oro">...</b></p>
    <button onclick="activarVoz()" style="background:#FFD700;padding:15px 25px;border-radius:12px;font-weight:bold;font-size:18px">🔊 ACTIVAR VOZ - DALE CLICK AQUI</button>
    <p>Temporalidad: <a href="/?tf=1">1m</a> | <a href="/?tf=5">5m</a> | <a href="/?tf=15">15m</a> | <a href="/?tf=60">1h</a> | <a href="/?tf=240">4h</a></p>

    <h3>💵 DOLAR - DXY</h3>
    <div id="tv_dolar"></div>
    <h3>🥇 ORO - GOLD</h3>
    <div id="tv_oro"></div>

    <script src="https://s3.tradingview.com/tv.js"></script>
    <script>
    let tf = new URLSearchParams(location.search).get('tf') || '60';
    new TradingView.widget({autosize:true,symbol:"TVC:DXY",interval:tf,timezone:"Europe/Zurich",theme:"dark",style:"1",locale:"es",container_id:"tv_dolar",height:300});
    new TradingView.widget({autosize:true,symbol:"OANDA:XAUUSD",interval:tf,timezone:"Europe/Zurich",theme:"dark",style:"1",locale:"es",container_id:"tv_oro",height:300});

    let vozOn = false;
    let ultimaSenal = "";
    function hablar
