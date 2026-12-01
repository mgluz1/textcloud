# Pedro · falas curtas

## Slide 4 · Dois containers

Separamos a aplicação em dois containers. A Web recebe o texto e mostra a página. O Analyzer faz os cálculos e devolve as métricas. No Render, eles se comunicam por HTTPS.

## Slide 5 · Dockerfiles

O Dockerfile escolhe a base Python, instala as dependências e copia o código. EXPOSE documenta a porta e CMD inicia o Gunicorn. O Compose inicia os dois serviços juntos no ambiente local.

**Ação:** Se o professor pedir detalhes, abrir os Dockerfiles do repositório e explicar cada linha.

## Slide 8 · SURPREENDA

No experimento original, a imagem normal ocupou 1,63 GB e a slim, 200 MB: cerca de 88% menos disco. Isso reduz o espaço da imagem. Esse resultado não mede uso de RAM ou velocidade da aplicação.

