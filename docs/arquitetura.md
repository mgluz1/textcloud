# Arquitetura do TextCloud

## Local com Compose

O navegador acessa `http://localhost:8000`. A Web envia `POST /analyze` com o texto em JSON para `http://analyzer:8001`. O Analyzer calcula as quatro métricas e responde em JSON. A Web renderiza o resultado em HTML.

Cada serviço tem Dockerfile. O Compose cria a rede e aguarda o healthcheck do Analyzer antes de iniciar a Web. A porta 8001 não é publicada no computador. Não há banco de dados nem volumes persistentes.

## Nuvem implantada

Dois Web Services Docker no plano **Free** do Render, região **Virginia**:

- Web: https://textcloud-web-mgluz1.onrender.com
- Analyzer: https://textcloud-analyzer-mgluz1.onrender.com

O navegador acessa a Web por HTTPS. A Web chama a URL HTTPS pública do Analyzer, com um token configurado apenas nos servidores. O Free não permite receber chamadas pela rede privada. Render constrói os dois Dockerfiles separadamente e não executa Docker Compose.

Ambos os deploys foram confirmados como `live` em 01/12/2026. Os dois `/health` responderam com status 200 e a análise pública funcionou por HTTP e no navegador.

## Escolhas

Python e Flask atendem às contagens e ao formulário com pouco código. Gunicorn serve as aplicações. Docker empacota as dependências. A separação em Web e Analyzer atende ao EXTRA-EXTRA e divide interface e cálculo, acrescentando uma chamada de rede. Render Free oferece a execução dos containers e o HTTPS sem contratar um plano pago.

Cada serviço usa o plano Free, documentado com **0,1 CPU e 512 MB de RAM**. O grupo não escolheu uma CPU física específica. Não medimos consumo de CPU/RAM nem desempenho com 100 usuários. No build do GitHub Actions, cada imagem exibiu 200 MB de disk usage e 48,8 MB de content size. O experimento SURPREENDA mantém seus resultados originais separadamente.

CPU calcula. RAM mantém os dados temporários. Rede transporta texto e métricas. Containers compartilham o kernel do host e não equivalem a duas máquinas virtuais.

[Mapa SVG](arquitetura.svg) · [Mapa PDF](arquitetura.pdf) · [Evidências da nuvem](hospedagem.md)
