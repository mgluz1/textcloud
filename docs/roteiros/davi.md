# Davi — abertura e justificativas

## 0:00–2:00 · slides 1 e 2

Bom dia. Nosso projeto é o TextCloud, uma aplicação de análise de textos. A equipe é formada por Davi, Miguel, Marcelo, Lucas e Pedro. Miguel e Lucas trabalharam na implementação e nos apoiam na parte técnica. Eu, Marcelo e Pedro vamos apresentar a aplicação e explicar as escolhas do projeto.

O problema aparece quando precisamos conferir o tamanho de uma redação, de um resumo ou de um trabalho acadêmico. Contar palavras e caracteres manualmente dá trabalho e facilita erros. Nossa solução permite colar o texto e obter quatro informações em uma única tela.

A primeira é a quantidade de palavras. A segunda é o total de caracteres, incluindo espaços. A terceira é uma estimativa da quantidade de frases, usando sinais de pontuação. A quarta é o tempo estimado de leitura, considerando duzentas palavras por minuto.

Por exemplo, um professor pode estabelecer um limite de palavras para um resumo. O estudante cola o conteúdo e verifica a contagem antes de entregar. Também consegue ter uma noção de quanto tempo a leitura levará.

O objetivo foi manter a aplicação simples. Ela não exige cadastro e não precisa guardar os textos em um banco. As contagens de frases e o tempo de leitura são estimativas, não uma avaliação da qualidade do texto.

Agora o Marcelo vai demonstrar o funcionamento no navegador.

## 8:00–9:15 · slides 6 e 7

Escolhemos Python porque já atende às contagens e permite uma implementação pequena. Flask organiza as rotas e o formulário. Gunicorn serve a aplicação dentro dos containers. Docker empacota as dependências e o comando de inicialização para facilitar a reprodução do ambiente.

A hospedagem preparada usa dois serviços gratuitos no Render. O provedor gerencia a execução dos containers e o HTTPS. O plano gratuito tem suspensão por inatividade e cotas compartilhadas. Por isso, antes da demonstração, precisamos abrir os dois serviços e testar uma análise completa.

Em termos da disciplina, a CPU faz as contagens, a memória mantém os dados temporários e a rede leva o texto e os resultados de um serviço para o outro. O grupo não escolheu uma máquina física específica e não mediu consumo de CPU ou RAM. Só devemos informar recursos que o painel confirmar.

Com isso, o TextCloud reúne uma aplicação simples, o empacotamento em Docker e a separação em dois serviços. Podemos responder às perguntas.

## Atenção antes de apresentar

No dia, descreva a hospedagem como realizada somente após testar a URL pública. Se ainda estiver pendente, não diga que a aplicação está na nuvem. O roteiro reserva 45 segundos de perguntas até 10:00. Ensaiar em voz alta para ajustar o ritmo.
