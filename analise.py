"""
analise.py — Cálculo de indicadores técnicos
"""

import pandas as pd


def calcular_medias_moveis(df: pd.DataFrame) -> pd.DataFrame:
    """Adiciona médias móveis de 20 e 50 dias."""
    df["MM20"] = df["Close"].rolling(window=20).mean()
    df["MM50"] = df["Close"].rolling(window=50).mean()
    return df


def calcular_rsi(df: pd.DataFrame, janela: int = 14) -> pd.DataFrame:
    """Calcula o RSI (Índice de Força Relativa)."""
    delta  = df["Close"].diff()
    ganho  = delta.clip(lower=0).rolling(window=janela).mean()
    perda  = (-delta.clip(upper=0)).rolling(window=janela).mean()
    rs     = ganho / perda
    df["RSI"] = 100 - (100 / (1 + rs))
    return df


def calcular_bollinger(df: pd.DataFrame, janela: int = 20) -> pd.DataFrame:
    """Calcula as Bandas de Bollinger."""
    mm = df["Close"].rolling(window=janela).mean()
    dp = df["Close"].rolling(window=janela).std()
    df["BB_superior"] = mm + (2 * dp)
    df["BB_inferior"] = mm - (2 * dp)
    return df


def gerar_resumo(df: pd.DataFrame, info: dict, ticker: str) -> dict:
    """Gera um dicionário com as principais métricas para exibir no terminal."""
    ultimo  = df["Close"].iloc[-1]
    primeiro = df["Close"].iloc[0]
    variacao = ((ultimo - primeiro) / primeiro) * 100

    resumo = {
        "ticker":      ticker,
        "nome":        info.get("nome", ticker),
        "moeda":       info.get("moeda", ""),
        "preco_atual": ultimo,
        "variacao_pct":variacao,
        "max_periodo": df["High"].max(),
        "min_periodo": df["Low"].min(),
        "volume_medio":df["Volume"].mean(),
        "rsi_atual":   df["RSI"].iloc[-1] if "RSI" in df else None,
        "max_52s":     info.get("max_52s", 0),
        "min_52s":     info.get("min_52s", 0),
        "p_l":         info.get("p_l", 0),
        "div_yield":   info.get("div_yield", 0),
    }
    return resumo


def interpretar_rsi(rsi: float) -> str:
    if rsi is None:
        return "N/A"
    if rsi < 30:
        return f"{rsi:.1f} — 🟢 Sobrevendido (possível compra)"
    elif rsi > 70:
        return f"{rsi:.1f} — 🔴 Sobrecomprado (possível venda)"
    else:
        return f"{rsi:.1f} — 🟡 Neutro"
