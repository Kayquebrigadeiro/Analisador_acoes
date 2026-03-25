"""
graficos.py — Geração de gráficos com Matplotlib
"""

import os
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import pandas as pd
from datetime import datetime

plt.style.use("dark_background")
CORES = {
    "preco":       "#00d4ff",
    "mm20":        "#f0a500",
    "mm50":        "#ff6b6b",
    "bb_sup":      "#aaaaaa",
    "bb_inf":      "#aaaaaa",
    "volume":      "#4a9eff",
    "rsi":         "#c678dd",
    "rsi_limite":  "#555555",
}


def _formatar_eixo_x(ax):
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%b/%y"))
    ax.xaxis.set_major_locator(mdates.MonthLocator())
    plt.setp(ax.xaxis.get_majorticklabels(), rotation=30, ha="right")


def grafico_preco(df: pd.DataFrame, ticker: str, output_dir: str) -> str:
    """Gráfico de preço com médias móveis e Bandas de Bollinger."""
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(14, 8),
                                    gridspec_kw={"height_ratios": [3, 1]},
                                    sharex=True)
    fig.suptitle(f"{ticker} — Preço & Indicadores", fontsize=15, fontweight="bold")

    # Preço + MMs + Bollinger
    ax1.plot(df.index, df["Close"], color=CORES["preco"],  lw=1.8, label="Preço")
    ax1.plot(df.index, df["MM20"],  color=CORES["mm20"],   lw=1.2, linestyle="--", label="MM 20")
    ax1.plot(df.index, df["MM50"],  color=CORES["mm50"],   lw=1.2, linestyle="--", label="MM 50")
    ax1.fill_between(df.index, df["BB_superior"], df["BB_inferior"],
                     alpha=0.1, color=CORES["bb_sup"], label="Bollinger")
    ax1.set_ylabel("Preço")
    ax1.legend(loc="upper left", fontsize=8)
    ax1.grid(alpha=0.15)

    # Volume
    ax2.bar(df.index, df["Volume"], color=CORES["volume"], alpha=0.7, width=1)
    ax2.set_ylabel("Volume")
    ax2.grid(alpha=0.15)
    _formatar_eixo_x(ax2)

    plt.tight_layout()
    caminho = os.path.join(output_dir, f"{ticker}_preco_{_ts()}.png")
    plt.savefig(caminho, dpi=150, bbox_inches="tight")
    plt.close()
    return caminho


def grafico_rsi(df: pd.DataFrame, ticker: str, output_dir: str) -> str:
    """Gráfico do RSI."""
    fig, ax = plt.subplots(figsize=(14, 4))
    fig.suptitle(f"{ticker} — RSI (14)", fontsize=13, fontweight="bold")

    ax.plot(df.index, df["RSI"], color=CORES["rsi"], lw=1.5)
    ax.axhline(70, color=CORES["rsi_limite"], linestyle="--", lw=1, label="Sobrecomprado (70)")
    ax.axhline(30, color=CORES["rsi_limite"], linestyle="--", lw=1, label="Sobrevendido (30)")
    ax.fill_between(df.index, df["RSI"], 70, where=(df["RSI"] >= 70), alpha=0.2, color="#ff6b6b")
    ax.fill_between(df.index, df["RSI"], 30, where=(df["RSI"] <= 30), alpha=0.2, color="#00d4ff")
    ax.set_ylim(0, 100)
    ax.set_ylabel("RSI")
    ax.legend(fontsize=8)
    ax.grid(alpha=0.15)
    _formatar_eixo_x(ax)

    plt.tight_layout()
    caminho = os.path.join(output_dir, f"{ticker}_rsi_{_ts()}.png")
    plt.savefig(caminho, dpi=150, bbox_inches="tight")
    plt.close()
    return caminho


def grafico_comparativo(dados: dict[str, pd.DataFrame], output_dir: str) -> str:
    """Gráfico comparando retorno normalizado de múltiplos ativos."""
    fig, ax = plt.subplots(figsize=(14, 6))
    fig.suptitle("Comparativo de Retorno Normalizado", fontsize=13, fontweight="bold")

    for ticker, df in dados.items():
        normalizado = (df["Close"] / df["Close"].iloc[0]) * 100
        ax.plot(df.index, normalizado, lw=1.8, label=ticker)

    ax.axhline(100, color="#555555", linestyle="--", lw=1)
    ax.set_ylabel("Retorno base 100")
    ax.legend()
    ax.grid(alpha=0.15)
    _formatar_eixo_x(ax)

    plt.tight_layout()
    caminho = os.path.join(output_dir, f"comparativo_{_ts()}.png")
    plt.savefig(caminho, dpi=150, bbox_inches="tight")
    plt.close()
    return caminho


def _ts() -> str:
    return datetime.now().strftime("%Y%m%d_%H%M%S")
