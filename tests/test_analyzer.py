import unittest
from analyzer import analyze_text


class AnalyzerTests(unittest.TestCase):
    def test_example(self):
        self.assertEqual(analyze_text("Olá, mundo! Tudo bem?"), {
            "words": 4, "characters": 21, "sentences": 2, "reading_seconds": 2
        })

    def test_empty(self):
        self.assertEqual(analyze_text(""), {"words": 0, "characters": 0, "sentences": 0, "reading_seconds": 0})

    def test_accents_hyphen_and_multiple_punctuation(self):
        result = analyze_text("Pós-graduação é útil!!!\nSim…")
        self.assertEqual(result["words"], 4)
        self.assertEqual(result["sentences"], 2)

    def test_reading_speed(self):
        self.assertEqual(analyze_text("palavra " * 200)["reading_seconds"], 60)

    def test_no_final_punctuation(self):
        self.assertEqual(analyze_text("Uma frase sem ponto")["sentences"], 1)


if __name__ == "__main__":
    unittest.main()
