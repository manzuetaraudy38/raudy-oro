<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Juego del Jefe</title>
<style>
body{background:#111;color:#fff;text-align:center;font-family:Arial;padding:20px}
h1{color:gold}
#ruleta{width:300px;height:300px;border-radius:50%;margin:20px auto;border:8px solid gold;position:relative;transition:transform 4s cubic-bezier(.1,.8,.1,1);background:conic-gradient(#e74c3c 0 45deg,#222 45deg 90deg,#f1c40f 90deg 135deg,#222 135deg 180deg,#e74c3c 180deg 225deg,#222 225deg 270deg,#2ecc71 270deg 315deg,#222 315deg 360deg)}
#flecha{font-size:40px}
button{background:gold;border:0;padding:15px 40px;font-size:22px;font-weight:bold;border-radius:30px}
#resultado{font-size:24px;margin:20px;min-height:60px}
a{color:#2ecc71;font-size:20px;font-weight:bold}
</style>
</head>
<body>
<h1>🎡 JUEGO DEL JEFE 👑</h1>
<p>Gira la ruleta, jefe. Si cae en el <b>19</b>, ganas la cadena a <b>19 CHF</b> 🔥</p>
<div id="flecha">▼</div>
<div id="ruleta"></div>
<button onclick="girar()">¡GIRAR, JEFE!</button>
<div id="resultado"></div>

<script>
let girando=false, vueltas=0;
const premios=["5","10","CASI","50","10","CASI","19 GANA 🏆","5"];
function girar(){
  if(girando) return;
  girando=true;
  document.getElementById("resultado").innerHTML="Girando, jefe... 🎡";
  let suerte=Math.random();
  let indice = suerte<0.15 ? 6 : [0,1,2,3,4,5,7][Math.floor(Math.random()*7)];
  vueltas += 5;
  let grados = vueltas*360 + (360 - indice*45 - 22);
  document.getElementById("ruleta").style.transform="rotate("+grados+"deg)";
  setTimeout(()=>{
    girando=false;
    if(indice===6){
      document.getElementById("resultado").innerHTML="🏆 ¡GANASTE, JEFE! ¡Salió el 19!<br><a href='https://wa.me/41XXXXXXXXX?text=Jefe, gané la ruleta, quiero mi cadena a 19 CHF'>👉 Escríbeme por WhatsApp, jefe</a>";
    } else {
      document.getElementById("resultado").innerHTML="😅 Salió el "+premios[indice]+", jefe. ¡Casi, jefe! Gira otra vez, jefe.";
    }
  },4200);
}
</script>
</body>
</html>
