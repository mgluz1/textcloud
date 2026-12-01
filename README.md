![TextCloud — Entenda seu texto.](docs/assets/textcloud-banner.png)

# TextCloud

Analisador de textos da AED N2 de Arquitetura de Computadores II (CMP1059), PUC Goiás. Professor Rovilson Mezencio.

**Equipe:** Davi, Miguel, Marcelo, Lucas e Pedro. **Apresentadores:** Davi, Marcelo e Pedro. Miguel e Lucas ficam no apoio técnico.

## Acessar

- **Aplicação:** https://textcloud-web-mgluz1.onrender.com
- **Repositório:** https://github.com/mgluz1/textcloud
- **API Analyzer:** https://textcloud-analyzer-mgluz1.onrender.com/health

Os dois serviços estão no plano **Free** do Render, na região **Virginia**, e foram testados em 01/12/2026. A análise completa pela URL pública retornou os valores esperados.

![Aplicação funcionando na nuvem](docs/prints/site-publico.jpg)

## O que faz

Conta palavras, caracteres incluindo espaços e frases por pontuação. Estima a leitura a 200 palavras/minuto. Aceita até 20.000 caracteres. Frases e leitura são estimativas. O código não grava o texto e não possui cadastro ou banco de dados.

## Executar localmente

Pré-requisito: Docker Desktop aberto com Compose v2, ou Docker Engine com o plugin Compose no Linux. Depois de baixar o projeto, entre na pasta que contém `docker-compose.yml`:

```bash
docker compose up --build
```

Abra **http://localhost:8000**. Analise `Olá, mundo! Tudo bem?`. Resultado esperado: **4 palavras, 21 caracteres, 2 frases e 0m 2s**.

Em outro terminal na mesma pasta:

```bash
docker compose ps
docker compose logs web analyzer
```

Para executar em segundo plano e parar depois:

```bash
docker compose up --build -d --wait
docker compose down
```

O Compose cria a rede dos containers. A Web usa `ANALYZER_URL=http://analyzer:8001`, aguarda o healthcheck do Analyzer e publica a porta 8000 no computador. A porta 8001 do Analyzer fica na rede dos containers.

## Testes

Com Python 3.12:

```bash
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python tests/check_http.py
```

O último comando precisa das portas 8000 e 8001 livres e inicia dois processos Gunicorn. Não execute junto do Compose. Ele verifica a análise e o tratamento da falha do Analyzer.

- **10 testes automatizados aprovados.**
- [Execução real do Docker Compose no GitHub Actions](https://github.com/mgluz1/textcloud/actions/runs/46694963099).
- [Logs e registros dos dois containers](docs/evidencias-docker/).
- [Verificação pública da hospedagem](docs/hospedagem.md) e [registro HTTP](docs/verificacao-publica.json).

![Registro dos dois containers saudáveis no CI](docs/prints/containers-ci.jpg)

## Hospedagem real

| Serviço | Dockerfile | Porta do processo | Plano | Região |
|---|---|---:|---|---|
| Web | `Dockerfile` | 8000 | Free | Virginia |
| Analyzer | `Dockerfile.analyzer` | 8001 | Free | Virginia |

Os serviços foram criados separadamente no Render a partir da branch `main`. O provedor constrói cada Dockerfile e executa um container por serviço. **Render não executa o Compose.** Na nuvem, a Web chama a URL pública HTTPS do Analyzer com um token guardado apenas nos servidores. O navegador não recebe o token. Serviços Free não recebem tráfego pela rede privada.

O plano Free oferece **0,1 CPU e 512 MB de RAM por serviço**, conforme a documentação oficial. Esses são recursos do plano, não medições de consumo da aplicação. O campo `plan: free` dos dois serviços foi confirmado na API do Render.

### Reproduzir a hospedagem

1. No Render, crie um **Web Service**, com runtime **Docker**, a partir deste repositório, branch `main`.
2. Para o Analyzer, escolha `Dockerfile.analyzer`, plano **Free**, região **Virginia** e `PORT=8001`. Defina `API_TOKEN` com um segredo gerado para essa instalação.
3. Crie a Web usando `Dockerfile`, plano **Free**, a mesma região e `PORT=8000`.
4. Na Web, defina `ANALYZER_URL` com a URL HTTPS real do Analyzer, sem `/analyze` no final, e `API_TOKEN` com o mesmo segredo. Não publique o valor no GitHub ou em prints.
5. Aguarde os dois deploys ficarem `live`. Abra `/health` de cada um e analise o exemplo na Web. O `/health` da Web verifica seu processo. A análise confirma o percurso completo.

O [render.yaml](render.yaml) é uma alternativa para criar uma nova instalação por Blueprint. Ele não está gerenciando os serviços atuais. Ao usar essa alternativa, informe `ANALYZER_URL` com a URL do Analyzer da nova instalação e confira os nomes para evitar duplicação de serviços.

O deploy atual usa a verificação TCP padrão do Render; os endpoints `/health` também foram conferidos por HTTP. Os serviços públicos responderam com status 200 e a análise funcionou no navegador. Também testamos a partir do ambiente de revisão, fora da rede doméstica. Um teste adicional no celular da equipe pode ser feito antes da apresentação.

### Antes de apresentar

O Free suspende serviços após 15 minutos sem tráfego. Abra o [health do Analyzer](https://textcloud-analyzer-mgluz1.onrender.com/health), o [health da Web](https://textcloud-web-mgluz1.onrender.com/health) e faça uma análise antes de começar. Se estiverem iniciando, aguarde e tente novamente. Os dois serviços compartilham a cota de 750 horas/mês do workspace. Não habilite recursos pagos ou cobranças.

## Arquitetura e escolhas

[Mapa de uma página em SVG](docs/arquitetura.svg) · [Mapa em PDF](docs/arquitetura.pdf) · [Explicação](docs/arquitetura.md).

Python e Flask atendem às contagens e ao formulário. Gunicorn serve a aplicação. Docker empacota o ambiente. A separação em Web e Analyzer atende ao EXTRA-EXTRA do grupo com cinco integrantes, com uma chamada de rede entre os serviços. O Render Free fornece a hospedagem e o HTTPS dentro de suas cotas.

CPU calcula, RAM mantém os dados temporários e rede transporta texto e resultados. Não fizemos teste de carga nem medição de consumo de CPU/RAM. No build do GitHub Actions, cada imagem exibiu 200 MB de disk usage e 48,8 MB de content size. As imagens podem compartilhar camadas.

## SURPREENDA

[Experimento original e print](docs/surpreenda.md): normal **1,63 GB / 418 MB** e slim **200 MB / 48,8 MB** (disk usage / content size). Aproximadamente **88% menos disco**. Esses resultados originais foram preservados e não representam uma nova comparação dos dois serviços. Não medem RAM nem velocidade.

## Apresentação e entrega

[Roteiro curto por slide](docs/apresentacao.md) · [Falas individuais](docs/roteiros/) · [Checklist](docs/checklist.md) · [Mensagem pronta para o Teams](docs/entrega-teams.md).

As falas curtas estão divididas entre Davi, Marcelo e Pedro, sem marcação de tempo, conforme orientação de Miguel. O enunciado original continua prevendo 10 minutos + 3 de SURPREENDA e registra o prazo de 23/11/2026. O roteiro curto não altera essas exigências do professor. O envio no Teams aguarda confirmação de Miguel e indicação da tarefa de destino.

Fontes oficiais consultadas em 01/12/2026: [Free](https://render.com/docs/free), [planos](https://render.com/docs/compute-plans), [Docker](https://render.com/docs/docker), [rede privada](https://render.com/docs/private-network).
