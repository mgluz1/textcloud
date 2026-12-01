# SURPREENDA — normal e slim

Dados e print fornecidos nos slides originais, preservados sem nova medição nesta revisão.

| Imagem original | Disk usage | Content size |
|---|---:|---:|
| textcloud:normal | 1,63 GB | 418 MB |
| textcloud:slim | 200 MB | 48,8 MB |

Com unidades decimais, `(1630 - 200) / 1630 × 100 = 87,73%`, arredondado para **88%**, com diferença de aproximadamente **1,43 GB**. Content size cai aproximadamente **88,33%**. Não confundir as duas colunas.

![Print original do terminal](prints/surpreenda-original.png)

IDs originais no print: normal `e10d81854985` e slim `16ca88f742c7`. A conclusão se limita ao espaço ocupado pelas imagens observadas. Não prova menor RAM ou execução mais rápida. A variante slim contém menos pacotes de sistema na base.

Ligação com a disciplina: armazenamento e distribuição de imagens pela rede. Os dois containers são o EXTRA-EXTRA obrigatório, não o SURPREENDA.

Para repetir na versão atual, na mesma máquina e arquitetura:

```bash
docker build --build-arg PYTHON_IMAGE=python:3.12 -t textcloud:normal .
docker build --build-arg PYTHON_IMAGE=python:3.12-slim -t textcloud:slim .
docker image ls textcloud
```

O código atual separa Web e Analyzer. Os tamanhos podem ser diferentes dos originais, e tags de base podem mudar. Registre novos valores separadamente, com data e print. Não apresente o experimento original como medição dos containers novos.
