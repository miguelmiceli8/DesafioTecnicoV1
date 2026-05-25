"""Funcoes auxiliares usadas nos notebooks da analise exploratoria."""

from __future__ import annotations

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats


def load_data(path: str) -> pd.DataFrame:
    """Carrega um CSV e converte colunas de data conhecidas para datetime."""
    df = pd.read_csv(path, low_memory=False)

    for coluna in df.columns:
        if "date" in coluna.lower():
            df[coluna] = pd.to_datetime(df[coluna], errors="coerce")

    return df


def describe_nulls(df: pd.DataFrame) -> pd.DataFrame:
    """Retorna quantidade e percentual de nulos por coluna."""
    total_nulos = df.isna().sum()
    percentual_nulos = (total_nulos / len(df) * 100).round(2)

    tabela = (
        pd.DataFrame(
            {
                "nulos": total_nulos,
                "percentual": percentual_nulos,
            }
        )
        .query("nulos > 0")
        .sort_values("percentual", ascending=False)
    )

    return tabela


def plot_bar(df: pd.DataFrame, col: str, title: str):
    """Cria um grafico de barras padronizado para frequencias de uma coluna."""
    contagem = df[col].value_counts().reset_index()
    contagem.columns = [col, "quantidade"]

    fig, ax = plt.subplots(figsize=(10, 5))
    sns.barplot(data=contagem, x=col, y="quantidade", ax=ax, color="#4C78A8")
    ax.set_title(title)
    ax.set_xlabel(col)
    ax.set_ylabel("Quantidade")
    ax.tick_params(axis="x", rotation=45)
    plt.tight_layout()

    return ax


def run_mannwhitney(a, b, label: str):
    """Roda Mann-Whitney U e imprime um resumo simples do resultado."""
    serie_a = pd.Series(a).dropna()
    serie_b = pd.Series(b).dropna()
    estatistica, p_valor = stats.mannwhitneyu(serie_a, serie_b, alternative="two-sided")

    print(f"Teste Mann-Whitney U - {label}")
    print(f"Estatistica U: {estatistica:,.2f}")
    print(f"p-valor: {p_valor:.6f}")
    print(f"Mediana grupo A: {serie_a.median():.3f}")
    print(f"Mediana grupo B: {serie_b.median():.3f}")

    return estatistica, p_valor
