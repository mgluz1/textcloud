# Execução real em Docker

[Workflow aprovado em 01/12/2026, 13h45 (Brasília)](https://github.com/mgluz1/textcloud/actions/runs/46694963099). Commit testado: `0244efb4ef34313befae22c5d9d5b2cb4667b6e1`.

O GitHub Actions construiu as duas imagens, iniciou `docker compose up --build -d --wait`, confirmou ambos os containers saudáveis e enviou o exemplo pela Web. O resultado foi 4 palavras, 21 caracteres, 2 frases e 2 segundos. Os logs mostram `POST /analyze` no Analyzer e `POST /` na Web, ambos com status 200. Ao final, o workflow parou os containers. Essa execução de teste não é uma hospedagem pública permanente.

- `containers.txt`: saída real de docker compose ps.
- `logs.txt`: logs reais dos dois serviços.
- `images.txt`: saída real de docker image ls filtrada para as duas imagens TextCloud. Cada imagem exibiu 200 MB de disk usage e 48,8 MB de content size. Não some esses valores como uso físico do host, pois as imagens compartilham camadas.
- [Print do resultado no GitHub Actions](../prints/github-actions.jpg).

Esses tamanhos novos são separados do SURPREENDA original, cujos valores foram preservados. CPU e RAM de consumo da aplicação não foram medidos.

![Registro dos dois containers saudáveis, coletado no CI](../prints/containers-ci.jpg)
