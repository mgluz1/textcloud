"""Servidor web do TextCloud."""
from flask import Flask, render_template, request
import json
import os
from urllib.request import Request, urlopen
from urllib.error import URLError

app = Flask(__name__)
# Limita o tamanho da requisição para evitar consumo excessivo de memória.
app.config["MAX_CONTENT_LENGTH"] = 256 * 1024
MAX_TEXT = 20000
ANALYZER_URL = os.environ.get("ANALYZER_URL", "http://localhost:8001").rstrip("/")
API_TOKEN = os.environ.get("API_TOKEN", "")


def call_analyzer(text):
    headers = {"Content-Type": "application/json"}
    if API_TOKEN:
        headers["Authorization"] = "Bearer " + API_TOKEN
    payload = json.dumps({"text": text}).encode("utf-8")
    api_request = Request(ANALYZER_URL + "/analyze", data=payload, headers=headers)
    # O plano gratuito pode precisar acordar o segundo container.
    with urlopen(api_request, timeout=90) as response:
        result = json.load(response)
    keys = ("words", "characters", "sentences", "reading_seconds")
    if not isinstance(result, dict) or any(type(result.get(k)) is not int or result[k] < 0 for k in keys):
        raise ValueError("Resposta inválida do Analyzer")
    return result


@app.route("/", methods=["GET", "POST"])
def index():
    text = ""
    result = None
    error = None
    if request.method == "POST":
        text = request.form.get("text", "")
        if not text.strip():
            error = "Digite ou cole um texto para analisar."
        elif len(text) > MAX_TEXT:
            error = "O texto deve ter até 20.000 caracteres."
        else:
            try:
                result = call_analyzer(text)
            except (URLError, TimeoutError, ValueError, OSError):
                return render_template("index.html", text=text, result=None,
                    error="O serviço de análise está iniciando ou indisponível. Tente novamente em instantes."), 503
    return render_template("index.html", text=text, result=result, error=error)


@app.errorhandler(413)
def too_large(_error):
    return render_template("index.html", text="", result=None,
                           error="O texto enviado é muito grande."), 413


@app.get("/health")
def health():
    return {"status": "ok"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
