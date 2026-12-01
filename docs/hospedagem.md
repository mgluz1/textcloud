# Hospedagem verificada em 01/12/2026

**Aplicação:** https://textcloud-web-mgluz1.onrender.com

**Repositório:** https://github.com/mgluz1/textcloud

| Serviço | URL | Plano | Região | Estado verificado |
|---|---|---|---|---|
| Web | https://textcloud-web-mgluz1.onrender.com | Free | Virginia | live |
| Analyzer | https://textcloud-analyzer-mgluz1.onrender.com | Free | Virginia | live |

Os serviços foram criados diretamente no Render, a partir da branch `main`, com runtime Docker. O Analyzer usa `Dockerfile.analyzer`, porta 8001, e a Web usa `Dockerfile`, porta 8000. O commit de código implantado e testado foi `bf539b1ed20b4d010a7e04787ddc444fb299cbd6`. As atualizações posteriores desta entrega são de documentação e materiais.

Deploys verificados: Web `dep-dc7gse29lscs73akat8g` e Analyzer `dep-dc7gs8vlk1mc73evqcj0`. IDs e configurações sem segredos estão em [servicos-render.json](servicos-render.json).

## Teste público

- `GET /health` do Analyzer: 200, `{"status":"ok"}`.
- `GET /health` da Web: 200, `{"status":"ok"}`.
- `POST /` na Web com `Olá, mundo! Tudo bem?`: 200, com 4 palavras, 21 caracteres, 2 frases e 2 segundos.
- O mesmo fluxo foi executado pelo navegador público, com o resultado visível no print abaixo.
- Os logs do Render registraram `POST /analyze` no Analyzer e `POST /` na Web, ambos com status 200.

![Análise pela URL pública](prints/site-publico.jpg)

O teste foi realizado fora da rede doméstica, pelo ambiente de revisão e pelo navegador remoto. Não afirmamos que a equipe já testou em seu próprio celular. Esse teste adicional pode ser feito antes da apresentação.

## Rede e recursos

No Render Free, a Web usa a URL pública HTTPS do Analyzer. O segredo `API_TOKEN` fica configurado nos dois servidores e não é enviado ao navegador nem publicado no repositório. O Compose continua sendo a forma de execução local pela rede dos containers. Render executa os Dockerfiles separadamente.

O plano Free documenta 0,1 CPU e 512 MB de RAM por serviço. O plano e a região foram confirmados na API. Esses valores não são medições de uso de CPU e memória. O deploy atual usa a verificação TCP padrão do provedor; os endpoints HTTP `/health` também foram testados manualmente.

Os serviços Free podem suspender após 15 minutos sem tráfego e compartilham 750 horas/mês. Antes de apresentar, abrir os dois `/health` e fazer uma análise. Não foram criados banco, disco ou serviço pago.

Fontes: [planos](https://render.com/docs/compute-plans), [Free](https://render.com/docs/free), [rede privada](https://render.com/docs/private-network), [Docker](https://render.com/docs/docker).
