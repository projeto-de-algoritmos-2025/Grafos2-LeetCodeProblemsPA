# Grafos2 Leetcode Problemas

**Número da Lista**: 2  
**Conteúdo da Disciplina**: Grafos 2

## Alunos
| Matrícula    | Aluno                        |
| ------------ | --------------------------- |
| 21/1031600   | ARTHUR AUGUSTO REZENDE DA PAIXÃO |
| 21/1041221   | LUAN MATEUS CESAR DUARTE    |


## Sobre

Neste trabalho, foram escolhidos resolver alguns problemas da plataforma LeetCode, relacionado ao conteúdo de Grafos 2. O objetivo é aplicar os conceitos aprendidos em sala para resolver problemas práticos de grafos, utilizando algoritmos eficientes para análise e manipulação de estruturas de grafos.

## Resumo do Exercício 1

### Exercício 1192: Critical Connections in a Network (Difícil)

Neste exercício, você recebe uma rede de servidores conectados por conexões bidirecionais. Uma conexão é considerada crítica se, ao removê-la, alguns servidores deixam de se comunicar. A solução implementada identifica todas as conexões críticas utilizando algoritmos de grafos.

![Solução Exercício 1192](Imagens/Exercicio1192-Solucao.png)

## Resumo do Exercício 2

### Exercício 1584: Min Cost to Connect All Points (Médio)

Neste exercício, você recebe um conjunto de pontos em um plano 2D e deve conectar todos os pontos com o menor custo total. O custo para conectar dois pontos é dado pela distância de Manhattan entre eles. A solução implementada utiliza uma abordagem de Prim para encontrar a árvore geradora mínima (MST) e conectar todos os pontos com o menor custo possível.

![Solução Exercício 1584](Imagens/Exercicio1584-Solucao.png)

## Resumo do Exercício 3

### Exercício 329: Longest Increasing Path in a Matrix (Difícil)

Neste exercício, você recebe uma matriz m x n e precisa retornar qual é o tamanho do maior caminho crescente possível. A solução implementada enxerga a matriz como um grafo, similar ao flood fill, e utiliza uma abordagem similar ao algorimto de dijkstra, adiciona-se todos as celulas em um min-heap, extrai a célula com o menor valor \(para garantir que o caminho será crescente\), escolhe um nó vizinho que tenha um valor maior que ele e armazena o tamanho do caminho encontrado, por fim escolhe o maior caminho encontrado.

![Solução Exercício 329](Imagens/Exercicio329-Solucao.png)


## Vídeo de Apresentação
[Assista ao vídeo no YouTube]()
[Assistao ao vídeo no Sharepoint](https://unbbr-my.sharepoint.com/:v:/g/personal/211031600_aluno_unb_br/Eea5UyEcGFtOgK-tOhBmcvMBh2k2qGSIKPvLfKaLHk8llQ?e=ug04Cr&nav=eyJyZWZlcnJhbEluZm8iOnsicmVmZXJyYWxBcHAiOiJTdHJlYW1XZWJBcHAiLCJyZWZlcnJhbFZpZXciOiJTaGFyZURpYWxvZy1MaW5rIiwicmVmZXJyYWxBcHBQbGF0Zm9ybSI6IldlYiIsInJlZmVycmFsTW9kZSI6InZpZXcifX0%3D)

## Linguagens Utilizadas
Python
