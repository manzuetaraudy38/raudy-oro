//@version=6
indicator("ORO JEFE 5M EN VIVO - Señal Real", overlay=true)

// === CONFIG, JEFE ===
emaRapida = input.int(9, "EMA Rapida")
emaMedia = input.int(21, "EMA Media")
emaLenta = input.int(50, "EMA Lenta")
rsiLen = input.int(14, "RSI")
rsiSobreventa = input.int(35, "RSI Compra abajo de")
rsiSobrecompra = input.int(65, "RSI Venta arriba de")

// === INDICADORES, JEFE ===
ema9 = ta.ema(close, emaRapida)
ema21 = ta.ema(close, emaMedia)
ema50 = ta.ema(close, emaLenta)
rsi = ta.rsi(close, rsiLen)
vwapVal = ta.vwap(close)

// MACD, JEFE
[macdLine, signalLine, _] = ta.macd(close, 12, 26, 9)
macdCompra = ta.crossover(macdLine, signalLine)
macdVenta = ta.crossunder(macdLine, signalLine)

// === SEÑAL FUERTE, JEFE ===
// COMPRA: Precio arriba de EMA50 + EMA9 arriba de EMA21 + RSI subiendo + MACD verde + Precio arriba de VWAP
compra = close > ema50 and ta.crossover(ema9, ema21) and rsi > 40 and rsi < 65 and macdCompra and close > vwapVal

// VENTA: Precio abajo de EMA50 + EMA9 abajo de EMA21 + RSI bajando + MACD rojo + Precio abajo de VWAP
venta = close < ema50 and ta.crossunder(ema9, ema21) and rsi < 60 and rsi > 35 and mac
