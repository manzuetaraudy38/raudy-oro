from flask import Flask

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Raudy Oro - Juego del Jefe</title>
<style>
body{background:#0d0d0d;color:#fff;text-align:center;font-family:Arial;padding:20px;margin:0}
h1{color:gold;font-size:32px;margin-bottom:5px}
#flecha{font-size:45px;color:gold}
#contenedor{position:relative;width:320px;height:320px;margin:10px auto}
#ruleta{width:320px;height:320px;border-radius:50%;border:10px solid gold;transition:transform 4.5s cubic-bezier(.12,.8,.08,1);background:conic-gradient(#c0392b 0deg 45deg,#222 45deg 90deg,#f39c12 90deg 135deg,#222 135deg 180deg,#c0392b 180deg 225deg,#222 225deg 270deg,#27ae60 270deg 315deg,#222 315deg 360deg);position:relative}
.numero{position:absolute;left:50%;top:50%;font-weight:bold;font-size:20px;transform-origin:0 0}
#centro{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);background:gold;color:#000;width:80px;height:80px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-weight:bold;font-size:28px;border:4px solid #fff;z-index:2}
button{background:gold;color:#000;border:0;padding:18px 45px;font-size:24px;font-weight:bold;border-radius:40px}
button:disabled{background:#555;color:#aaa}
#resultado{font-size:24px;margin:25px 10px;min-height:80px;font-weight:bold}
#intentos{font-size:20px;color:gold;font-weight:bold}
.whatsapp{display:inline-block;background:#25D366;color:#fff;text-decoration:none;padding:16px 28px;border-radius:35px;font-size:20px;margin-top:12px}
</style>
</head>
<body>
<h1>RAUDY ORO</h1>
<p><b>JUEGO DEL JEFE</b><br>Gira la ruleta, jefe<br>Si sale el <b style="color:#2ecc71">19</b>, tu cadena<br><s>39 CHF</s> a solo <b style="color:#2ecc71">19 CHF</b></p>
<div id="intentos">Te quedan 5 oportunidades, jefe</div>
<div id="flecha">&#9660;</div>
<div id="contenedor"><div id="ruleta"></div><div id="centro">19</div></div>
<button id="boton" onclick="girar()">GIRAR, JEFE</button>
<div id="resultado">Toca GIRAR, jefe</div>
<p style="font-size:14px;color:#888">Jugar es gratis, jefe. 5 oportunidades, jefe.<br>Envios a toda Suiza</p>
<script>
const MI_WHATSAPP = "41767574050";
const MAX_INTENTOS = 5;
const ESPERA = 5 * 60 * 1000;
const premios = ["5","10","CASI","50","10","CASI","19 GANA","5"];
const ruleta = document.getElementById("ruleta");
const boton = document.getElementById("boton");
premios.forEach((texto,i)=>{
  const div=document.createElement("div");
  div.className="numero"; div.textContent=texto;
  const angulo=i*45+22.5;
  div.style.transform="rotate("+angulo+"deg) translate(105px,-50%) rotate(90deg)";
  ruleta.appendChild(div);
});

// TRUCO SECRETO DEL JEFE: ?reset=jefe
if(window.location.search.includes("reset=jefe")){
  localStorage.removeItem("raudy_intentos");
  localStorage.removeItem("raudy_bloqueo");
  localStorage.removeItem("raudy_ganado");
}

let intentos = parseInt(localStorage.getItem("raudy_intentos") || "0");
let bloqueoHasta = parseInt(localStorage.getItem("raudy_bloqueo") || "0");
let yaGano = localStorage.getItem("raudy_ganado") === "1";
let reloj = null;

function botonWhatsApp(){
  const mensaje=encodeURIComponent("Jefe, gane la ruleta de Raudy Oro, salio el 19. Quiero mi cadena a 19 CHF en vez de 39 CHF");
  return "<a class='whatsapp' href='https://wa.me/"+MI_WHATSAPP+"?text="+mensaje+"'>Reclamar por WhatsApp, jefe</a>";
}

function actualizar(){
  if(yaGano){
    boton.disabled = true;
    boton.textContent = "YA GANASTE, JEFE";
    document.getElementById("intentos").innerHTML = "Ya ganaste tu cadena, jefe";
    document.getElementById("resultado").innerHTML = "GANASTE, JEFE. Salio el 19<br>Tu cadena a 19 CHF, jefe<br>" + botonWhatsApp();
    return;
  }
  const ahora = Date.now();
  if(bloqueoHasta > ahora){
    boton.disabled = true;
    const falta = Math.ceil((bloqueoHasta - ahora)/1000);
    const min = Math.floor(falta/60), seg = falta % 60;
    document.getElementById("intentos").innerHTML = "Se acabaron tus 5 oportunidades, jefe";
    document.getElementById("resultado").innerHTML = "Espera, jefe: " + min + ":" + (seg<10?"0":"") + seg + "<br>y te doy 5 oportunidades mas, jefe";
    boton.textContent = "ESPERA, JEFE";
    if(!reloj) reloj = setInterval(actualizar, 1000);
  } else {
    if(bloqueoHasta !== 0){
      intentos = 0; bloqueoHasta = 0;
      localStorage.setItem("raudy_intentos","0");
      localStorage.setItem("raudy_bloqueo","0");
      document.getElementById("resultado").innerHTML = "Ya tienes 5 oportunidades nuevas, jefe. Gira, jefe";
      hablar("Ya paso el tiempo, jefe. Tienes cinco oportunidades nuevas, jefe. Gira, jefe.");
    }
    if(reloj){ clearInterval(reloj); reloj=null; }
    boton.disabled = false;
    boton.textContent = "GIRAR, JEFE";
    document.getElementById("intentos").innerHTML = "Te quedan " + (MAX_INTENTOS - intentos) + " oportunidades, jefe";
  }
}

let audio=null;
function sonido(freq,dur,tipo="square",vol=0.15,cuando=0){
  if(!audio) audio=new (window.AudioContext||window.webkitAudioContext)();
  const o=audio.createOscillator(), g=audio.createGain();
  o.type=tipo; o.frequency.value=freq;
  g.gain.setValueAtTime(vol,audio.currentTime+cuando);
  g.gain.exponentialRampToValueAtTime(0.001,audio.currentTime+cuando+dur);
  o.connect(g); g.connect(audio.destination);
  o.start(audio.currentTime+cuando); o.stop(audio.currentTime+cuando+dur);
}
function ruidoRuleta(){
  let tiempo=0, espera=70;
  for(let i=0;i<45;i++){ setTimeout(()=>sonido(1200,0.05,"square",0.12),tiempo); tiempo+=espera; espera+=7; }
  [196,196,247,294].forEach((f,i)=>sonido(f,0.35,"triangle",0.2,i*1.0));
}
function sonidoGana(){ [523,659,784,1047,784,1047].forEach((f,i)=>sonido(f,0.4,"triangle",0.25,i*0.18)); }
function sonidoPierde(){ [392,330,262].forEach((f,i)=>sonido(f,0.35,"triangle",0.2,i*0.25)); }
function hablar(texto){
  try{
    window.speechSynthesis.cancel();
    const voz=new SpeechSynthesisUtterance(texto);
    voz.lang="es-ES"; voz.rate=1.0; voz.pitch=1.1;
    const v=window.speechSynthesis.getVoices().find(v=>v.lang.startsWith("es"));
    if(v) voz.voice=v;
    window.speechSynthesis.speak(voz);
  }catch(e){}
}

let girando=false, rotacion=0, primeraVez=true;
function girar(){
  if(girando || boton.disabled || yaGano) return;
  girando=true; boton.disabled=true;
  intentos++;
  localStorage.setItem("raudy_intentos", intentos);
  document.getElementById("intentos").innerHTML = "Te quedan " + (MAX_INTENTOS - intentos) + " oportunidades, jefe";

  if(primeraVez){ hablar("Bienvenido a Raudy Oro, jefe. Tienes cinco oportunidades, jefe. Si sale el diecinueve, tu cadena a diecinueve francos, jefe."); primeraVez=false; }
  else { hablar("Girando, jefe. Suerte, jefe."); }
  ruidoRuleta();
  document.getElementById("resultado").innerHTML="Girando, jefe...";

  let indice = Math.random() < 0.15 ? 6 : [0,1,2,3,4,5,7][Math.floor(Math.random()*7)];
  rotacion += 360*6 + (360 - (indice*45+22.5)) - (rotacion % 360);
  ruleta.style.transform="rotate("+rotacion+"deg)";

  setTimeout(()=>{
    girando=false;
    if(indice===6){
      yaGano = true;
      localStorage.setItem("raudy_ganado","1");
      sonidoGana();
      hablar("Ganaste, jefe. Salio el diecinueve, jefe. Tu cadena a diecinueve francos en vez de treinta y nueve, jefe. Toca el boton verde y escribeme por WhatsApp, jefe.");
      actualizar();
    } else {
      sonidoPierde();
      hablar("Casi, jefe. Salio el "+premios[indice]+", jefe.");
      document.getElementById("resultado").innerHTML="Salio el "+premios[indice]+", jefe. Casi, jefe.";
      if(intentos >= MAX_INTENTOS){
        bloqueoHasta = Date.now() + ESPERA;
        localStorage.setItem("raudy_bloqueo", bloqueoHasta);
        setTimeout(()=>hablar("Se acabaron tus cinco oportunidades, jefe. Espera cinco minutos, jefe, y te doy cinco mas, jefe."), 1500);
      }
      actualizar();
    }
  },4600);
}
actualizar();
</script>
</body>
</html>
"""

@app.route("/")
def inicio():
    return HTML

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
