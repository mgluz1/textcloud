# Marcelo — demonstração e SURPREENDA

## 2:00–5:00 · slide 3 e navegador

### 2:00–2:30 · abrir a URL pública

Esta é a aplicação acessada pela URL pública da Web. O endereço do navegador precisa mostrar o serviço da nuvem. Na esquerda, temos o campo para o texto. Na direita, aparecem os resultados da análise.

Ação: abrir a URL real previamente testada. Não usar localhost como demonstração da nuvem.

### 2:30–3:30 · análise conhecida

Vou digitar: “Olá, mundo! Tudo bem?”. Ao clicar em Analisar texto, a Web envia o conteúdo ao Analyzer e apresenta a resposta. Temos quatro palavras, vinte e um caracteres, duas frases e dois segundos estimados de leitura.

Ação: digitar exatamente o exemplo, clicar e apontar os quatro valores. Explicar que espaços e pontuação entram na contagem de caracteres.

### 3:30–4:25 · segunda análise

Agora vou acrescentar uma frase para mostrar que os resultados mudam conforme a entrada. O cálculo acontece no servidor Analyzer e a Web monta a página com as métricas recebidas.

Ação: acrescentar “Este é o TextCloud.”, clicar e ler os valores que realmente aparecerem. Não antecipar números sem conferir.

### 4:25–5:00 · limites e transição

A aplicação aceita até vinte mil caracteres. Ela conta os elementos do texto, mas não corrige gramática ou interpreta o conteúdo. O tempo de leitura depende de uma velocidade média e a quantidade de frases usa pontuação. Agora o Pedro vai mostrar como os dois containers se comunicam.

## 10:00–11:30 · slide 8

Nosso SURPREENDA compara o tamanho de imagens Docker com duas bases Python. Mantivemos a aplicação original do experimento e trocamos a base convencional pela variante slim. O objetivo foi observar a diferença no armazenamento da imagem.

O print original mostra a imagem normal com um vírgula sessenta e três gigabyte de disk usage e quatrocentos e dezoito megabytes de content size. Na slim, aparecem duzentos megabytes de disk usage e quarenta e oito vírgula oito megabytes de content size.

São duas colunas diferentes do comando. Vamos usar disk usage para explicar a redução que aparece no título do slide. O print e esses valores vieram do experimento já realizado pelo grupo e foram preservados.

A comparação é um experimento adicional sobre as bases das imagens. Os dois containers são uma exigência do EXTRA-EXTRA e não representam o SURPREENDA. Também não devemos apresentar esses números como novos builds da arquitetura dividida em Web e Analyzer.

O Pedro vai explicar o cálculo e o que podemos concluir a partir dele.

## Preparação

Miguel deve testar as duas URLs antes de começar. Se o serviço estiver acordando, aguarde e tente novamente dentro do tempo disponível. O print local é apoio visual e não comprova execução na nuvem. Ensaiar as ações do navegador, que ocupam parte dos três minutos da demo.
