import os
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>ORO JEFE - FUNCIONA! ✅</h1>
    <h2>Precio Oro 14K: 60.52 CHF / gramo</h2>
    <h2 style="color:green;">SEÑAL: COMPRA</h2>
    <p>Si ves esto, jefe, ya se puso!</p>
    """

@app.route("/health")
def health():
    return "OK"

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
