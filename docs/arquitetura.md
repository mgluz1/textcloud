# Arquitetura do TextCloud

**Local:** navegador acessa `localhost:8000`. A Web envia `POST /analyze` com JSON para `http://analyzer:8001`. O Analyzer devolve métricas JSON e a Web renderiza HTML. Cada serviço tem Dockerfile. Compose cria a rede e aguarda o healthcheck. A porta 8001 não é publicada no host. Não há banco nem volumes persistentes.

**Nuvem preparada:** dois Web Services Free no Render, região `virginia`. Cada Dockerfile gera um container independente. Navegador e Web conversam por HTTPS. Web e Analyzer também usam HTTPS pela URL pública do Analyzer, com token entre servidores, porque Free não recebe chamadas pela rede privada. O Render não executa Compose.

**Estado em 01/12/2026:** código e teste HTTP local prontos. Docker aprovado no GitHub Actions. Deploy e URLs reais pendentes. Web e Analyzer exibiram 200 MB de disk usage e 48,8 MB de content size por imagem. CPU, RAM e arquitetura da hospedagem ainda não verificados. Não há VM dedicada escolhida pelo grupo. O serviço gerenciado abstrai a infraestrutura.

Python/Flask aproveitam a implementação existente. Gunicorn atende requisições. Docker empacota o ambiente. Slim reduz os componentes da base. Dois serviços atendem ao EXTRA-EXTRA e separam interface e cálculo, com latência de rede adicional. Render é a opção gratuita preparada para Docker e HTTPS.

CPU calcula, RAM mantém os dados temporariamente e rede transporta texto e métricas. Containers compartilham o kernel do host e não são duas máquinas virtuais. Para 100 usuários, primeiro medir carga e gargalos. O plano Free não oferece escala horizontal de instâncias.
