from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return """
    <!DOCTYPE html>
    <html lang="es">
    <head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>BENJI SHOP - 316L Suiza</title>
    <style>
      *{margin:0;padding:0;box-sizing:border-box;font-family:Arial,sans-serif}
      body{background:#f5f5f5;padding-bottom:20px}
      .topbar{background:#000;color:#fff;text-align:center;padding:8px;font-size:13px}
      .topbar b{color:#ffde00}
      header{background:#ff3b30;color:#fff;padding:12px;display:flex;justify-content:space-between;align-items:center;position:sticky;top:0;z-index:99}
      header h1{font-size:20px}
      #cartBtn{background:#fff;color:#ff3b30;border:none;padding:8px 12px;border-radius:20px;font-weight:bold;cursor:pointer;font-size:15px}
      .search{background:#fff;border-radius:20px;padding:8px 15px;color:#999;font-size:13px;margin:10px}
      .banner{background:linear-gradient(90deg,#ff3b30,#ff6a00);color:#fff;padding:20px;text-align:center}
      .banner h2{font-size:24px}
      .banner p{margin:5px 0}
      .timer{background:#000;color:#ffde00;display:inline-block;padding:6px 12px;border-radius:20px;font-weight:bold;margin-top:10px}
      .grid{display:grid;grid-template-columns:1fr 1fr;gap:10px;padding:10px}
      .card{background:#fff;border-radius:12px;overflow:hidden;padding-bottom:10px}
      .card img{width:100%;height:150px;object-fit:cover;background:#eee}
      .card h3{font-size:14px;padding:8px 8px 0}
      .card p{font-size:11px;color:#888;padding:0 8px}
      .price{padding:5px 8px}
      .now{color:#ff3b30;font-size:18px;font-weight:bold}
      .old{color:#999;text-decoration:line-through;font-size:12px}
      .off{background:#ff3b30;color:#fff;font-size:11px;padding:2px 5px;border-radius:5px}
      .btn{display:block;background:#ff3b30;color:#fff;text-align:center;margin:8px;padding:10px;border-radius:20px;text-decoration:none;font-weight:bold;font-size:13px;border:none;cursor:pointer;width:calc(100% - 16px)}
      .btn-add{background:#ffde00;color:#000}
      .cart-box{position:fixed;bottom:0;left:0;right:0;background:#fff;border-top:3px solid #ff3b30;padding:12px;z-index:100;display:none;box-shadow:0 -5px 20px rgba(0,0,0,0.2)}
      .cart-box b{font-size:15px}
      footer{background:#fff;padding:20px;text-align:center;font-size:12px;color:#888}
    </style>
    </head>
    <body>
    <div class="topbar">🔥 <b>OFERTA FLASH</b> - Solo hoy - Envio GRATIS en toda Suiza 🇨🇭</div>
    <header><h1>BENJI SHOP 👑</h1><button id="cartBtn" onclick="verCarrito()">🛒 <span id="cartCount">0</span></button></header>
    <div class="search">🔍 Buscar: cadena 316L, brazalete, cruz...</div>
    <div class="banner"><h2>¡LIQUIDACIÓN 316L!</h2><p>Hasta -55% HOY | Acero Quirúrgico que NO se pone negro</p><div class="timer">⏰ TERMINA EN: 04 : 59 : 32</div></div>

    <div class="grid">

      <div class="card">
        <img src="https://via.placeholder.com/300x300/FFD700/000?text=CRUZ+DORADA+316L">
        <h3>Cruz Dorada 316L Acero - 50cm</h3>
        <p>⭐ 5.0 | +1,500 vendidos</p>
        <div class="price"><span class="now">24.90 CHF</span> <span class="old">49.90</span> <span class="off">-50%</span></div>
        <button class="btn btn-add" onclick="add('Cruz Dorada 316L Acero',24.90)">+ AÑADIR AL CARRITO</button>
        <button class="btn" onclick="comprarSolo('Cruz Dorada 316L Acero',24.90)">¡COMPRAR YA!</button>
      </div>

      <div class="card">
        <img src="https://via.placeholder.com/300x300/FFD700/000?text=CADENA+CUBANA">
        <h3>Cadena Cubana Dorada 316L 55cm</h3>
        <p>⭐ 4.9 | +2,300 vendidos</p>
        <div class="price"><span class="now">29.90 CHF</span> <span class="old">59.90</span> <span class="off">-50%</span></div>
        <button class="btn btn-add" onclick="add('Cadena Cubana Dorada',29.90)">+ AÑADIR AL CARRITO</button>
        <button class="btn" onclick="comprarSolo('Cadena Cubana Dorada',29.90)">¡COMPRAR YA!</button>
      </div>

      <div class="card">
        <img src="https://via.placeholder.com/300x300/C0C0C0/000?text=CRUZ+CRISTAL">
        <h3>Cruz Cristal 316L Plateada</h3>
        <p>⭐ 5.0 | +1,800 vendidos</p>
        <div class="price"><span class="now">24.90 CHF</span> <span class="old">49.90</span> <span class="off">-50%</span></div>
        <button class="btn btn-add" onclick="add('Cruz Cristal 316L',24.90)">+ AÑADIR AL CARRITO</button>
        <button class="btn" onclick="comprarSolo('Cruz Cristal 316L',24.90)">¡COMPRAR YA!</button>
      </div>

      <div class="card">
        <img src="https://via.placeholder.com/300x300/FFD700/000?text=BRAZALETE">
        <h3>Brazalete Cubano 316L</h3>
        <p>⭐ 4.8 | +1,200 vendidos</p>
        <div class="price"><span class="now">22.90 CHF</span> <span class="old">44.90</span> <span class="off">-49%</span></div>
        <button class="btn btn-add" onclick="add('Brazalete Cubano 316L',22.90)">+ AÑADIR AL CARRITO</button>
        <button class="btn" onclick="comprarSolo('Brazalete Cubano 316L',22.90)">¡COMPRAR YA!</button>
      </div>

      <div class="card">
        <img src="https://via.placeholder.com/300x300/000/FFD700?text=PACK+X3">
        <h3>PACK X3: Cadena + Brazalete + Cruz</h3>
        <p>⭐ 5.0 | +900 vendidos</p>
        <div class="price"><span class="now">59.90 CHF</span> <span class="old">129</span> <span class="off">-54%</span></div>
        <button class="btn btn-add" onclick="add('PACK X3 Completo',59.90)">+ AÑADIR AL CARRITO</button>
        <button class="btn" onclick="comprarSolo('PACK X3 Completo',59.90)">¡COMPRAR YA!</button>
      </div>

    </div>

    <div class="cart-box" id="cartBox">
      <b>🛒 Tu Carrito:</b>
      <div id="cartItems" style="font-size:13px;margin:6px 0"></div>
      <b>Total: <span id="cartTotal">0.00</span> CHF - Envío GRATIS</b><br>
      <button class="btn" style="background:#25D366" onclick="pedirWhatsApp()">📲 PEDIR POR WHATSAPP - 076 757 40 50</button>
      <button class="btn" style="background:#888" onclick="vaciar()">Vaciar carrito</button>
    </div>

    <footer>
      <p>BENJI SHOP - Ginebra, Suiza 🇨🇭<br>WhatsApp: 076 757 40 50<br>Pago: Twint / Efectivo / Transferencia<br>Devolución en 7 días si no te gusta</p>
    </footer>

    <script>
      let cart = [];
      function add(nombre, precio){
        cart.push({nombre: nombre, precio: precio});
        actualizar();
        alert(nombre + ' añadido ✅');
      }
      function actualizar(){
        document.getElementById('cartCount').innerText = cart.length;
        let total = 0;
        let html = '';
        cart.forEach(function(item, i){
          total += item.precio;
          html += (i+1) + '. ' + item.nombre + ' - ' + item.precio.toFixed(2) + ' CHF<br>';
        });
        document.getElementById('cartItems').innerHTML = html || 'Carrito vacío';
        document.getElementById('cartTotal').innerText = total.toFixed(2);
        if(cart.length > 0){
          document.getElementById('cartBox').style.display = 'block';
        } else {
          document.getElementById('cartBox').style.display = 'none';
        }
      }
      function verCarrito(){
        if(cart.length == 0){ alert('Carrito vacío, jefe! Añade algo primero'); return; }
        document.getElementById('cartBox').style.display = 'block';
        window.scrollTo(0, document.body.scrollHeight);
      }
      function vaciar(){
        cart = [];
        actualizar();
        document.getElementById('cartBox').style.display = 'none';
      }
      function comprarSolo(nombre, precio){
        let msg = 'Hola Benji! Quiero comprar: ' + nombre + ' - ' + precio + ' CHF';
        window.open('https://wa.me/41767574050?text=' + encodeURIComponent(msg), '_blank');
      }
      function pedirWhatsApp(){
        if(cart.length == 0){ alert('Carrito vacío, jefe!'); return; }
        let total = 0;
        let texto = 'Hola Benji! Quiero pedir:%0A';
        cart.forEach(function(item, i){
          total += item.precio;
          texto += (i+1) + '. ' + item.nombre + ' - ' + item.precio.toFixed(2) + ' CHF%0A';
        });
        texto += 'Total: ' + total.toFixed(2) + ' CHF - Envio GRATIS';
        window.open('https://wa.me/41767574050?text=' + encodeURIComponent(texto), '_blank');
      }
    </script>
    </body>
    </html>
    """

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
