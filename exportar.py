"""
exportar.py — Exporta dados em Excel, CSV e JSON
"""

import os
import json
import logging
import pandas as pd
from datetime import datetime

log = logging.getLogger(__name__)


def exportar(df: pd.DataFrame, ticker: str, output_dir: str) -> None:
    """Salva o DataFrame nos três formatos com timestamp."""
    os.makedirs(output_dir, exist_ok=True)
    ts   = datetime.now().strftime("%Y%m%d_%H%M%S")
    base = os.path.join(output_dir, f"{ticker}_{ts}")

    # Resetar índice para incluir a data como coluna
    df_export = df.reset_index()
    df_export["Date"] = df_export["Date"].astype(str)

    # Excel
    try:
        caminho_xlsx = base + ".xlsx"
        with pd.ExcelWriter(caminho_xlsx, engine="openpyxl") as writer:
            df_export.to_excel(writer, index=False, sheet_name=ticker)
            ws = writer.sheets[ticker]
            for col in ws.columns:
                max_len = max(len(str(c.value or "")) for c in col) + 2
                ws.column_dimensions[col[0].column_letter].width = min(max_len, 30)
        log.info(f"Excel → {caminho_xlsx}")
    except Exception as e:
        log.error(f"Erro ao salvar Excel: {e}")

    # CSV
    try:
        caminho_csv = base + ".csv"
        df_export.to_csv(caminho_csv, index=False, encoding="utf-8-sig")
        log.info(f"CSV   → {caminho_csv}")
    except Exception as e:
        log.error(f"Erro ao salvar CSV: {e}")

    # JSON
    try:
        caminho_json = base + ".json"
        with open(caminho_json, "w", encoding="utf-8") as f:
            json.dump(df_export.to_dict(orient="records"), f, ensure_ascii=False, indent=2)
        log.info(f"JSON  → {caminho_json}")
    except Exception as e:
        log.error(f"Erro ao salvar JSON: {e}")
