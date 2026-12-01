# Pedro — Docker, arquitetura e SURPREENDA

## 5:00–6:00 · slide 4

Como somos cinco integrantes, o EXTRA-EXTRA exige pelo menos dois serviços em containers que conversem entre si. Separamos a interface Web do Analyzer. A Web recebe o formulário e renderiza HTML. O Analyzer recebe o texto em JSON e devolve as quatro métricas.

No Docker Compose, o navegador acessa a porta oito mil da Web. A Web chama o nome analyzer na porta oito mil e um. O Compose fornece a rede e a resolução desse nome. A porta do Analyzer fica acessível aos containers, sem ser publicada no computador.

Na hospedagem gratuita preparada no Render, cada serviço executa seu próprio container. Como o plano Free não recebe tráfego pela rede privada, a comunicação entre os dois usa a URL pública HTTPS do Analyzer. Um token configurado nos servidores acompanha essa chamada. O navegador não recebe o token. O Render constrói os Dockerfiles separadamente e não executa o Compose.

## 6:00–7:25 · slide 5 e Dockerfiles

No Dockerfile, ARG permite escolher a imagem Python para o build. FROM seleciona essa base. WORKDIR define a pasta de trabalho como barra app. COPY requirements copia a lista de bibliotecas. RUN pip install instala essas bibliotecas sem manter o cache do pip na imagem.

Depois, COPY leva os arquivos usados pelo serviço. A Web copia app.py, templates e static. O Analyzer copia analyzer.py e analyzer_api.py. EXPOSE documenta a porta, mas não a publica sozinho. CMD inicia Gunicorn e informa qual objeto Flask ele deve carregar.

O Analyzer usa a porta oito mil e um e carrega analyzer_api dois pontos app. A Web usa a porta oito mil e carrega app dois pontos app. Sua configuração também permite aguardar a inicialização do segundo serviço no plano gratuito.

## 7:25–8:00 · Docker Compose

O Compose declara os dois builds, publica a porta da Web e configura o endereço do Analyzer. O healthcheck verifica se cada serviço responde. A dependência faz a Web aguardar o Analyzer ficar saudável no início. O comando docker compose up com build constrói as imagens e inicia a aplicação. Dockerfile define a imagem. Compose coordena os serviços.

## 9:15–10:00 · perguntas

Responder apenas ao que o professor perguntar. Se forem cem usuários, precisamos medir primeiro o comportamento e o gargalo. Não fizemos teste de carga. Docker ajuda a reproduzir dependências e isolar processos, mas containers compartilham o kernel do host. Não são duas máquinas virtuais. Não escolhemos nem medimos uma CPU ARM específica.

## 11:30–13:00 · slide 8

Para calcular a redução, aproximamos um vírgula sessenta e três gigabyte para mil seiscentos e trinta megabytes. Subtraímos duzentos e dividimos pelo tamanho original. O resultado é aproximadamente oitenta e sete vírgula setenta e três por cento, arredondado para oitenta e oito por cento. A diferença é cerca de um vírgula quarenta e três gigabyte.

A variante slim traz menos pacotes de sistema na base. Isso explica uma imagem menor no experimento. O resultado se conecta à disciplina pelo armazenamento das imagens e pela quantidade de dados que precisa ser distribuída pela rede.

Precisamos limitar a conclusão ao que medimos. O tamanho da imagem não é o consumo de memória RAM do container. Também não medimos velocidade de execução da análise ou tempo de transferência. Para afirmar essas diferenças, seriam necessários outros testes.

Os números pertencem ao experimento original preservado. Um novo build da versão com dois serviços pode gerar outros tamanhos. Nossa conclusão é que, para aquela aplicação e aquelas imagens, a base slim reduziu bastante o espaço ocupado. Obrigado.

## Antes do ensaio

Abrir os dois Dockerfiles reais junto do slide 5 e conferir cada linha. A fala principal deve caber em três minutos. Se necessário, reduzir pausas e ler o Compose em vez de repetir detalhes. Não afirmar que os containers passaram em testes sem evidência real.
