# Roteiro curto do TextCloud

Davi, Marcelo e Pedro apresentam. Miguel e Lucas ficam no apoio técnico. As falas não têm marcação de tempo.

## Slide 1 · Davi · Apresentação

Nosso projeto é o TextCloud, um analisador de textos feito com Python e Flask. A equipe é formada por Davi, Miguel, Marcelo, Lucas e Pedro.

## Slide 2 · Davi · Problema e solução

O TextCloud facilita a conferência de textos e trabalhos acadêmicos. Ele conta palavras, caracteres e frases, além de estimar o tempo de leitura.

## Slide 3 · Marcelo · Demonstração

Esta é a aplicação rodando no Render. Vou analisar ‘Olá, mundo! Tudo bem?’. O resultado é quatro palavras, vinte e um caracteres, duas frases e dois segundos de leitura.

**Ação:** Abrir a URL pública, digitar o exemplo e clicar em Analisar texto.

## Slide 4 · Pedro · Dois containers

Separamos a aplicação em dois containers. A Web recebe o texto e mostra a página. O Analyzer faz os cálculos e devolve as métricas. No Render, eles se comunicam por HTTPS.

## Slide 5 · Pedro · Dockerfiles

O Dockerfile escolhe a base Python, instala as dependências e copia o código. EXPOSE documenta a porta e CMD inicia o Gunicorn. O Compose inicia os dois serviços juntos no ambiente local.

**Ação:** Se o professor pedir detalhes, abrir os Dockerfiles do repositório e explicar cada linha.

## Slide 6 · Davi · Escolhas do projeto

Escolhemos Python e Flask pela simplicidade e Docker para reproduzir o ambiente. A hospedagem usa dois serviços gratuitos do Render. A aplicação não precisa de banco de dados.

## Slide 7 · Marcelo · Resultado

O código está no GitHub e a aplicação está disponível pela URL pública. Testamos os dois containers e a análise completa. Miguel e Lucas ficam no apoio técnico.

## Slide 8 · Pedro · SURPREENDA

No experimento original, a imagem normal ocupou 1,63 GB e a slim, 200 MB: cerca de 88% menos disco. Isso reduz o espaço da imagem. Esse resultado não mede uso de RAM ou velocidade da aplicação.

**Aplicação:** https://textcloud-web-mgluz1.onrender.com

**GitHub:** https://github.com/mgluz1/textcloud
