# %%
import pandas as pd
import matplotlib.pyplot as plt

# %%
# lendo as metricas geradas no tratamento
partidas = pd.read_csv("../outputs/partidas_tratadas.csv", sep=";", low_memory=False)
ligas = pd.read_csv("../outputs/metricas_ligas.csv", sep=";", low_memory=False)
times = pd.read_csv("../outputs/metricas_times.csv", sep=";", low_memory=False)

ligas.head()

# %%
# top ligas por quantidade de jogos
top = ligas.sort_values("jogos", ascending=False).head(10)

plt.figure()
plt.barh(top["Division"], top["jogos"])
plt.title("Top 10 ligas com mais jogos")
plt.xlabel("Jogos")
plt.gca().invert_yaxis()
plt.show()

# %%
# ligas com maior media de gols
top = ligas[ligas["jogos"] >= 1000].sort_values("media_gols", ascending=False).head(10)

plt.figure()
plt.barh(top["Division"], top["media_gols"])
plt.title("Top 10 ligas por media de gols | min 1000 jogos")
plt.xlabel("Media de gols")
plt.gca().invert_yaxis()
plt.show()

# %%
# ligas com maior taxa de vitoria mandante
top = ligas[ligas["jogos"] >= 1000].sort_values("vit_mandante_pct", ascending=False).head(10)

plt.figure()
plt.barh(top["Division"], top["vit_mandante_pct"])
plt.title("Top 10 ligas por vitoria do mandante | min 1000 jogos")
plt.xlabel("Vitoria mandante (%)")
plt.gca().invert_yaxis()
plt.show()

# %%
# times com mais jogos no dataset
top = times.sort_values("jogos", ascending=False).head(15)

plt.figure()
plt.barh(top["Time"], top["jogos"])
plt.title("Top 15 times com mais jogos")
plt.xlabel("Jogos")
plt.gca().invert_yaxis()
plt.show()

# %%
# times com maior aproveitamento
times_rank = times[times["jogos"] >= 300].copy()
top = times_rank.sort_values("aproveitamento_pct", ascending=False).head(15)

plt.figure()
plt.barh(top["Time"], top["aproveitamento_pct"])
plt.title("Top 15 aproveitamento | min 300 jogos")
plt.xlabel("Aproveitamento (%)")
plt.gca().invert_yaxis()
plt.show()

# %%
# times com maior saldo de gols
top = times_rank.sort_values("saldo_gols", ascending=False).head(15)

plt.figure()
plt.barh(top["Time"], top["saldo_gols"])
plt.title("Top 15 saldo de gols | min 300 jogos")
plt.xlabel("Saldo de gols")
plt.gca().invert_yaxis()
plt.show()

# %%
# relacao entre Elo medio e aproveitamento
plt.figure()
plt.scatter(times_rank["elo_medio"], times_rank["aproveitamento_pct"])
plt.title("Elo medio vs aproveitamento")
plt.xlabel("Elo medio")
plt.ylabel("Aproveitamento (%)")
plt.show()

# %%
# relacao entre diferenca de Elo e margem de gols
amostra = partidas.dropna(subset=["EloDiff", "GoalMargin"]).sample(15000, random_state=42)

plt.figure()
plt.scatter(amostra["EloDiff"], amostra["GoalMargin"], alpha=0.3)
plt.title("Diferenca de Elo vs margem de gols")
plt.xlabel("HomeElo - AwayElo")
plt.ylabel("Gols mandante - gols visitante")
plt.show()

# %%
# media de gols por ano
gols_ano = partidas.groupby("Year", as_index=False)["TotalGoals"].mean()

plt.figure()
plt.plot(gols_ano["Year"], gols_ano["TotalGoals"])
plt.title("Media de gols por ano")
plt.xlabel("Ano")
plt.ylabel("Media de gols")
plt.show()

# %%
# taxa de vitoria mandante por ano
home_ano = partidas.groupby("Year", as_index=False)["HomeWin"].mean()
home_ano["HomeWin"] = home_ano["HomeWin"] * 100

plt.figure()
plt.plot(home_ano["Year"], home_ano["HomeWin"])
plt.title("Vitoria do mandante por ano")
plt.xlabel("Ano")
plt.ylabel("Vitoria mandante (%)")
plt.show()

# %%
