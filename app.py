<!DOCTYPE html><html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Calculadora Oro</title>
<style>body{font-family:Arial;background:#111;color:#fff;padding:16px;text-align:center}
input,select{width:90%;padding:14px;font-size:20px;margin:8px;border-radius:10px}
button{width:95%;padding:16px;font-size:22px;background:gold;border:0;border-radius:12px;font-weight:bold;margin:6px}
#r{font-size:24px;color:#0f8;margin:16px;line-height:1.6}
#recibo{background:#fff;color:#000;padding:16px;border-radius:12px;display:none;text-align:left}</style></head>
<body><h1>👑 CALCULADORA DE ORO</h1>
<input id="nombre" placeholder="Nombre del cliente">
<input id="g" type="number" value="10" placeholder="Gramos">
<select id="k"><option value="55">14K - 55 CHF/g</option>
<option value="60" selected>18K - 60 CHF/g</option>
<option value="80">24K - 80 CHF/g</option></select>
<input id="v" type="number" value="70" placeholder="Venta por gramo">
<button onclick="calc()">CALCULAR</button>
<button onclick="recibo()">🧾 HACER RECIBO</button>
<div id="r"></div><div id="recibo"></div>
<script>
function datos(){let g=+gEl.value,c=+kEl.value,v=+vEl.value;
return{g,c,v,pago:g*c,ganancia:g*(v-c)}}
const gEl=document.getElementById('g'),kEl=document.getElementById('k'),vEl=document.getElementById('v');
function calc(){let d=datos();
document.getElementById('r').innerHTML='Pagas: '+d.pago+' CHF<br>Tu ganancia: '+d.ganancia+' CHF';}
function recibo(){let d=datos(),n=document.getElementById('nombre').value||'Cliente';
let el=document.getElementById('recibo');el.style.display='block';
el.innerHTML='<h2>RECIBO DE COMPRA</h2>Fecha: '+new Date().toLocaleString()+
'<br>Cliente: '+n+'<br>Peso: '+d.g+' gramos<br>Precio: '+d.c+' CHF/g'+
'<br><b>Total pagado: '+d.pago+' CHF</b><br><br>Firma cliente: __________'+
'<br><br><button onclick="window.print()">IMPRIMIR</button>';}
calc();</script></body></html>
