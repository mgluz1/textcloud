![TextCloud — Entenda seu texto.](docs/assets/textcloud-banner.png)

# TextCloud

Analisador de textos. AED N2 de Arquitetura de Computadores II (CMP1059), PUC Goiás. Professor Rovilson Mezencio.

**Equipe:** Davi, Miguel, Marcelo, Lucas e Pedro. Miguel e Lucas implementam e dão apoio técnico. Davi, Marcelo e Pedro apresentam.

## Estado da entrega

Código separado em **Web** e **Analyzer**, com dois Dockerfiles e Docker Compose. **10 testes aprovados** e comunicação HTTP real validada com dois processos Gunicorn. Os dois containers foram construídos e testados com sucesso no GitHub Actions. O deploy público ainda está pendente.

**GitHub:** https://github.com/mgluz1/textcloud

**Aplicação pública:** deploy pendente. Ainda não há URL de aplicação verificada.

## O que faz

Conta palavras, caracteres incluindo espaços e frases por pontuação. Estima leitura a 200 palavras/minuto. Palavras podem ter acentos, hífen e apóstrofo. Frases e leitura são estimativas. Aceita até 20.000 caracteres. O código não grava o texto e não possui cadastro ou banco de dados.

A Web entrega HTML/CSS e envia o texto por HTTP ao Analyzer. Só o Analyzer calcula as métricas. O HTML e o CSS originais foram preservados.

## Execução local

Pré-requisito: Docker Desktop aberto com Compose v2, ou Docker Engine com o plugin Compose no Linux. Baixe o projeto, extraia e entre na pasta que contém `docker-compose.yml`.

```bash
docker compose up --build
```

Abra **http://localhost:8000**. Cole `Olá, mundo! Tudo bem?` e clique em **Analisar texto**. Esperado: **4 palavras, 21 caracteres, 2 frases e 0m 2s**.

Em outro terminal na mesma pasta, confira os serviços e os logs:

```bash
docker compose ps
docker compose logs web analyzer
```

Para iniciar em segundo plano e parar depois:

```bash
docker compose up --build -d --wait
docker compose down
```

O Compose cria uma rede com DNS `analyzer`. A Web usa `ANALYZER_URL=http://analyzer:8001` e aguarda o healthcheck do Analyzer. Somente `8000:8000` é publicado no computador. `expose: 8001` documenta a porta interna, sem publicá-la no host.

## Testes

Com Python 3.12 instalado:

```bash
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python tests/check_http.py
```

O último comando inicia Web e Analyzer em processos separados e verifica a análise e a resposta 503 quando o Analyzer para. As portas 8000 e 8001 precisam estar livres. Não execute junto do Compose. Registro em [docs/verificacao-http.json](docs/verificacao-http.json).

O [workflow aprovado](https://github.com/mgluz1/textcloud/actions/runs/46694963099) construiu e iniciou os dois containers e confirmou a análise pela Web. As [evidências reais](docs/evidencias-docker/) incluem os dois containers saudáveis, logs HTTP e tamanhos das imagens. O teste de CI encerra os containers e não substitui a hospedagem pública.

## Hospedagem gratuita no Render

[render.yaml](render.yaml) define **dois Web Services `plan: free`**. O Render constrói cada Dockerfile e executa um container por serviço. **Não executa Docker Compose.** O Compose inicia os dois serviços localmente.

1. Publique o conteúdo desta pasta no GitHub.
2. No [Render](https://dashboard.render.com/), escolha **New → Blueprint** e selecione o repositório. Confira que ambos os serviços usam **Free**, sem recurso pago ou cartão.
3. O Analyzer usa `Dockerfile.analyzer`, porta 8001. A Web usa `Dockerfile`, porta 8000. A região preparada é `virginia`. Use as URLs reais fornecidas pelo painel, pois os nomes podem receber sufixos.
4. O Blueprint gera `API_TOKEN` no Analyzer e compartilha seu valor com a Web. Não publique o token, nem o inclua em prints.
5. Configure `ANALYZER_URL` na Web com a **URL HTTPS real do Analyzer**, sem `/analyze` no final. Se o painel exigir esse valor antes de criar os serviços, crie o Analyzer primeiro como Web Service Free e depois a Web, com o mesmo token e as mesmas configurações do YAML.
6. Aguarde os dois deploys. Abra `/health` de cada serviço, com resposta esperada `{"status":"ok"}`. Depois analise o texto de exemplo pela interface da Web. O `/health` da Web verifica apenas seu processo, não a comunicação completa.
7. Repita o teste em outra rede, por exemplo no celular com dados móveis. Salve os prints em `docs/prints/` e atualize os links abaixo, o mapa e os slides.

**URL da Web:** pendente de deploy. **URL do Analyzer:** pendente de deploy.

No Compose, Web e Analyzer usam HTTP pela rede dos containers. No **Render Free, a rede privada não recebe chamadas**. A Web precisa usar a URL pública **HTTPS** do Analyzer com token entre os servidores. O navegador acessa a Web e não recebe esse token.

O Free suspende serviços após 15 minutos sem tráfego e a retomada pode levar cerca de um minuto por serviço. Antes da apresentação, abra os dois `/health` e faça uma análise. A Web aguarda até 90 segundos pelo Analyzer e pode pedir nova tentativa. Os dois serviços compartilham **750 horas/mês** do workspace. Isso não garante dois serviços ativos 24h por dia durante todo o mês. Não habilite serviços pagos ou cobranças e acompanhe as cotas.

No build real do GitHub Actions, cada imagem exibiu 200 MB de disk usage e 48,8 MB de content size. Consumo de CPU/RAM, recursos e arquitetura da hospedagem ainda precisam de verificação no painel.

Fontes oficiais consultadas em 01/12/2026: [Docker](https://render.com/docs/docker), [Free](https://render.com/docs/free), [rede](https://render.com/docs/private-network), [Blueprint](https://render.com/docs/blueprint-spec).

## Arquitetura e Dockerfiles

Veja [o mapa de uma página](docs/arquitetura.svg) e [as justificativas](docs/arquitetura.md).

Python e Flask atendem ao formulário e aos cálculos simples. Gunicorn serve a aplicação. Docker empacota o ambiente. Dois containers separam interface e cálculo e atendem ao EXTRA-EXTRA, com o custo de mais uma chamada de rede. Render Free é a hospedagem preparada para Docker e HTTPS, ainda pendente de validação.

Nos Dockerfiles: `ARG` permite trocar a base, `FROM` a seleciona, `WORKDIR` define `/app`, `COPY requirements.txt` copia dependências e `RUN pip install --no-cache-dir` instala sem manter o cache do pip. Os próximos `COPY` copiam somente os arquivos de cada serviço. `EXPOSE` documenta a porta, sem publicá-la. `CMD` inicia Gunicorn em `app:app` na Web e `analyzer_api:app` no Analyzer. Na Web, duas threads e timeout de 120 segundos acomodam a espera pela API no plano Free.

CPU executa as contagens. RAM mantém texto e resultado durante a requisição. Rede transporta texto e métricas. Não há teste de carga ou consumo medido de CPU/RAM. Não afirmamos suporte a 100 usuários simultâneos.

## Evidências e SURPREENDA

[Print original](docs/prints/surpreenda-original.png) preservado dos slides. [Resultados e limites](docs/surpreenda.md): normal **1,63 GB / 418 MB** e slim **200 MB / 48,8 MB** (disk usage / content size). Cerca de **88% menos disco**. A medição pertence à versão original, não a novos builds dos dois serviços. Não mede RAM ou velocidade.

O teste HTTP desta revisão está em `docs/verificacao-http.json`, com logs em `docs/log-app.txt` e `docs/log-analyzer_api.txt`. O [print do teste em Docker](docs/prints/github-actions.jpg) e os [registros dos containers](docs/evidencias-docker/containers.txt) foram coletados. Ainda faltam os prints do painel Free e do site público.

![Teste aprovado no GitHub Actions](docs/prints/github-actions.jpg)

![Registro dos dois containers saudáveis coletado no CI](docs/prints/containers-ci.jpg)

## Apresentação e entrega

[Cronograma](docs/apresentacao.md), [roteiros individuais](docs/roteiros/), [checklist](docs/checklist.md) e [mensagem para o Teams](docs/entrega-teams.md).

O enunciado registra entrega em **23/11/2026** e apresentações em **24 e 27/11/2026**. Confirmar com o professor o prazo aplicável à entrega atual. O envio no Teams depende de confirmação de Miguel.
