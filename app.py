from flask import Flask
app = Flask(__name__)

HTML = '''
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Raudy Oro - Ruleta</title>
<style>
body{background:#0d0d0d;color:#fff;text-align:center;font-family:Arial;padding:20px;margin:0}
h1{color:gold;font-size:32px;margin:0}
.sub{color:#ccc;font-size:15px;margin:8px 0}
.precios{background:#1a1a1a;border:1px solid gold;border-radius:15px;padding:10px;max-width:340px;margin:10px auto;text-align:left;font-size:14px;line-height:1.8}
.precios b{color:gold}
#flecha{font-size:45px;color:gold}
#contenedor{position:relative;width:320px;height:320px;margin:10px auto}
#ruleta{width:320px;height:320px;border-radius:50%;border:10px solid gold;transition:transform 4.5s cubic-bezier(.12,.8,.08,1);background:conic-gradient(#c0392b 0deg 45deg,#222 45deg 90deg,#f39c12 90deg 135deg,#222 135deg 180deg,#27ae60 180deg 225deg,#222 225deg 270deg,#2980b9 270deg 315deg,#222 315deg 360deg);position:relative}
.numero{position:absolute;left:50%;top:50%;font-weight:bold;font-size:15px;transform-origin:0 0;text-align:center;width:90px}
#centro{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);background:gold;color:#000;width:80px;height:80px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-weight:bold;font-size:16px;border:4px solid #fff;z-index:2;text-align:center;line-height:1.1}
button{background:gold;color:#000;border:0;padding:18px 45px;font-size:24px;font-weight:bold;border-radius:40px;cursor:pointer}
button:disabled{background:#555;color:#aaa}
#resultado{font-size:20px;margin:20px 10px;min-height:90px;font-weight:bold;line-height:1.4}
#intentos{font-size:18px;color:gold;font-weight:bold}
.whatsapp{display:block;background:#25D366;color:#fff;text-decoration:none;padding:16px 20px;border-radius:35px;font-size:18px;margin:10px auto;max-width:320px;font-weight:bold}
.paypal{display:block;background:#0070BA;color:#fff;text-decoration:none;padding:16px 20px;border-radius:35px;font-size:18px;margin:10px auto;max-width:320px;font-weight:bold}
</style>
</head>
<body>
<h1>RAUDY ORO</h1>
<p class="sub">Gira y llevate tu joya a precio ruleta</p>
<div class="precios">
Cadena Cubana: <s>39 CHF</s> -> <b>30 CHF</b><br>
Guillo Cubano: <s>30 CHF</s> -> <b>25 CHF</b><br>
Anillo: <s>30 CHF</s> -> <b>20 CHF</b><br>
Reloj: <s>39 CHF</s> -> <b>28 CHF</b>
</div>
<div id="intentos">Te quedan 5 oportunidades</div>
<div id="flecha">▼</div>
<div id="contenedor"><div id="ruleta"></div><div id="centro">GIRA<br>Y GANA</div></div>
<button id="boton" onclick="girar()">GIRAR</button>
<div id="resultado">Toca GIRAR</div>
<p style="font-size:14px;color:#888">Jugar es gratis. 5 oportunidades.<br>Envios a toda Suiza</p>
<script>
const MI_WHATSAPP = "41767574050";
const MAX_INTENTOS = 5;
const ESPERA = 5 * 60 * 1000;
const ESPERA_GANADOR = 30 * 60 * 1000;
const premios = [
  {label:"CADENA<br>30 CHF", nombre:"Cadena Cubana", precio:30, normal:39},
  {label:"CASI", nombre:"CASI", precio:0},
  {label:"ANILLO<br>20 CHF", nombre:"Anillo", precio:20, normal:30},
  {label:"CASI", nombre:"CASI", precio:0},
  {label:"GUILLO<br>25 CHF", nombre:"Guillo Cubano", precio:25, normal:30},
  {label:"CASI", nombre:"CASI", precio:0},
  {label:"RELOJ<br>28 CHF", nombre:"Reloj", precio:28, normal:39},
  {label:"ELIGE<br>1 PREMIO", nombre:"ELIGE", precio:0}
];
const ruleta = document.getElementById("ruleta");
const boton = document.getElementById("boton");
premios.forEach((p,i)=>{
  const div=document.createElement("div");
  div.className="numero"; div.innerHTML=p.label;
  const angulo=i*45+22.5;
  div.style.transform="rotate("+angulo+"deg) translate(110px,-50%) rotate(90deg) translateX(-45px)";
  ruleta.appendChild(div);
});
if(window.location.search.includes("reset=jefe")){
  localStorage.removeItem("raudy_intentos");
  localStorage.removeItem("raudy_bloqueo");
  localStorage.removeItem("raudy_ganado");
  localStorage.removeItem("raudy_premio");
}
let intentos = parseInt(localStorage.getItem("raudy_intentos") || "0");
let bloqueoHasta = parseInt(localStorage.getItem("raudy_bloqueo") || "0");
let ganoHasta = parseInt(localStorage.getItem("raudy_ganado") || "0");
let premioGanado = localStorage.getItem("raudy_premio") || "";
let reloj = null;
function botonesGanador(p){
  if(p.nombre==="ELIGE"){
    let html = "<br>GANASTE! Elige 1 premio a precio ruleta<br>";
    ["Cadena Cubana|30","Guillo Cubano|25","Anillo|20","Reloj|28"].forEach(item=>{
      let parts=item.split("|");
      let msg=encodeURIComponent("Hola Raudy, gane ELIGE en la ruleta y quiero el "+parts[0]+" a "+parts[1]+" CHF");
      html += "<a class='whatsapp' href='https://wa.me/"+MI_WHATSAPP+"?text="+msg+"'>Quiero "+parts[0]+" a "+parts[1]+" CHF</a>";
    });
    return html;
  }
  let msg=encodeURIComponent("Hola Raudy, gane en la ruleta el "+p.nombre+" a "+p.precio+" CHF en vez de "+p.normal+" CHF. Lo quiero");
  return "<br>GANASTE!<br>"+p.nombre+" a <span style='color:gold;font-size:32px'>"+p.precio+" CHF</span> <s>"+p.normal+" CHF</s><br>"+
  "<a class='paypal' href='https://www.paypal.me/RaudyManzueta/"+p.precio+"CHF' target='_blank'>Pagar "+p.precio+" CHF con PayPal</a>"+
  "<a class='whatsapp' href='https://wa.me/"+MI_WHATSAPP+"?text="+msg+"'>Pedir por WhatsApp</a>";
}
function botonConsolacion(){
  let msg=encodeURIComponent("Hola Raudy, no gane en la ruleta. Quiero la oferta de 5 CHF menos");
  return "<br><span style='color:gold'>No ganaste, pero...</span><br>Solo por hoy, cualquier articulo a <b>5 CHF menos</b><br>Cadena 34 | Guillo 25 | Anillo 25 | Reloj 34<br><a class='whatsapp' href='https://wa.me/"+MI_WHATSAPP+"?text="+msg+"'>Pedir oferta por WhatsApp</a>";
}
function actualizar(){
  const ahora=Date.now();
  if(ganoHasta>ahora){
    boton.disabled=true; boton.textContent="YA GANASTE";
    const falta=Math.ceil((ganoHasta-ahora)/1000);
    const min=Math.floor(falta/60), seg=falta%60;
    document.getElementById("intentos").innerHTML="Ya ganaste tu premio";
    let p = premios.find(x=>x.nombre===premioGanado) || premios[7];
    document.getElementById("resultado").innerHTML="GANASTE. Salio "+p.nombre+"<br>"+botonesGanador(p)+"<br>Podras jugar otra vez en "+min+":"+(seg<10?"0":"")+seg;
    if(!reloj) reloj=setInterval(actualizar,1000);
    return;
  }
  if(ganoHasta!==0){
    ganoHasta=0; intentos=0; bloqueoHasta=0; premioGanado="";
    localStorage.removeItem("raudy_ganado"); localStorage.removeItem("raudy_premio");
    localStorage.setItem("raudy_intentos","0"); localStorage.setItem("raudy_bloqueo","0");
    document.getElementById("resultado").innerHTML="Ya pasaron 30 minutos. Tienes 5 oportunidades nuevas";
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
      localStorage.setItem("raudy_intentos","0"); localStorage.setItem("raudy_bloqueo","0");
      document.getElementById("resultado").innerHTML="Ya tienes 5 oportunidades nuevas. Gira";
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
function hablar(texto){
  try{
    window.speechSynthesis.cancel();
    const voz=new SpeechSynthesisUtterance(texto);
    voz.lang="es-ES";voz.rate=1.0;voz.pitch=1.1;
    window.speechSynthesis.speak(voz);
  }catch(e){}
}
function sonidoGana(){[523,659,784,1047,784,1047].forEach((f,i)=>sonido(f,0.4,"triangle",0.25,i*0.18));}
function sonidoPierde(){[392,330,262].forEach((f,i)=>sonido(f,0.35,"triangle",0.2,i*0.25));}
let girando=false,rotacion=0,primeraVez=true;
function girar(){
  if(girando||boton.disabled||ganoHasta>Date.now()) return;
  girando=true;boton.disabled=true;
  intentos++;localStorage.setItem("raudy_intentos",intentos);
  document.getElementById("intentos").innerHTML="Te quedan "+(MAX_INTENTOS-intentos)+" oportunidades";
  if(primeraVez){hablar("Bienvenido a Raudy Oro. Tienes cinco oportunidades. Puedes ganar cadena, guillo, anillo o reloj a precio ruleta.");primeraVez=false;}
  else hablar("Girando. Suerte.");
  document.getElementById("resultado").innerHTML="Girando...";
  let ganadores=[0,2,4,6,7];
  let perdedores=[1,3,5];
  let indice;
  if(Math.random()<0.5){ indice=ganadores[Math.floor(Math.random()*ganadores.length)]; }
  else { indice=perdedores[Math.floor(Math.random()*perdedores.length)]; }
  rotacion+=360*6+(360-(indice*45+22.5))-(rotacion%360);
  ruleta.style.transform="rotate("+rotacion+"deg)";
  setTimeout(()=>{
    girando=false;
    let p=premios[indice];
    if(p.nombre!=="CASI"){
      ganoHasta=Date.now()+ESPERA_GANADOR;
      premioGanado=p.nombre;
      localStorage.setItem("raudy_ganado",ganoHasta);
      localStorage.setItem("raudy_premio",premioGanado);
      sonidoGana();
      hablar("Ganaste. Te llevas "+p.nombre+" a precio ruleta. Paga con PayPal o pidelo por WhatsApp.");
      actualizar();
    } else {
      sonidoPierde();
      if(intentos>=MAX_INTENTOS){
        bloqueoHasta=Date.now()+ESPERA;
        localStorage.setItem("raudy_bloqueo",bloqueoHasta);
        hablar("No ganaste. Pero solo por hoy tienes 5 francos menos en cualquier articulo.");
      } else {
        hablar("Casi. Salio casi. Gira otra vez.");
        document.getElementById("resultado").innerHTML="Salio CASI. Casi lo logras! Gira otra vez";
      }
      actualizar();
    }
  },4600);
}
actualizar();
</script>
</body>
</html>
'''

@app.route("/")
def inicio():
    return HTML

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
