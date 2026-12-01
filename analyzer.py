"""Cálculos simples de estatísticas de texto."""
import re
import math


def analyze_text(text):
    # Palavras: letras e números, inclusive acentos e palavras com hífen.
    words = re.findall(r"[^\W_]+(?:[-’'][^\W_]+)*", text, re.UNICODE)
    # Frases: trechos separados por ponto, exclamação ou interrogação.
    sentences = [part for part in re.split(r"[.!?…]+", text) if re.search(r"\w", part)]
    return {
        "words": len(words),
        "characters": len(text),
        "sentences": len(sentences),
        "reading_seconds": math.ceil(len(words) * 60 / 200),
    }
