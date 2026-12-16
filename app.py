<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>ROBOT RAUDY - Anuncios</title>
<style>
body{font-family:Arial;background:#111;color:#fff;text-align:center;padding:20px}
h1{color:gold}
button{background:gold;color:#000;border:none;padding:15px 25px;font-size:18px;border-radius:10px;font-weight:bold;margin:10px}
#anuncio{background:#222;padding:20px;border-radius:15px;margin-top:20px;font-size:18px;min-height:100px;border:2px solid gold}
input{padding:10px;font-size:16px;width:80%;margin:5px;border-radius:8px;border:none}
.caja{background:#222;padding:15px;border-radius:15px;margin-top:20px}
</style>
</head>
<body>

<h1>👑 ROBOT RAUDY 👑</h1>
<p>Tu robot para generar anuncios, jefe</p>

<button onclick="generar()">🤖 GENERAR ANUNCIO</button>
<button onclick="copiar()">📋 COPIAR</button>

<div id="anuncio">Pulsa GENERAR, jefe...</div>

<div class="caja">
<h3>💰 CALCULADORA DE GANANCIA, JEFE</h3>
<p>¿A cuánto vendes, jefe?</p>
<input id="venta" type="number" value="39.90">
<p>¿Cuántas vendiste, jefe?</p>
<input id="cant" type="number" value="1">
<button onclick="calcular()">CALCULAR GANANCIA</button>
<p id="resultado"></p>
</div>

<script>
const anuncios = [
"¿Viste la cadena que usan los artistas, jefe? Yo la tengo en 39,90 CHF, jefe. Bañada en oro 18K, jefe. No se pone negra, jefe. Pide por WhatsApp, jefe.",
"Jefe, solo me quedan 6, jefe. Cadena cubana 20 pulgadas, jefe. 39,90 CHF, jefe. Entrega en Suiza, jefe. Escríbeme YA, jefe.",
"Mira cómo brilla, jefe. Acero inoxidable, jefe. Bañada en oro, jefe. No es de plástico, jefe. 39,90 CHF, jefe.",
"👑 CADENA CUBANA ORO 18K 👑 20 pulgadas - La que usan los artistas. 39,90 CHF - Envío en toda Suiza. 📲 Pide por WhatsApp",
"¿Quieres verte duro, jefe? ⛓️ Cadena bañada en oro 18K. No se pela. No se pone negra. 39,90 CHF. ¡Quedan pocas!",
"Jefe, llegó la cadena 👑 39,90 CHF. ¿La quieres? Escríbeme.",
"6 cadenas nada más, jefe. 39,90 CHF. ¿Te aparto una?",
"Sí, jefe. 39,90 CHF, jefe. Es bañada en oro 18K, jefe. No es de las baratas que se ponen negras, jefe. ¿Te la aparto?",
"Jefe, tengo la de 20 pulgadas, jefe. La que se ve dura, jefe. 39,90 CHF, jefe. Si me pagas hoy por TWINT, jefe, te la aparto YA, jefe.",
"🔥 OFERTA DE HOY, JEFE 🔥 Cadena cubana 18K - 39,90 CHF. Solo hoy, jefe. Mañana sube, jefe. Escríbeme."
];

function generar(){
  let i = Math.floor(Math.random()*anuncios.length);
  document.getElementById('anuncio').innerText = anuncios[i];
}
function copiar(){
  let texto = document.getElementById('anuncio').innerText;
  navigator.clipboard.writeText(texto);
  alert('¡Copiado, jefe! Pégalo en TikTok, jefe.');
}
function calcular(){
  let venta = parseFloat(document.getElementById('venta').value);
  let cant = parseFloat(document.getElementById('cant').value);
  let costo = 11.09; // lo que te cuesta cada cadena con envío, jefe
  let ingreso = venta * cant;
  let gasto = costo * cant;
  let ganancia = ingreso - gasto;
  let ahorro = ganancia * 0.10;
  document.getElementById('resultado').innerHTML = 
  "Vendiste: " + ingreso.toFixed(2) + " CHF<br>" +
  "Te costó: " + gasto.toFixed(2) + " CHF<br>" +
  "👑 GANASTE: " + ganancia.toFixed(2) + " CHF, jefe<br>" +
  "💰 Guarda para tu futuro: " + ahorro.toFixed(2) + " CHF, jefe";
}
generar();
</script>

</body>
</html>
