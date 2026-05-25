# %%
import pandas as pd
import numpy as np

# %%
# lendo as bases principais
df_partidas = pd.read_csv("../data/Matches.csv", low_memory=False)
df_elo = pd.read_csv("../data/EloRatings.csv", low_memory=False)

df_partidas.head()

# %%
# olhando estrutura geral
df_partidas.info()

# %%
# convertendo datas
df_partidas["MatchDate"] = pd.to_datetime(df_partidas["MatchDate"], errors="coerce")
df_elo["date"] = pd.to_datetime(df_elo["date"], errors="coerce")

# %%
# removendo duplicatas completas, se tiver
df_partidas = df_partidas.drop_duplicates()
df_elo = df_elo.drop_duplicates()

# %%
# checando nulos por coluna
nulos_partidas = df_partidas.isna().sum().reset_index()
nulos_partidas.columns = ["coluna", "nulos"]
nulos_partidas["percentual"] = nulos_partidas["nulos"] / len(df_partidas) * 100
nulos_partidas = nulos_partidas.sort_values("percentual", ascending=False)

nulos_partidas.head(15)

# %%
# checando inconsistencias simples
placares_negativos = (
    (df_partidas["FTHome"].dropna() < 0).sum() +
    (df_partidas["FTAway"].dropna() < 0).sum()
)

datas_invalidas = df_partidas["MatchDate"].isna().sum()

print(f"Placares negativos: {placares_negativos}")
print(f"Datas invalidas: {datas_invalidas}")

# %%
# criando colunas simples para analise
df_partidas["TotalGoals"] = df_partidas["FTHome"] + df_partidas["FTAway"]
df_partidas["GoalMargin"] = df_partidas["FTHome"] - df_partidas["FTAway"]
df_partidas["EloDiff"] = df_partidas["HomeElo"] - df_partidas["AwayElo"]
df_partidas["Year"] = df_partidas["MatchDate"].dt.year

# %%
# flags de resultado
df_partidas["HomeWin"] = (df_partidas["FTResult"] == "H").astype(int)
df_partidas["Draw"] = (df_partidas["FTResult"] == "D").astype(int)
df_partidas["AwayWin"] = (df_partidas["FTResult"] == "A").astype(int)

# %%
# metricas por liga
metricas_ligas = df_partidas.groupby("Division", as_index=False).agg(
    jogos=("Division", "count"),
    gols_casa=("FTHome", "sum"),
    gols_fora=("FTAway", "sum"),
    gols_totais=("TotalGoals", "sum"),
    media_gols=("TotalGoals", "mean"),
    media_gols_casa=("FTHome", "mean"),
    media_gols_fora=("FTAway", "mean"),
    vit_mandante_pct=("HomeWin", "mean"),
    empate_pct=("Draw", "mean"),
    vit_visitante_pct=("AwayWin", "mean"),
    elo_medio_casa=("HomeElo", "mean"),
    elo_medio_fora=("AwayElo", "mean"),
    dif_elo_media=("EloDiff", "mean")
)

# %%
# ajustando percentuais para ficar mais facil de ler
metricas_ligas["vit_mandante_pct"] = metricas_ligas["vit_mandante_pct"] * 100
metricas_ligas["empate_pct"] = metricas_ligas["empate_pct"] * 100
metricas_ligas["vit_visitante_pct"] = metricas_ligas["vit_visitante_pct"] * 100

# %%
# base dos times como mandante
times_casa = df_partidas[[
    "HomeTeam", "Division", "FTHome", "FTAway", "HomeElo", "FTResult"
]].copy()

times_casa.columns = ["Time", "Liga", "GolsPro", "GolsContra", "Elo", "Resultado"]
times_casa["Jogos"] = 1
times_casa["Vitorias"] = (times_casa["Resultado"] == "H").astype(int)
times_casa["Empates"] = (times_casa["Resultado"] == "D").astype(int)
times_casa["Derrotas"] = (times_casa["Resultado"] == "A").astype(int)

# %%
# base dos times como visitante
times_fora = df_partidas[[
    "AwayTeam", "Division", "FTAway", "FTHome", "AwayElo", "FTResult"
]].copy()

times_fora.columns = ["Time", "Liga", "GolsPro", "GolsContra", "Elo", "Resultado"]
times_fora["Jogos"] = 1
times_fora["Vitorias"] = (times_fora["Resultado"] == "A").astype(int)
times_fora["Empates"] = (times_fora["Resultado"] == "D").astype(int)
times_fora["Derrotas"] = (times_fora["Resultado"] == "H").astype(int)

# %%
# juntando mandante e visitante para gerar metricas por time
times = pd.concat([times_casa, times_fora], ignore_index=True)

metricas_times = times.groupby("Time", as_index=False).agg(
    jogos=("Jogos", "sum"),
    gols_pro=("GolsPro", "sum"),
    gols_contra=("GolsContra", "sum"),
    vitorias=("Vitorias", "sum"),
    empates=("Empates", "sum"),
    derrotas=("Derrotas", "sum"),
    elo_medio=("Elo", "mean")
)

# %%
# metricas simples por jogo
metricas_times["saldo_gols"] = metricas_times["gols_pro"] - metricas_times["gols_contra"]
metricas_times["gols_pro_jogo"] = metricas_times["gols_pro"] / metricas_times["jogos"]
metricas_times["gols_contra_jogo"] = metricas_times["gols_contra"] / metricas_times["jogos"]
metricas_times["aproveitamento_pct"] = (
    (metricas_times["vitorias"] * 3 + metricas_times["empates"]) /
    (metricas_times["jogos"] * 3) * 100
)

# %%
# ordenando para olhar os maiores volumes
metricas_ligas = metricas_ligas.sort_values("jogos", ascending=False)
metricas_times = metricas_times.sort_values("jogos", ascending=False)

# %%
metricas_ligas.head(10)

# %%
metricas_times.head(10)

# %%
# salvando bases tratadas
df_partidas.to_csv("../outputs/partidas_tratadas.csv", sep=";", index=False)
metricas_ligas.to_csv("../outputs/metricas_ligas.csv", sep=";", index=False)
metricas_times.to_csv("../outputs/metricas_times.csv", sep=";", index=False)
nulos_partidas.to_csv("../outputs/qualidade_nulos.csv", sep=";", index=False)

# %%
