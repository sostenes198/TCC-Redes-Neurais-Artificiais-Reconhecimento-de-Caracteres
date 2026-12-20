**Português (Brasil)** | [English](README.md)

<img src="docs/assets/banner.pt-BR.png" alt="Reconhecimento de vogais, 2013. Rede neural de desktop para vogais desenhadas à mão. Melhor validação: 70%." width="100%">

# Reconhecimento de vogais com rede neural

![License](https://img.shields.io/badge/license-MIT-green)
![.NET](https://img.shields.io/badge/.NET%20Framework-4.0-512BD4)

Trabalho de conclusão do curso de Engenharia da Computação da Universidade do Estado de Minas Gerais (UEMG), campus Divinópolis. O aplicativo de desktop é de 2013. É trabalho acadêmico, não um sistema de produção.

O programa aprende a separar as vogais A, E, I, O e U desenhadas com o mouse. O texto é o artigo [docs/artigo.pdf](docs/artigo.pdf). Os slides estão em [docs/apresentacao-tcc.pptx](docs/apresentacao-tcc.pptx).

## O que faz

Um aplicativo WinForms guarda os desenhos, as configurações da rede e o log de treino no SQL Server. Cada desenho vira 100 entradas numéricas. O Encog monta uma rede feed-forward com sigmoide e treina até o erro ficar abaixo de 0,001 ou até passar de 20.000 épocas. O código treina com backpropagation ou resilient propagation. Os experimentos do artigo usam backpropagation.

Duas arquiteturas foram comparadas. As duas têm 100 entradas e 1 saída. A camada oculta tem 50 neurônios (regra da média) ou 10 (regra da raiz quadrada).

## Resultados publicados no artigo

![Taxa de acerto na validação das duas arquiteturas](docs/assets/validation-accuracy.png)

As letras foram desenhadas à mão, com tamanho irregular e pequenas deformações. O melhor resultado de validação na conclusão do próprio artigo é a rede 100-10-1 treinada com 10 exemplos de cada vogal: **49 de 50** acertos nos desenhos de treino (**99%**) e **35 de 50** nos desenhos separados (**70%**).

| Camada oculta | Exemplos por vogal | Treino | Validação |
|---|---:|---:|---:|
| 50 | 10 | 50/50 (100%) | 23/50 (46%) |
| 50 | 20 | 100/100 (100%) | 39/100 (39%) |
| 50 | 30 | 148/150 (99%) | 100/150 (66%) |
| 10 | 10 | 49/50 (99%) | 35/50 (70%) |
| 10 | 20 | 100/100 (100%) | 44/100 (44%) |
| 10 | 30 | 146/150 (99%) | 50/150 (33%) |

O resumo diz que a taxa de acerto ficou acima de 75%. As tabelas e a conclusão não dizem isso. A maior taxa de validação que elas registram é 70%, e várias rodadas ficam entre 33% e 46%. Acerto de treino perto de 100% ao lado desses números de validação é overfitting. Na camada oculta maior, mais exemplos ajudaram. Na menor, mais exemplos pioraram a validação.

A figura foi redesenhada a partir dessas tabelas por `python tools/render_results_chart.py`. Nenhuma rede foi retreinada para este repositório.

## Como ler o artigo

[docs/artigo.pdf](docs/artigo.pdf) tem 22 páginas.

1. O resumo coloca o problema: entrada por escrita que obriga o usuário a um estilo só.
2. As seções 2 e 3 descrevem a rede, a sigmoide, o backpropagation e as duas formas de escolher a camada oculta.
3. A seção 4 traz as tabelas. Vale a linha de validação, não a de treino.
4. A seção 5 aponta a melhor rodada e diz que o passo seguinte seria um conjunto maior e mais limpo de desenhos.
5. A seção 6 lista o que ficou de fora: o resto do alfabeto, outros algoritmos de treino e palavras inteiras.

Não há um PDF separado da monografia neste repositório. O programa que gerou as tabelas é o projeto C# em `Monografia/`.

## Como rodar

O projeto aponta para .NET Framework 4 e SQL Server. Ele não foi recompilado nesta limpeza.

1. Crie um banco vazio chamado `Monografia`.
2. Rode [Monografia/Executor/Modelo/MonografiaModelo.edmx.sql](Monografia/Executor/Modelo/MonografiaModelo.edmx.sql). O script espera que esse banco já exista.
3. Em [Monografia/Executor/App.config](Monografia/Executor/App.config), troque `YOUR_SQL_USER` e `YOUR_SQL_PASSWORD` por um login local do SQL. Não faça commit do arquivo preenchido.
4. Abra `Monografia/Monografia.sln` no Visual Studio e inicie o projeto `Executor`.
5. Desenhe vogais, grave como exemplo de treino ou de validação, treine uma arquitetura e peça à tela de validação para classificar um desenho novo.

O backup do banco que ficava neste repositório foi removido. O script de schema acima é o que o projeto consegue recriar.

## Organização

```
Monografia/Executor     Aplicativo WinForms, treino com Encog, modelo do Entity Framework
docs/artigo.pdf         Artigo
docs/apresentacao-tcc.pptx  Slides
docs/assets             Gráfico das taxas de validação publicadas
tools                   Regenera esse gráfico
```

## Licença

O código do aplicativo é [MIT](LICENSE) © 2013 Sóstenes Gonçalves de Souza. O artigo e os slides são o registro acadêmico do mesmo trabalho.
