from flask import Flask
app = Flask(__name__)

@app.route('/')
def tienda():
    return """
<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>RELOJES GINEBRA - Casio Originales</title>
<style>
body{font-family:Arial,sans-serif;background:#111;color:#fff;text-align:center;margin:0;padding:20px}
h1{color:#FFD700;font-size:28px}
.card{background:#222;border-radius:15px;padding:15px;margin:15px auto;max-width:350px}
.price{color:#FFD700;font-size:22px;font-weight:bold}
.old{color:#888;text-decoration:line-through}
.btn{display:block;background:#25D366;color:#fff;padding:14px;border-radius:10px;text-decoration:none;font-weight:bold;margin-top:10px;font-size:18px}
.top{background:#FFD700;color:#000;padding:10px;font-weight:bold;border-radius:10px}
</style>
</head>
<body>
<div class="top">🔥 CASIO NUEVOS - GENEVE 🔥</div>
<h1>⌚ RELOJES GINEBRA 👑</h1>
<p>Casio Originales - Nuevos con caja</p>
<p>📍 Plainpalais / Gare Cornavin | 💳 Cash o Twint</p>

<div class="card"><h2>Casio AE-1200</h2><p>Digital clasico</p><div><span class="old">75 CHF</span> <span class="price">59 CHF</span></div><a class="btn" href="https://wa.me/41767574050?text=Hola%20quiero%20el%20AE-1200">COMPRAR POR WHATSAPP</a></div>

<div class="card"><h2>Casio MQ-24</h2><p>Simple y elegante</p><div><span class="old">50 CHF</span> <span class="price">39 CHF</span></div><a class="btn" href="https://wa.me/41767574050?text=Hola%20quiero%20el%20MQ-24">COMPRAR POR WHATSAPP</a></div>

<div class="card"><h2>Casio W-218H Rojo</h2><p>Deportivo - Correa roja</p><div><span class="old">75 CHF</span> <span class="price">59 CHF</span></div><a class="btn" href="https://wa.me/41767574050?text=Hola%20quiero%20el%20W-218H">COMPRAR POR WHATSAPP</a></div>

<div class="card"><h2>Casio A158WEA Plata</h2><p>Vintage plateado</p><div><span class="old">85 CHF</span> <span class="price">65 CHF</span></div><a class="btn" href="https://wa.me/41767574050?text=Hola%20quiero%20el%20A158WEA">COMPRAR POR WHATSAPP</a></div>

<div class="card"><h2>Casio MRW-200H</h2><p>Grande - Deportivo</p><div><span class="old">85 CHF</span> <span class="price">65 CHF</span></div><a class="btn" href="https://wa.me/41767574050?text=Hola%20quiero%20el%20MRW-200H">COMPRAR POR WHATSAPP</a></div>

<div style="background:#FFD700;color:#000;padding:15px;border-radius:15px;max-width:350px;margin:20px auto"><h2>🔥 LOTE: 270 CHF</h2><a class="btn" href="https://wa.me/41767574050?text=Hola%20quiero%20los%205%20Casio">QUIERO LOS 5</a></div>
</body>
</html>
    """

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
