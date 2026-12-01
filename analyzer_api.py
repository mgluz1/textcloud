"""API do container Analyzer. Recebe JSON e devolve as métricas."""
import hmac
import os
from flask import Flask, request
from analyzer import analyze_text

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 256 * 1024
API_TOKEN = os.environ.get("API_TOKEN", "")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/analyze")
def analyze():
    if API_TOKEN and not hmac.compare_digest(request.headers.get("Authorization", ""), "Bearer " + API_TOKEN):
        return {"error": "Não autorizado."}, 401
    data = request.get_json(silent=True)
    text = data.get("text") if isinstance(data, dict) else None
    if not isinstance(text, str) or not text.strip():
        return {"error": "Envie um texto não vazio em JSON."}, 400
    if len(text) > 20000:
        return {"error": "O texto deve ter até 20.000 caracteres."}, 400
    return analyze_text(text)


@app.errorhandler(413)
def too_large(_error):
    return {"error": "O texto enviado é muito grande."}, 413


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8001)
