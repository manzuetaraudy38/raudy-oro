from flask import Flask
import random
app = Flask(__name__)

def una_jugada():
    bajos = random.sample(range(1, 26), 2)
    altos = random.sample(range(26, 51), 3)
    numeros = sorted(bajos + altos)
    estrellas = sorted([random.randint(1, 6), random.randint(7, 12)])
    return numeros, estrellas

@app.route('/')
def home():
    jugadas = [una_jugada() for _ in range(3)]
    html_j = ""
    for i, (nums, est) in enumerate(jugadas, 1):
        html_j += f'''
        <div style="background:#131729;border-radius:15px;padding:15px;margin:10px;border:2px solid #FFD700">
          <div style="font-size:20px;color:#FFD700">JUGADA {i}</div>
          <div style="font-size:30px;font-weight:bold">{ " - ".join(map(str, nums)) }</div>
          <div style="font-size:22px;color:yellow">⭐ Estrellas: {est[0]} - {est[1]}</div>
        </div>
        '''
    html = f'''
    <body style="background:#0b0e1a;color:white;font-family:Arial;text-align:center;padding:10px">
    <h2 style="font-size:30px">🍀 TIENDA DE RAUDY 🍀</h2>
    <h3 style="color:#FFD700">TUS NUMEROS EUROMILLON</h3>

    <div style="background:red;color:white;padding:12px;border-radius:10px;font-weight:bold;font-size:16px;margin:10px">
    ⚠️ IMPORTANTE: Estos numeros son AL AZAR para entretenimiento. NO garantizo que ganen. La loteria es suerte. Juega con responsabilidad. Solo mayores de 18 años.
    </div>

    {html_j}

    <div style="background:#1a1f3a;padding:15px;border-radius:15px;margin:10px">
    <h3>💰 COMO COMPRAR</h3>
    <p style="font-size:20px">1 Jugada Personalizada = 2 CHF</p>
    <p style="font-size:20px">3 Jugadas = 5 CHF</p>
    <p>Paga por TWINT o Bizum y mandame el comprobante por WhatsApp, jefe.</p>
    <a href="https://wa.me/41000000000?text=Hola%20Raudy%20quiero%20mis%20numeros%20Euromillon" style="display:inline-block;background:green;color:white;padding:15px 25px;border-radius:12px;font-weight:bold;font-size:20px;text-decoration:none">📲 PEDIR POR WHATSAPP</a>
    <p style="font-size:13px;color:gray">Cambia el numero 41000000000 por tu numero real de WhatsApp, jefe.</p>
    </div>

    <button onclick="location.reload()" style="background:#FFD700;padding:14px 22px;border-radius:12px;font-weight:bold;font-size:20px;border:none">🎲 VER OTROS NUMEROS DEMO</button>
    <p style="font-size:12px;color:gray;margin-top:15px">Tienda de Raudy - Numeros al azar - Juega responsablemente</p>
    </body>
    '''
    return html

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
