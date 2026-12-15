import os, requests
from flask import Flask

app = Flask(__name__)

def ema(valores, periodo):
    # Calcula EMA, jefe
    k = 2 / (periodo + 1)
    ema_val = valores[0]
    resultado = [ema_val]
    for v in valores[1:]:
        ema_val = v * k + ema_val * (1 - k)
        resultado.append(ema_val)
    return resultado

def rsi_calc(precios, periodo=14):
    # Calcula RSI, jefe
    ganancias = []
    perdidas = []
    for i in range(1, len(precios)):
        cambio = precios[i] - precios[i-1]
        ganancias.append(max(cambio, 0))
        perdidas.append(max(-cambio, 0))
    if len(ganancias) < periodo:
        return 50
    avg_gan = sum(ganancias[:periodo]) / periodo
    avg_per = sum(perdidas[:periodo]) / periodo
    for i in range(periodo, len(ganancias)):
        avg_gan = (avg_gan * (periodo-1) + ganancias[i]) / periodo
        avg_per = (avg_per * (periodo-1) + perdidas[i]) / periodo
    if avg_per == 0:
        return 100
    rs = avg_gan / avg_per
    return 100 - (100 / (1 + rs))

def get_datos_5m():
    try:
        # Oro en bolsa, 5 minutos, jefe - Yahoo Finance gratis, jefe
        url = "https://query1.finance.yahoo.com/v8/finance/chart/GC=F?interval=5m&range=1d"
        headers = {"User-Agent": "Mozilla/5.0"}
        r = requests.get(url, headers=headers, timeout=10)
        data = r.json()["chart"]["result"][0]
        cierres = data["indicators"]["quote"][0]["close"]
        cierres = [c for c in cierres if c is not None]
        return cierres
    except:
        return [3665, 3660, 3655, 3648, 3645, 3650, 3660, 3665, 3670, 3668, 3665, 3660, 3658, 3650, 3645, 3642]

@app.route("/")
def home():
    cierres = get_datos_5m()
    precio = cierres[-1]
    precio_ant = cierres[-2]

    ema9_list = ema(cierres, 9)
    ema21_list = ema(cierres, 21)
    ema9 = ema9_list[-1]
    ema21 = ema21_list[-1]
    rsi = rsi_calc(cierres)

    # === SEÑAL 5 MINUTOS, JEFE ===
    if ema9 > ema21 and rsi > 45 and rsi < 65 and precio > precio_ant:
        senal = "🟢 COMPRA - 5 MIN"
        color = "green"
        consejo = "Compra ahora, jefe. EMA 9 arriba, RSI bueno, jefe."
    elif ema9 < ema21 and rsi < 55 and rsi > 35 and precio < precio_ant:
        senal = "🔴 VENTA - 5 MIN"
        color = "red"
        consejo = "Vende, jefe. Está bajando, jefe. No compres, jefe."
    else:
        senal = "🟡 ESPERA - NO ENTRES"
        color = "orange"
        consejo = "Espera, jefe. No está claro, jefe. No entres, jefe."

    # Precios buenos, jefe
    gramo_24k_chf = (precio / 31.1035) * 0.88
    gramo_14k_chf = gramo_24k_chf * 0.585
    gramo_14k_dop = (precio / 31.1035) * 62 * 0.585

    # Historial para que veas que se mueve, jefe
    historial = ""
    for i, p in enumerate(c
