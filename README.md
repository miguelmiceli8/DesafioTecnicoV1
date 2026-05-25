# Club Football Match Data Analise

# Analise de Dados de Futebol de Clubes (2000-2025)

Projeto de analise exploratoria e construcao de metricas de partidas de futebol de clubes, usando Python, Pandas, NumPy e Matplotlib.

O objetivo principal foi transformar os dados brutos em bases analiticas simples, criar metricas por liga e por time, e produzir visualizacoes capazes de responder perguntas sobre gols, vantagem de casa, Elo e desempenho.

Escolhi essa base porque ela tem volume grande, variaveis categoricas, numericas e temporais, alem de permitir perguntas estatisticas simples e interessantes sobre futebol.

---

## Objetivos do projeto

* Entender a estrutura dos dados de partidas e ratings Elo
* Criar uma base tratada de partidas
* Gerar metricas consolidadas por liga
* Gerar metricas consolidadas por time
* Avaliar vantagem de jogar em casa
* Relacionar rating Elo com desempenho
* Testar hipoteses com metodos estatisticos simples
* Produzir graficos simples para storytelling com dados

---

## Qualidade dos dados

No tratamento foram checados:

* valores nulos por coluna
* duplicatas completas
* datas invalidas
* placares negativos

Os nulos foram salvos em `outputs/qualidade_nulos.csv`. Como varias colunas de estatisticas e odds parecem depender da disponibilidade historica dos dados, os nulos nao foram preenchidos automaticamente.

---

## Principais metricas desenvolvidas

### Partidas

* Total de gols
* Margem de gols
* Diferenca de Elo entre mandante e visitante
* Ano da partida
* Flags de resultado: vitoria mandante, empate e vitoria visitante

### Ligas

* Jogos totais
* Gols em casa
* Gols fora
* Media de gols
* Media de gols do mandante
* Media de gols do visitante
* Percentual de vitorias do mandante
* Percentual de empates
* Percentual de vitorias do visitante
* Elo medio

### Times

* Jogos totais
* Gols pro
* Gols contra
* Vitorias
* Empates
* Derrotas
* Saldo de gols
* Gols por jogo
* Aproveitamento
* Elo medio

---

## Hipoteses testadas

* H1: mandantes fazem mais gols que visitantes
* H2: o favorito por Elo vence mais
* H3: a vantagem do mandante muda entre 2000s, 2010s e 2020s

Os testes estao em `analises/analisesEstatisticas.py`.

---

## Visualizacoes produzidas

* Top 10 ligas com mais jogos
* Top 10 ligas por media de gols
* Top 10 ligas por vitoria do mandante
* Top 15 times com mais jogos
* Top 15 times por aproveitamento
* Top 15 times por saldo de gols
* Scatter plot: Elo medio vs aproveitamento
* Scatter plot: diferenca de Elo vs margem de gols
* Linha temporal: media de gols por ano
* Linha temporal: vitoria do mandante por ano

---

## Estrutura do projeto

```text
desafio-pratico/
+-- data/
|   +-- Matches.csv
|   +-- EloRatings.csv
+-- tratamento/
|   +-- tratamentoPartidas.py
|   +-- tratamentoPartidas.ipynb
+-- graficos/
|   +-- graficosPartidas.py
|   +-- graficosPartidas.ipynb
+-- analises/
|   +-- analisesEstatisticas.py
|   +-- analisesEstatisticas.ipynb
+-- notebooks/
|   +-- notebooks de apoio da EDA
+-- outputs/
|   +-- partidas_tratadas.csv
|   +-- metricas_ligas.csv
|   +-- metricas_times.csv
|   +-- qualidade_nulos.csv
+-- src/
|   +-- utils.py
+-- requirements.txt
+-- README.md
```

---

## Como rodar

Instale as dependencias:

```bash
pip install -r requirements.txt
```

Rode primeiro o tratamento:

```bash
cd tratamento
python tratamentoPartidas.py
```

Depois rode os graficos:

```bash
cd ../graficos
python graficosPartidas.py
```

Para rodar os testes estatisticos:

```bash
cd ../analises
python analisesEstatisticas.py
```

Tambem e possivel abrir os arquivos `.ipynb` no Jupyter e executar celula por celula.

---

## Principais resultados

* A base tem 230.557 jogos, 38 ligas e mais de 1.200 times.
* Mandantes fazem mais gols em media que visitantes.
* Mandantes vencem mais jogos que visitantes.
* O Elo tem relacao com desempenho, mas nao explica tudo sozinho.
* A cobertura das ligas nao e igual, entao algumas conclusoes precisam ser lidas com cuidado.

---

## Limitacoes

* O dataset nao traz contexto de escalacao, lesoes, clima ou importancia da partida.
* Algumas colunas de estatisticas e odds possuem muitos nulos.
* Comparar ligas diretamente pode ser injusto por causa da diferenca de volume e nivel competitivo.

---

## Fonte dos dados

Dataset: [Club Football Match Data (2000-2025) - Kaggle](https://www.kaggle.com/datasets/adamgbor/club-football-match-data-2000-2025/data)

---

Projeto desenvolvido como pratica de analise de dados esportivos e construcao de portfolio para dados.
