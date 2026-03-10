# CHECKPOINT 1 – AULA 4: Sistema de Detecção e Contagem

**Nomes e RMs:**
- Caíque Walter Silva - RM550693
- Matheus José de Lima Costa - RM551157


## Parte Conceitual

**1. Por que a conversão para escala de cinza é importante?**
Trabalhar com imagens em escala de cinza reduz a complexidade computacional, pois processamos apenas um canal de intensidade ao invés de do RGB. Além disso, a maioria dos algoritmos de detecção de bordas e segmentação dependem exclusivamente dos gradientes de luminosidade.

**2. O que o histograma revela sobre a imagem?**
O histograma exibe a distribuição das intensidades dos pixels. Ele revela características globais de contraste, brilho e é fundamental para determinar a viabilidade da segmentação. 

**3. Por que aplicar morfologia antes de detectar contornos?**
A binarização costuma gerar pequenos ruídos na imagem, como pixels isolados no fundo ou falhas ("buracos") dentro dos objetos de interesse. As operações morfológicas, como abertura e fechamento, corrigem essas imperfeições, unindo áreas rompidas e eliminando os pequenos pontos. Isso garante que a detecção de contornos identifique apenas objetos sólidos e consistentes, evitando a criação de bounding boxes erradas.

**4. Em qual cenário real esse sistema poderia ser aplicado?**
Em uma esteira de produção industrial para controle de automação e qualidade. O sistema pode contabilizar o número de peças por lote passando pela câmera e, utilizando o filtro de área mínima, detectar automaticamente e excluir peças quebradas ou fora do padrão de tamanho. Isso garante agilidade na contagem e reduz o risco de erro humano no embalamento.
