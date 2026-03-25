"""
config.py — Configurações do Analisador de Ações
"""

# Período de histórico disponível para consulta
PERIODOS = {
    "1": ("1 mês",   "1mo"),
    "2": ("3 meses", "3mo"),
    "3": ("6 meses", "6mo"),
    "4": ("1 ano",   "1y"),
    "5": ("2 anos",  "2y"),
    "6": ("5 anos",  "5y"),
}

# Ações sugeridas por categoria
ACOES_SUGERIDAS = {
    "Brasileiras (B3)": ["PETR4.SA", "VALE3.SA", "ITUB4.SA", "BBDC4.SA", "WEGE3.SA"],
    "Americanas":       ["AAPL", "MSFT", "GOOGL", "AMZN", "NVDA"],
    "FIIs":             ["MXRF11.SA", "HGLG11.SA", "XPML11.SA"],
}

# Pasta de saída
OUTPUT_DIR = "output"
