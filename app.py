from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return """
    <!DOCTYPE html>
    <html lang="es">
    <head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>JOYAS 316L | Benji - Suiza</title>
    <style>
      body{font-family:Arial,sans-serif;background:#111;color:#fff;margin:0;text-align:center}
      header{background:gold;color:#111;padding:20px}
      .card{background:#222;border:2px solid gold;border-radius:15px;width:280px;padding:15px;margin:15px auto}
      .price{font-size:22px;font-weight:bold}
      .btn{display:block;background:#25D366;color:#fff;padding:12px;border-radius:10px;text-decoration:none;font-weight:bold;margin:10px}
      .btn-buy{background:gold;color:#111}
    </style></head>
    <body>
    <header><h1>JOYAS 316L - SUIZA</h1><p>Acero Quirurgico 316L | No se pone negro</p></header>
    <div class="card"><h2>Cadena Cubana 316L Dorada</h2><p>55cm - 5mm - No se oxida</p><div class="price">35 CHF</div><a class="btn btn-buy" href="https://wa.me/41780000000">COMPRAR AHORA</a></div>
    <div class="card"><h2>Cruz Cristal 316L</h2><p>Con cristal - Brilla mucho</p><div class="price">29 CHF</div><a class="btn btn-buy" href="https://wa.me/41780000000">COMPRAR AHORA</a></div>
    <div class="card"><h2>Brazalete Cubano 316L</h2><p>Dorado y Plateado</p><div class="price">29 CHF</div><a class="btn btn-buy" href="https://wa.me/41780000000">COMPRAR AHORA</a></div>
    <a class="btn" href="https://wa.me/41780000000">HABLAR POR WHATSAPP</a>
    <p>Benji - Ginebra, Suiza | Pago: Twint / Efectivo</p>
    </body></html>
    """

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
