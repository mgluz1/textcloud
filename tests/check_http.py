"""Verifica Web e Analyzer reais em processos separados, sem simular HTTP."""
import json
import os
from pathlib import Path
import subprocess
import sys
import time
import urllib.parse
import urllib.request
from urllib.error import URLError, HTTPError

ROOT = Path(__file__).resolve().parents[1]
processes = []
evidence = {"environment": "Dois processos Gunicorn locais. Não comprova execução em Docker ou na nuvem.", "checks": {}}
try:
    for module, port in [("analyzer_api:app", 8001), ("app:app", 8000)]:
        log = (ROOT / "docs" / ("log-" + module.split(":")[0] + ".txt")).open("w")
        process = subprocess.Popen([sys.executable, "-m", "gunicorn", "--bind", f"127.0.0.1:{port}", module], cwd=ROOT, stdout=log, stderr=log,
            env={**os.environ, "ANALYZER_URL": "http://127.0.0.1:8001", "API_TOKEN": ""})
        processes.append(process)
        for attempt in range(50):
            try:
                with urllib.request.urlopen(f"http://127.0.0.1:{port}/health", timeout=2) as r:
                    evidence["checks"][f"health_{port}"] = {"status": r.status, "body": json.load(r)}
                break
            except URLError:
                if process.poll() is not None:
                    raise RuntimeError("Gunicorn encerrou antes do teste")
                time.sleep(0.1)
        else:
            raise RuntimeError("Serviço não iniciou")
    req = urllib.request.Request("http://127.0.0.1:8000/", data=urllib.parse.urlencode({"text": "Olá, mundo! Tudo bem?"}).encode())
    with urllib.request.urlopen(req) as r:
        html = r.read().decode()
        assert r.status == 200
        assert all(x in html for x in ['<strong>4</strong>', '<strong>21</strong>', '<strong>2</strong>', '0<em>m</em> 2<em>s</em>'])
        evidence["checks"]["web_to_analyzer"] = {"status": 200, "words": 4, "characters": 21, "sentences": 2, "reading_seconds": 2}
    processes[0].terminate()
    processes[0].wait(timeout=10)
    try:
        urllib.request.urlopen(req)
        raise AssertionError("Deveria retornar 503")
    except HTTPError as e:
        assert e.code == 503
        assert "Olá, mundo! Tudo bem?" in e.read().decode()
        evidence["checks"]["analyzer_stopped"] = {"status": 503, "text_preserved": True}
    (ROOT / "docs" / "verificacao-http.json").write_text(json.dumps(evidence, indent=2, ensure_ascii=False))
    print(json.dumps(evidence, indent=2, ensure_ascii=False))
finally:
    for process in processes:
        if process.poll() is None:
            process.terminate()
            process.wait(timeout=10)
