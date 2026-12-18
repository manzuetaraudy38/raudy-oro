from flask import Flask

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Juego del Jefe - Gana tu cadena a 19 CHF</title>
<style>
body{background:#0d0d0d;color:#fff;text-align:center;font-family:Arial;padding:20px;margin:0}
h1{color:gold;font-size:32px}
#flecha{font-size:45px;color:gold}
#contenedor{position:relative;width:320px;height:320px;margin:10px auto}
#ruleta{width:320px;height:320px;border-radius:50%;border:10px solid gold;transition:transform 4.5s cubic-bezier(.12,.8,.08,1);background:conic-gradient(#c0392b 0deg 45deg,#222 45deg 90deg,#f39c12 90deg 135deg,#222 135deg 180deg,#c0392b 180deg 225deg,#222 225deg 270deg,#27ae60 270deg 315deg,#222 315deg 360deg);position:relative}
.numero{position:absolute;left:50%;top:50%;font-weight:bold;font-size:20px;transform-origin:0 0}
#centro{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);background:gold;color:#000;width:80px;height:80px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-weight:bold;font-size:28px;border:4px solid #fff;z-index:2}
button{background:gold;color:#000;border:0;padding:18px 45px;font-size:24px;font-weight:bold;border-radius:40px}
#resultado{font-size:24px;margin:25px 10px;min-height:80px;font-weight:bold}
.whatsapp{display:inline-block;background:#25D366;color:#fff;text-decoration:none;padding:16px 28px;border-radius:35px;font-size:20px;margin-top:12px}
</style>
</head>
<body>
<h1>JUEGO DEL JEFE</h1>
<p>Gira la ruleta, jefe<br>Si sale el <b style="color:#2ecc71">19</b>, ganas la cadena a <b style="color:#2ecc71">19 CHF</b></p>
<div id="flecha">&#9660;</div>
<div id="contenedor"><div id="ruleta"></div><div id="centro">19</div></div>
<button onclick="girar()">GIRAR, JEFE</button>
<div id="resultado">Toca GIRAR, jefe</div>
<p style="font-size:14px;color:#888">Jugar es gratis, jefe. Envios a toda Suiza</p>
<script>
const MI_WHATSAPP = "41XXXXXXXXX";
const premios = ["5","10","CASI","50","10","CASI","19 GANA","5"];
const ruleta = document.getElementById("ruleta");
premios.forEach((texto,i)=>{
  const div=document.createElement("div");
  div.className="numero";
  div.textContent=texto;
  const angulo=i*45+22.5;
  div.style.transform="rotate("+angulo+"deg) translate(105px,-50%) rotate(90deg)";
  ruleta.appendChild(div);
});
let girando=false, rotacion=0;
function girar(){
  if(girando) return;
  girando=true;
  document.getElementById("resultado").innerHTML="Girando, jefe...";
  let indice = Math.random() < 0.15 ? 6 : [0,1,2,3,4,5,7][Math.floor(Math.random()*7)];
  rotacion += 360*6 + (360 - (indice*45+22.5)) - (rotacion % 360);
  ruleta.style.transform="rotate("+rotacion+"deg)";
  setTimeout(()=>{
    girando=false;
    if(indice===6){
      const mensaje=encodeURIComponent("Jefe, gane la ruleta, salio el 19. Quiero mi cadena a 19 CHF");
      document.getElementById("resultado").innerHTML="GANASTE, JEFE. Salio el 19<br><a class='whatsapp' href='https://wa.me/"+MI_WHATSAPP+"?text="+mensaje+"'>Reclamar por WhatsApp, jefe</a>";
    } else {
      document.getElementById("resultado").innerHTML="Salio el "+premios[indice]+", jefe. Casi, jefe. Gira otra vez, jefe";
    }
  },4600);
}
</script>
</body>
</html>
"""

@app.route("/")
def inicio():
    return HTML

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
