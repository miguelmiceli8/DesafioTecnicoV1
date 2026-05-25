# %%
import pandas as pd
from scipy import stats

# %%
# lendo a base tratada criada no script de tratamento
df = pd.read_csv("../outputs/partidas_tratadas.csv", sep=";", low_memory=False)

df.head()

# %%
# H1: mandantes fazem mais gols que visitantes?
# Como gols sao contagens, usei Mann-Whitney em vez de assumir normalidade.
gols_casa = df["FTHome"].dropna()
gols_fora = df["FTAway"].dropna()

u_stat, p_valor = stats.mannwhitneyu(gols_casa, gols_fora, alternative="two-sided")

print("H1 - Gols em casa vs gols fora")
print(f"Media gols casa: {gols_casa.mean():.2f}")
print(f"Media gols fora: {gols_fora.mean():.2f}")
print(f"Estatistica U: {u_stat:.2f}")
print(f"p-valor: {p_valor:.6f}")

# %%
# H2: favorito por Elo vence mais?
# Aqui considero favorito o time com maior Elo antes do jogo.
df_elo = df.dropna(subset=["HomeElo", "AwayElo", "FTResult"]).copy()

df_elo["FavoritoCasa"] = df_elo["HomeElo"] > df_elo["AwayElo"]
df_elo["FavoritoVenceu"] = (
    (df_elo["FavoritoCasa"] & (df_elo["FTResult"] == "H")) |
    ((~df_elo["FavoritoCasa"]) & (df_elo["FTResult"] == "A"))
)

tabela = pd.crosstab(df_elo["FavoritoCasa"], df_elo["FavoritoVenceu"])
chi2, p_valor, dof, esperado = stats.chi2_contingency(tabela)

print("H2 - Favorito por Elo vence mais?")
print(f"Taxa de vitoria do favorito: {df_elo['FavoritoVenceu'].mean():.2%}")
print(f"Qui-quadrado: {chi2:.2f}")
print(f"p-valor: {p_valor:.6f}")

tabela

# %%
# H3: a vantagem do mandante muda por periodo?
# Comparo a margem de gols do mandante entre 2000s, 2010s e 2020s.
df_periodo = df.dropna(subset=["GoalMargin", "Year"]).copy()

df_periodo["Periodo"] = pd.cut(
    df_periodo["Year"],
    bins=[1999, 2009, 2019, 2025],
    labels=["2000s", "2010s", "2020s"]
)

vantagem = df_periodo.groupby("Periodo", observed=True)["GoalMargin"].mean()
grupos = [grupo["GoalMargin"].dropna() for _, grupo in df_periodo.groupby("Periodo", observed=True)]
h_stat, p_valor = stats.kruskal(*grupos)

print("H3 - Vantagem do mandante por periodo")
print(vantagem)
print(f"Kruskal-Wallis: {h_stat:.2f}")
print(f"p-valor: {p_valor:.6f}")

# %%
