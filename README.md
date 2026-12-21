**English** | [Português (Brasil)](README.pt-BR.md)

<img src="docs/assets/banner.png" alt="Vowel recognition with a neural network. Undergraduate thesis, UEMG, C#, Encog. Desktop app that learns hand-drawn vowels. Best published validation: 70%." width="100%">

# Vowel recognition with a neural network

![License](https://img.shields.io/badge/license-MIT-green)
![.NET](https://img.shields.io/badge/.NET%20Framework-4.0-512BD4)

Undergraduate thesis project for the Computer Engineering degree at the Universidade do Estado de Minas Gerais (UEMG), Divinópolis campus. The desktop application is from 2013. It is academic work, not a production system.

The program learns to tell the vowels A, E, I, O and U apart from letters drawn with the mouse. The write-up is the article [docs/artigo.pdf](docs/artigo.pdf). The slides are [docs/apresentacao-tcc.pptx](docs/apresentacao-tcc.pptx).

## What it does

A WinForms application stores drawings, network layouts and training logs in SQL Server. Each drawing is turned into 100 numeric inputs. Encog builds a feed-forward network with a sigmoid activation and trains it until the error is under 0.001 or 20,000 epochs pass. The code can train with backpropagation or resilient propagation. The experiments reported in the article use backpropagation.

Two layouts were compared. Both have 100 inputs and 1 output. The hidden layer has 50 neurons (the mean rule) or 10 neurons (the square-root rule).

## Results reported in the article

![Validation accuracy for the two network layouts](docs/assets/validation-accuracy.png)

The letters were drawn by hand, with uneven size and small distortions. The best validation result in the article's own conclusion is the 100-10-1 network trained on 10 examples of each vowel: **49 of 50** correct on the training drawings (**99%**) and **35 of 50** on the held-out drawings (**70%**).

| Hidden layer | Examples per vowel | Training | Validation |
|---|---:|---:|---:|
| 50 | 10 | 50/50 (100%) | 23/50 (46%) |
| 50 | 20 | 100/100 (100%) | 39/100 (39%) |
| 50 | 30 | 148/150 (99%) | 100/150 (66%) |
| 10 | 10 | 49/50 (99%) | 35/50 (70%) |
| 10 | 20 | 100/100 (100%) | 44/100 (44%) |
| 10 | 30 | 146/150 (99%) | 50/150 (33%) |

The abstract says the hit rate was above 75%. The tables and the conclusion do not. The highest validation rate they report is 70%, and several runs land between 33% and 46%. Training accuracy near 100% next to those validation numbers is overfitting. With the wider hidden layer, more examples helped. With the narrower one, more examples made validation worse.

The figure is redrawn from those tables by `python tools/render_results_chart.py`. No network was retrained for this repository.

## How to read the article

[docs/artigo.pdf](docs/artigo.pdf) is 22 pages.

1. The abstract states the problem: handwriting input that forces the user into one writing style.
2. Sections 2 and 3 describe the network, the sigmoid, backpropagation, and the two ways of choosing the hidden layer.
3. Section 4 is the result tables. Use the validation rows, not the training rows.
4. Section 5 names the best run and says a larger, cleaner set of drawings would be the next experiment.
5. Section 6 lists what was left out: the rest of the alphabet, other training algorithms, and whole words.

There is no separate monograph PDF in this repository. The program that produced the tables is the C# project under `Monografia/`.

## Run the program

The project targets .NET Framework 4 and SQL Server. It was not rebuilt for this cleanup.

1. Create an empty database named `Monografia`.
2. Run [Monografia/Executor/Modelo/MonografiaModelo.edmx.sql](Monografia/Executor/Modelo/MonografiaModelo.edmx.sql). The script expects that database to exist.
3. In [Monografia/Executor/App.config](Monografia/Executor/App.config), replace `YOUR_SQL_USER` and `YOUR_SQL_PASSWORD` with a local SQL login. Do not commit the filled-in file.
4. Open `Monografia/Monografia.sln` in Visual Studio and start the `Executor` project.
5. Draw vowels, store them as training or validation examples, train a layout, and ask the validation screen to classify a new drawing.

The database backup that used to sit in this repository has been removed. The schema script above is what the project can recreate.

## Layout

```
Monografia/Executor     WinForms application, Encog training, Entity Framework model
docs/artigo.pdf         Article
docs/apresentacao-tcc.pptx  Slides
docs/assets             Chart of the published validation rates
tools                   Regenerates that chart
```

## License

The application code is [MIT](LICENSE) © 2013 Sóstenes Gonçalves de Souza. The article and the slides are the academic record of the same project.
