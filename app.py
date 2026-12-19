from flask import Flask

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Raudy Oro - Ruleta</title>
<style>
body{background:#0d0d0d;color:#fff;text-align:center;font-family:Arial;padding:20px;margin:0;overflow-x:hidden}
h1{color:gold;font-size:34px;margin-bottom:5px;text-shadow:0 0 10px gold,0 0 25px orange;animation:brillo 1s infinite alternate}
@keyframes brillo{from{text-shadow:0 0 8px gold}to{text-shadow:0 0 22px gold,0 0 40px orange}}
#flecha{font-size:45px;color:gold;text-shadow:0 0 15px gold}
#contenedor{position:relative;width:320px;height:320px;margin:28px auto}
#luces{position:absolute;inset:0;z-index:3;pointer-events:none}
.bombillo{position:absolute;left:50%;top:50%;width:16px;height:16px;margin:-8px;border-radius:50%;background:#fff7ae;box-shadow:0 0 12px 5px gold;animation:parpadeo .45s infinite alternate}
.bombillo:nth-child(even){background:#ff5a5a;box-shadow:0 0 12px 5px red;animation-delay:.22s}
@keyframes parpadeo{from{opacity:.25;transform:scale(.75)}to{opacity:1;transform:scale(1.2)}}
#contenedor.girando .bombillo{animation-duration:.12s}
#ruleta{width:320px;height:320px;border-radius:50%;border:10px solid gold;box-shadow:0 0 35px gold;transition:transform 4.5s cubic-bezier(.12,.8,.08,1);background:conic-gradient(#c0392b 0deg 45deg,#222 45deg 90deg,#f39c12 90deg 135deg,#222 135deg 180deg,#c0392b 180deg 225deg,#222 225deg 270deg,#27ae60 270deg 315deg,#222 315deg 360deg);position:relative;box-sizing:border-box}
.numero{position:absolute;left:50%;top:50%;width:84px;margin-left:-42px;text-align:center;font-weight:bold;font-size:15px;line-height:1.1;transform-origin:42px 0}
.numero span{font-size:44px;display:block}
#centro{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);background:gold;color:#000;width:80px;height:80px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-weight:bold;font-size:28px;border:4px solid #fff;box-shadow:0 0 25px gold;z-index:2}
button{background:gold;color:#000;border:0;padding:18px 45px;font-size:24px;font-weight:bold;border-radius:40px;cursor:pointer;box-shadow:0 0 20px gold}
button:disabled{background:#555;color:#aaa;box-shadow:none}
#musica{background:#222;color:gold;border:2px solid gold;padding:10px 25px;font-size:16px;margin-bottom:10px;box-shadow:none}
#resultado{font-size:24px;margin:25px 10px;min-height:80px;font-weight:bold}
#intentos{font-size:20px;color:gold;font-weight:bold}
.whatsapp{display:block;background:#25D366;color:#fff;text-decoration:none;padding:16px 28px;border-radius:35px;font-size:20px;margin:12px auto;max-width:320px}
.paypal{display:block;background:#0070BA;color:#fff;text-decoration:none;padding:16px 28px;border-radius:35px;font-size:20px;margin:12px auto;max-width:320px}
.papelito{position:fixed;top:-20px;z-index:9999;pointer-events:none;border-radius:2px}
</style>
</head>
<body>
<h1>RAUDY ORO</h1>
<p>Gira la ruleta<br>Si sale el <b style="color:#2ecc71">19</b>, tu cadena<br><s>39 CHF</s> a solo <b style="color:#2ecc71">19 CHF</b></p>
<button id="musica" onclick="toggleMusica()">Musica: APAGADA</button>
<div id="intentos">Te quedan 5 oportunidades</div>
<div id="flecha">&#9660;</div>
<div id="contenedor"><div id="ruleta"></div><div id="centro">19</div><div id="luces"></div></div>
<button id="boton" onclick="girar()">GIRAR</button>
<div id="resultado">Toca GIRAR</div>
<p style="font-size:14px;color:#888">Jugar es gratis. 5 oportunidades.<br>Envios a toda Suiza</p>
<script>
const MI_WHATSAPP = "41767574050";
const MI_PAYPAL = "https://www.paypal.me/RaudyManzueta/19CHF";
const MAX_INTENTOS = 5;
const ESPERA = 5 * 60 * 1000;
const ESPERA_GANADOR = 30 * 60 * 1000;
const premios = [
  "<span>&#9939;</span>CADENA",
  "<span>&#128141;</span>ANILLO",
  "<span>&#128293;</span>CASI",
  "<span>&#8986;</span>RELOJ",
  "<span>&#128255;</span>GUILLO",
  "<span>&#128293;</span>CASI",
  "<span>&#127942;</span>19 GANA",
  "<span>&#128142;</span>ARETE"
];
const nombres = ["la cadena","el anillo","casi","el reloj","el guillo","casi","el diecinueve","el arete"];
const ruleta = document.getElementById("ruleta");
const boton = document.getElementById("boton");
const contenedor = document.getElementById("contenedor");
const luces = document.getElementById("luces");
for(let i=0;i<24;i++){
  const b=document.createElement("div");
  b.className="bombillo";
  const a=i*15*Math.PI/180;
  b.style.left=(160+Math.cos(a)*172)+"px";
  b.style.top=(160+Math.sin(a)*172)+"px";
  luces.appendChild(b);
}
premios.forEach((texto,i)=>{
  const div=document.createElement("div");
  div.className="numero"; div.innerHTML=texto;
  const angulo=i*45+22.5;
  div.style.transform="rotate("+(angulo-90)+"deg) translate(108px,-50%) rotate(90deg)";
  ruleta.appendChild(div);
});
function confeti(){
  const colores=["#ff3b30","gold","#2ecc71","#3498db","#e84393","#ffffff"];
  for(let i=0;i<150;i++){
    const p=document.createElement("div");
    p.className="papelito";
    const tam=7+Math.random()*8;
    p.style.width=tam+"px";
    p.style.height=(tam*0.5)+"px";
    p.style.left=(Math.random()*100)+"vw";
    p.style.background=colores[Math.floor(Math.random()*colores.length)];
    document.body.appendChild(p);
    const caida=p.animate([
      {transform:"translate(0,0) rotate(0deg)",opacity:1},
      {transform:"translate("+((Math.random()-0.5)*220)+"px,110vh) rotate("+(540+Math.random()*720)+"deg)",opacity:0.9}
    ],{duration:2600+Math.random()*1800,delay:Math.random()*600,easing:"cubic-bezier(.2,.7,.4,1)"});
    caida.onfinish=()=>p.remove();
  }
}
if(window.location.search.includes("reset=jefe")){
  localStorage.removeItem("raudy_intentos");
  localStorage.removeItem("raudy_bloqueo");
  localStorage.removeItem("raudy_ganado");
}
let intentos = parseInt(localStorage.getItem("raudy_intentos") || "0");
let bloqueoHasta = parseInt(localStorage.getItem("raudy_bloqueo") || "0");
let ganoHasta = parseInt(localStorage.getItem("raudy_ganado") || "0");
if(ganoHasta === 1) ganoHasta = 0;
let reloj = null;
function botonesGanador(){
  const mensaje=encodeURIComponent("Hola, gane la ruleta de Raudy Oro, salio el 19. Ya pague 19 CHF por PayPal. Quiero mi cadena");
  return "<a class='paypal' href='"+MI_PAYPAL+"' target='_blank'>Pagar 19 CHF con PayPal</a>" +
         "<a class='whatsapp' href='https://wa.me/"+MI_WHATSAPP+"?text="+mensaje+"'>Enviar comprobante por WhatsApp</a>";
}
function botonConsolacion(){
  const mensaje=encodeURIComponent("Hola, no gane en la ruleta de Raudy Oro. Quiero mi cadena a 29 CHF");
  return "<br><span style='color:gold'>No salio el 19</span><br>" +
         "Pero solo por hoy tu cadena te queda a<br>" +
         "<span style='color:gold;font-size:42px'>29 CHF</span>" +
         "<a class='whatsapp' href='https://wa.me/"+MI_WHATSAPP+"?text="+mensaje+"'>Pedir por WhatsApp</a>";
}
function actualizar(){
  const ahora=Date.now();
  if(ganoHasta>ahora){
    boton.disabled=true; boton.textContent="YA GANASTE";
    const falta=Math.ceil((ganoHasta-ahora)/1000);
    const min=Math.floor(falta/60), seg=falta%60;
    document.getElementById("intentos").innerHTML="Ya ganaste tu cadena";
    document.getElementById("resultado").innerHTML="GANASTE. Salio el 19<br>Tu cadena a 19 CHF<br>"+botonesGanador()+"<br>Podras jugar otra vez en "+min+":"+(seg<10?"0":"")+seg;
    if(!reloj) reloj=setInterval(actualizar,1000);
    return;
  }
  if(ganoHasta!==0){
    ganoHasta=0; intentos=0; bloqueoHasta=0;
    localStorage.removeItem("raudy_ganado");
    localStorage.setItem("raudy_intentos","0");
    localStorage.setItem("raudy_bloqueo","0");
    document.getElementById("resultado").innerHTML="Ya pasaron 30 minutos. Tienes 5 oportunidades nuevas";
    hablar("Ya pasaron treinta minutos. Puedes jugar y ganar otra vez.");
  }
  if(bloqueoHasta>ahora){
    boton.disabled=true;
    const falta=Math.ceil((bloqueoHasta-ahora)/1000);
    const min=Math.floor(falta/60), seg=falta%60;
    document.getElementById("intentos").innerHTML="Se acabaron tus 5 oportunidades";
    document.getElementById("resultado").innerHTML=botonConsolacion()+"<br>Espera: "+min+":"+(seg<10?"0":"")+seg+"<br>y tienes 5 oportunidades mas";
    boton.textContent="ESPERA";
    if(!reloj) reloj=setInterval(actualizar,1000);
  } else {
    if(bloqueoHasta!==0){
      intentos=0; bloqueoHasta=0;
      localStorage.setItem("raudy_intentos","0");
      localStorage.setItem("raudy_bloqueo","0");
      document.getElementById("resultado").innerHTML="Ya tienes 5 oportunidades nuevas. Gira";
      hablar("Ya paso el tiempo. Tienes cinco oportunidades nuevas.");
    }
    if(reloj){clearInterval(reloj);reloj=null;}
    boton.disabled=false; boton.textContent="GIRAR";
    document.getElementById("intentos").innerHTML="Te quedan "+(MAX_INTENTOS-intentos)+" oportunidades";
  }
}
let audio=null;
function iniciarAudio(){ if(!audio) audio=new (window.AudioContext||window.webkitAudioContext)(); if(audio.state==="suspended") audio.resume(); }
function sonido(freq,dur,tipo="square",vol=0.15,cuando=0){
  iniciarAudio();
  const o=audio.createOscillator(),g=audio.createGain();
  o.type=tipo;o.frequency.value=freq;
  g.gain.setValueAtTime(vol,audio.currentTime+cuando);
  g.gain.exponentialRampToValueAtTime(0.001,audio.currentTime+cuando+dur);
  o.connect(g);g.connect(audio.destination);
  o.start(audio.currentTime+cuando);o.stop(audio.currentTime+cuando+dur);
}
let musicaOn=false,musicaTimer=null,nota=0;
const melodia=[523,587,659,784,659,587,523,440,523,587,659,587,523,0,392,440];
function toggleMusica(){
  iniciarAudio(); musicaOn=!musicaOn;
  document.getElementById("musica").textContent=musicaOn?"Musica: ENCENDIDA":"Musica: APAGADA";
  if(musicaOn){
    musicaTimer=setInterval(()=>{
      const f=melodia[nota%melodia.length];
      if(f) sonido(f,0.28,"triangle",0.12);
      if(nota%2===0) sonido(131,0.2,"sine",0.18);
      nota++;
    },300);
  } else clearInterval(musicaTimer);
}
function ruidoRuleta(){
  let tiempo=0,espera=70;
  for(let i=0;i<45;i++){setTimeout(()=>sonido(1200,0.05,"square",0.12),tiempo);tiempo+=espera;espera+=7;}
  [196,196,247,294].forEach((f,i)=>sonido(f,0.35,"triangle",0.2,i*1.0));
}
function sonidoGana(){[523,659,784,1047,784,1047].forEach((f,i)=>sonido(f,0.4,"triangle",0.25,i*0.18));}
function sonidoPierde(){[392,330,262].forEach((f,i)=>sonido(f,0.35,"triangle",0.2,i*0.25));}
function hablar(texto){
  try{
    window.speechSynthesis.cancel();
    const voz=new SpeechSynthesisUtterance(texto);
    voz.lang="es-ES";voz.rate=1.0;voz.pitch=1.1;
    const v=window.speechSynthesis.getVoices().find(v=>v.lang.startsWith("es"));
    if(v) voz.voice=v;
    window.speechSynthesis.speak(voz);
  }catch(e){}
}
let girando=false,rotacion=0,primeraVez=true;
function girar(){
  if(girando||boton.disabled||ganoHasta>Date.now()) return;
  if(!musicaOn) toggleMusica();
  girando=true;boton.disabled=true;
  contenedor.classList.add("girando");
  intentos++;localStorage.setItem("raudy_intentos",intentos);
  document.getElementById("intentos").innerHTML="Te quedan "+(MAX_INTENTOS-intentos)+" oportunidades";
  if(primeraVez){hablar("Bienvenido a Raudy Oro. Tienes cinco oportunidades. Si sale el diecinueve, tu cadena a diecinueve francos.");primeraVez=false;}
  else hablar("Girando. Suerte.");
  ruidoRuleta();
  document.getElementById("resultado").innerHTML="Girando...";
  let indice=Math.random()<0.15?6:[0,1,2,3,4,5,7][Math.floor(Math.random()*7)];
  rotacion+=360*6+(360-(indice*45+22.5))-(rotacion%360);
  ruleta.style.transform="rotate("+rotacion+"deg)";
  setTimeout(()=>{
    girando=false;
    contenedor.classList.remove("girando");
    if(indice===6){
      ganoHasta=Date.now()+ESPERA_GANADOR;
      localStorage.setItem("raudy_ganado",ganoHasta);
      sonidoGana();
      confeti();
      setTimeout(confeti,900);
      hablar("Ganaste. Salio el diecinueve. Tu cadena a diecinueve francos en vez de treinta y nueve. Paga con PayPal y enviame el comprobante por WhatsApp. En treinta minutos puedes ganar otra vez.");
      actualizar();
    } else {
      sonidoPierde();
      if(intentos>=MAX_INTENTOS){
        bloqueoHasta=Date.now()+ESPERA;
        localStorage.setItem("raudy_bloqueo",bloqueoHasta);
        hablar("No salio el diecinueve. Pero solo por hoy tu cadena te queda a veintinueve francos. Pídela por WhatsApp.");
      } else {
        hablar("Casi. Salio "+nombres[indice]+".");
        document.getElementById("resultado").innerHTML="Salio "+nombres[indice]+". Casi.";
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
