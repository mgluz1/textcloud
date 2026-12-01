# Lucas — apoio ao Docker, sem fala obrigatória

## Antes da apresentação

1. Revisar app.py, analyzer_api.py e analyzer.py para dominar o percurso do texto.
2. Revisar os dois Dockerfiles e o docker-compose.yml.
3. Executar docker compose up --build em ambiente Docker funcional.
4. Confirmar os dois serviços com docker compose ps e analisar o exemplo pela Web.
5. Guardar print real dos dois containers e os logs da chamada ao Analyzer.
6. Conferir o print original do SURPREENDA e seus valores. Não substituir por números de um build novo sem atualizar a identificação do experimento.

## Durante a apresentação

Deixar Dockerfiles, Compose e logs preparados para Pedro mostrar. Ajudar em perguntas técnicas se ele solicitar, sem acrescentar uma fala obrigatória. Acompanhar o slide 8 e verificar que o grupo distingue disk usage de content size.

## Explicação curta para eventual pergunta

“O Dockerfile constrói uma imagem e define o comando do serviço. O Compose declara os dois serviços, cria a rede e passa à Web o endereço http://analyzer:8001. A Web espera o healthcheck do Analyzer antes de iniciar.”

“A porta 8000 é publicada no computador. A 8001 é acessível na rede dos containers e não foi publicada no host. A nuvem preparada usa os mesmos serviços, mas o Render executa cada Dockerfile separadamente.”

## Limite da evidência atual

Nesta revisão, a configuração do Compose foi validada e o HTTP foi testado em dois processos Gunicorn. O daemon Docker foi bloqueado pelo ambiente. Não dizer que dois containers foram executados até obter o teste real ou uma execução aprovada do workflow.
