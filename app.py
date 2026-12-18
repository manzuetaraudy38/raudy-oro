<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>🎡 Juego del Jefe - Gana tu cadena a 19 CHF</title>
<style>
*{box-sizing:border-box}
body{background:#0d0d0d;color:#fff;text-align:center;font-family:Arial,sans-serif;padding:20px;margin:0}
h1{color:gold;font-size:32px;margin:10px 0}
p{font-size:18px}
#flecha{font-size:45px;color:gold;line-height:1}
#contenedor{position:relative;width:320px;height:320px;margin:10px auto}
#ruleta{width:320px;height:320px;border-radius:50%;border:10px solid gold;transition:transform 4.5s cubic-bezier(.12,.8,.08,1);background:conic-gradient(#c0392b 0deg 45deg,#222 45deg 90deg,#f39c12 90deg 135deg,#222 135deg 180deg,#c0392b 180deg 225deg,#222 225deg 270deg,#27ae60 270deg 315deg,#222 315deg 360deg);position:relative}
.numero{position:absolute;left:50%;top:50%;font-weight:bold;font-size:20px;transform-origin:0 0}
#centro{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);background:gold;color:#000;width:80px;height:80px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-weight:bold;font-size:28px;border:4px solid #fff;z-index:2}
button{background:gold;color:#000;border:0;padding:18px 45px;font-size:24px;font-weight:bold;border-radius:40px;cursor:pointer;margin-top:15px}
button:active{transform:scale(.97)}
#resultado{font-size:24px;margin:25px 10px;min-height:80px;font-weight:bold}
.whatsapp{display:inline-block;background:#25D366;color:#fff;text-decoration:none;padding:16px 28px;border-radius:35px;font-size:20px;margin-top:12px}
.precio{color:#aaa;text-decoration:line-through}
.gana{color:#2ecc71}
</style>
</head>
<body>

<h1>🎡 JUEGO DEL JEFE 👑</h1>
<p>Gira la ruleta, jefe 🔥<br>
Si sale el <b class="gana">19</b>, ganas la cadena<br>
<span class="precio">39,90 CHF</span> → <b class="gana">19 CHF</b></p>

<div id="flecha">▼</div>
<div id="contenedor">
  <div id="ruleta"></div>
  <div id="centro">19</div>
</div>

<button onclick="girar()">¡GIRAR, JEFE!</button>
<div id="resultado">Toca GIRAR, jefe 👆</div>
<p style="font-size:14px;color:#888">Jugar es gratis, jefe. Envíos a toda Suiza 🇨🇭</p>

<script>
// ===== JEFE, CAMBIA SOLO ESTO =====
const MI_WHATSAPP = "41XXXXXXXXX"; // <-- Pon tu número aquí, jefe. Ejemplo: 41791234567
const MI_NOMBRE = "JEFE"; // <-- Pon tu nombre aquí, jefe
// =================================

const premios = ["5","10","CASI 😅","50","10","CASI 😅","19 🏆","5"];
const ruleta = document.getElementById("ruleta");

// Poner los números en la ruleta
premios.forEach((texto,i)=>{
  const div=document.createElement("div");
  div.className="numero";
  div.textContent=texto;
  const angulo=i*45+22.5;
  div.style.transform=`rotate(${angulo}deg) translate(105px,-50%) rotate(90deg)`;
  ruleta.appendChild(div);
});

let girando=false;
let rotacion=0;

function girar(){
  if(girando) return;
  girando=true;
  document.getElementById("resultado").innerHTML="Girando, jefe... 🎡🔥";

  // 15 de cada 100 veces sale el 19, jefe. Así no pierdes, jefe.
  let indice;
  if(Math.random() < 0.15){
    indice = 6; // el 19 GANA
  } else {
    const perdedores=[0,1,2,3,4,5,7];
    indice = perdedores[Math.floor(Math.random()*perdedores.length)];
  }

  rotacion += 360*6 + (360 - (indice*45+22.5)) - (rotacion % 360);
  ruleta.style.transform = "rotate(" + rotacion + "deg)";

  setTimeout(()=>{
    girando=false;
    if(indice===6){
      const mensaje = encodeURIComponent("Jefe, ¡gané la ruleta! Salió el 19 🏆 Quiero mi cadena a 19 CHF");
      document.getElementById("resultado").innerHTML =
        "🏆🔥 ¡GANASTE, JEFE! ¡Salió el 19! 🔥🏆<br>" +
        "Tu cadena a solo 19 CHF, jefe<br>" +
        "<a class='whatsapp' href='https://wa.me/"+MI_WHATSAPP+"?text="+mensaje+"'>💬 Reclamar por WhatsApp, jefe
