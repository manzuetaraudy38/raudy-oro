from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return """
    <!DOCTYPE html>
    <html lang="es">
    <head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>BENJI SHOP - Como Temu - 316L Suiza</title>
    <style>
      *{margin:0;padding:0;box-sizing:border-box;font-family:Arial,sans-serif}
      body{background:#f5f5f5}
      .topbar{background:#000;color:#fff;text-align:center;padding:8px;font-size:13px}
      .topbar b{color:#ffde00}
      header{background:#ff3b30;color:#fff;padding:12px;display:flex;justify-content:space-between;align-items:center}
      header h1{font-size:22px}
      .search{background:#fff;border-radius:20px;padding:8px 15px;color:#999;font-size:13px;margin:10px}
      .banner{background:linear-gradient(90deg,#ff3b30,#ff6a00);color:#fff;padding:20px;text-align:center}
      .banner h2{font-size:26px}
      .banner p{margin:5px 0}
      .timer{background:#000;color:#ffde00;display:inline-block;padding:6px 12px;border-radius:20px;font-weight:bold;margin-top:10px}
      .grid{display:grid;grid-template-columns:1fr 1fr;gap:10px;padding:10px}
      .card{background:#fff;border-radius:12px;overflow:hidden;padding-bottom:10px}
      .card img{width:100%;height:150px;object-fit:cover;background:#eee}
      .card h3{font-size:14px;padding:8px 8px 0;text-align:left}
      .card p{font-size:11px;color:#888;padding:0 8px;text-align:left}
      .price{padding:5px 8px;text-align:left}
      .now{color:#ff3b30;font-size:19px;font-weight:bold}
      .old{color:#999;text-decoration:line-through;font-size:12px}
      .off{background:#ff3b30;color:#fff;font-size:11px;padding:2px 5px;border-radius:5px;margin-left:5px}
      .sold{font-size:11px;color:#ff6a00;padding:0 8px;text-align:left}
      .btn{display:block;background:#ff3b30;color:#fff;text-align:center;margin:8px;padding:10px;border-radius:20px;text-decoration:none;font-weight:bold;font-size:14px}
      .free{font-size:11px;color:green;text-align:center}
      footer{background:#fff;padding:20px;text-align:center;font-size:12px;color:#888}
    </style></head>
    <body>
    <div class="topbar">🔥 <b>OFERTA FLASH</b> - Solo hoy - Envio GRATIS en toda Suiza 🇨🇭</div>
    <header><h1>BENJI SHOP 👑</h1><span>🛒 0</span></header>
    <div class="search">🔍 Buscar: cadena 316L, brazalete, cruz...</div>
    <div class="banner"><h2>¡LIQUIDACIÓN 316L!</h2><p>Hasta -55% HOY | Acero Quirúrgico que NO se pone negro</p><div class="timer">⏰ TERMINA EN: 04 : 59 : 32</div></div>

    <div class="grid">
      <div class="card">
        <img src="https://via.placeholder.com/300x300/FFD700/000?text=CADENA+CUBANA">
        <h3>Cadena Cubana Dorada 316L 55cm</h3>
        <p>⭐ 4.9 | +2,300 vendidos</p>
        <div class="price"><span class="now">29.90 CHF</span> <span class="old">59.90 CHF</span> <span class="off">-50%</span></div>
        <div class="sold">🔥 Casi agotado - quedan 7</div>
        <a class="btn" href="https://wa.me/41780000000?text=Quiero%20Cadena%20Cubana%2029.90">¡COMPRAR YA!</a>
        <div class="free">✅ Envío GRATIS</div>
      </div>

      <div class="card">
        <img src="https://via.placeholder.com/300x300/C0C0C0/000?text=CRUZ+CRISTAL">
        <h3>Cruz Cristal 316L Plateada</h3>
        <p>⭐ 5.0 | +1,800 vendidos</p>
        <div class="price"><span class="now">24.90 CHF</span> <span class="old">49.90 CHF</span> <span class="off">-50%</span></div>
        <div class="sold">🔥 Casi agotado - quedan 5</div>
        <a class="btn" href="https://wa.me/41780000000?text=Quiero%20Cruz%20Cristal%2024.90">¡COMPRAR YA!</a>
        <div class="free">✅ Envío GRATIS</div>
      </div>

      <div class="card">
        <img src="https://via.placeholder.com/300x300/FFD700/000?text=BRAZALETE">
        <h3>Brazalete Cubano 316L</h3>
        <p>⭐ 4.8 | +1,200 vendidos</p>
        <div class="price"><span class="now">22.90 CHF</span> <span class="old">44.90 CHF</span> <span class="off">-49%</span></div>
        <div class="sold">🔥 Casi agotado - quedan 9</div>
        <a class="btn" href="https://wa.me/41780000000?text=Quiero%20Brazalete%2022.90">¡COMPRAR YA!</a>
        <div class="free">✅ Envío GRATIS</div>
      </div>

      <div class="card">
        <img src="https://via.placeholder.com/300x300/000/FFD700?text=PACK+X3">
        <h3>PACK X3: Cadena + Brazalete + Cruz</h3>
        <p>⭐ 5.0 | +900 vendidos</p>
        <div class="price"><span class="now">59.90 CHF</span> <span class="old">129 CHF</span> <span class="off">-54%</span></div>
        <div class="sold">⭐ EL MÁS VENDIDO</div>
        <a class="btn" href="https://wa.me/41780000000?text=Quiero%20PACK%20X3%2059.90">¡COMPRAR YA!</a>
        <div class="free">✅ Envío GRATIS + REGALO</div>
      </div>
    </div>

    <footer><p>BENJI SHOP - Ginebra, Suiza 🇨🇭<br>Pago: Twint / Efectivo / Transferencia<br>Devolución en 7 días si no te gusta</p></footer>
    </body></html>
    """

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
