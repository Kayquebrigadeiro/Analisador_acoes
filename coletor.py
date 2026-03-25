"""
coletor.py — Coleta dados da bolsa via yfinance
"""

import yfinance as yf
import pandas as pd
import logging

log = logging.getLogger(__name__)


def buscar_historico(ticker: str, periodo: str) -> pd.DataFrame | None:
    """Baixa o histórico de preços de uma ação."""
    try:
        log.info(f"Buscando dados de {ticker} ({periodo})...")
        acao = yf.Ticker(ticker)
        df = acao.history(period=periodo)

        if df.empty:
            log.error(f"Nenhum dado encontrado para '{ticker}'. Verifique o ticker.")
            return None

        df.index = pd.to_datetime(df.index)
        log.info(f"{len(df)} registros coletados para {ticker}.")
        return df

    except Exception as e:
        log.error(f"Erro ao buscar dados de {ticker}: {e}")
        return None


def buscar_info(ticker: str) -> dict:
    """Retorna informações gerais da empresa/ativo."""
    try:
        acao = yf.Ticker(ticker)
        info = acao.info
        return {
            "nome":       info.get("longName", ticker),
            "setor":      info.get("sector", "N/A"),
            "moeda":      info.get("currency", "N/A"),
            "preco_atual":info.get("currentPrice") or info.get("regularMarketPrice", 0),
            "max_52s":    info.get("fiftyTwoWeekHigh", 0),
            "min_52s":    info.get("fiftyTwoWeekLow", 0),
            "p_l":        info.get("trailingPE", 0),
            "div_yield":  info.get("dividendYield", 0),
        }
    except Exception as e:
        log.warning(f"Não foi possível buscar informações extras: {e}")
        return {}
