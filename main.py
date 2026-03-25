"""
main.py — Analisador de Ações
==============================
Uso: python main.py
"""

import os
import logging
from config  import PERIODOS, ACOES_SUGERIDAS, OUTPUT_DIR
from coletor import buscar_historico, buscar_info
from analise import calcular_medias_moveis, calcular_rsi, calcular_bollinger, \
                    gerar_resumo, interpretar_rsi
from graficos import grafico_preco, grafico_rsi, grafico_comparativo
from exportar import exportar

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s  %(levelname)s  %(message)s",
    datefmt="%H:%M:%S",
)
log = logging.getLogger(__name__)


# ── Menu ──────────────────────────────────────────────────────────────────────

def menu_tickers() -> list[str]:
    """Solicita os tickers ao usuário."""
    print("\n📋 Ações sugeridas:")
    for categoria, lista in ACOES_SUGERIDAS.items():
        print(f"   {categoria}: {', '.join(lista)}")

    print("\n✏️  Digite os tickers separados por vírgula.")
    print("   Exemplos: PETR4.SA  |  AAPL  |  PETR4.SA, VALE3.SA")
    entrada = input("   Tickers: ").strip().upper()
    tickers = [t.strip() for t in entrada.split(",") if t.strip()]

    if not tickers:
        print("❌ Nenhum ticker informado.")
        exit(1)

    return tickers


def menu_periodo() -> tuple[str, str]:
    """Solicita o período de análise."""
    print("\n📅 Período de análise:")
    for k, (nome, _) in PERIODOS.items():
        print(f"   [{k}] {nome}")

    while True:
        op = input("   Opção (padrão 4 = 1 ano): ").strip() or "4"
        if op in PERIODOS:
            return PERIODOS[op]
        print("   Opção inválida. Tente novamente.")


def menu_opcoes() -> dict:
    """Solicita opções extras."""
    print("\n⚙️  Opções:")
    salvar   = input("   Salvar dados em Excel/CSV/JSON? (s/n, padrão s): ").strip().lower() or "s"
    graficos = input("   Gerar gráficos? (s/n, padrão s): ").strip().lower() or "s"
    return {"salvar": salvar == "s", "graficos": graficos == "s"}


# ── Exibição ──────────────────────────────────────────────────────────────────

def exibir_resumo(resumo: dict) -> None:
    moeda = resumo.get("moeda", "")
    var   = resumo["variacao_pct"]
    emoji = "📈" if var >= 0 else "📉"

    print("\n" + "=" * 52)
    print(f"  {emoji} {resumo['nome']} ({resumo['ticker']})")
    print("=" * 52)
    print(f"  Preço atual    : {moeda} {resumo['preco_atual']:.2f}")
    print(f"  Variação       : {var:+.2f}% no período")
    print(f"  Máxima período : {moeda} {resumo['max_periodo']:.2f}")
    print(f"  Mínima período : {moeda} {resumo['min_periodo']:.2f}")
    if resumo.get("max_52s"):
        print(f"  Máx. 52 sem.   : {moeda} {resumo['max_52s']:.2f}")
        print(f"  Mín. 52 sem.   : {moeda} {resumo['min_52s']:.2f}")
    if resumo.get("p_l"):
        print(f"  P/L            : {resumo['p_l']:.2f}")
    if resumo.get("div_yield"):
        print(f"  Dividend Yield : {resumo['div_yield']*100:.2f}%")
    if resumo.get("rsi_atual"):
        print(f"  RSI (14)       : {interpretar_rsi(resumo['rsi_atual'])}")
    print(f"  Vol. médio     : {resumo['volume_medio']:,.0f}")
    print("=" * 52)


# ── Main ──────────────────────────────────────────────────────────────────────

def main() -> None:
    print("\n" + "=" * 52)
    print("  📊 ANALISADOR DE AÇÕES — Python")
    print("=" * 52)

    tickers          = menu_tickers()
    periodo_nome, periodo_codigo = menu_periodo()
    opcoes           = menu_opcoes()
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    dados_comparativo = {}

    for ticker in tickers:
        print(f"\n🔍 Analisando {ticker} ({periodo_nome})...")

        df = buscar_historico(ticker, periodo_codigo)
        if df is None:
            continue

        info = buscar_info(ticker)

        # Indicadores
        df = calcular_medias_moveis(df)
        df = calcular_rsi(df)
        df = calcular_bollinger(df)

        # Resumo
        resumo = gerar_resumo(df, info, ticker)
        exibir_resumo(resumo)

        # Gráficos
        if opcoes["graficos"]:
            p1 = grafico_preco(df, ticker, OUTPUT_DIR)
            p2 = grafico_rsi(df, ticker, OUTPUT_DIR)
            print(f"\n  🖼️  Gráficos salvos:")
            print(f"     {p1}")
            print(f"     {p2}")

        # Exportar dados
        if opcoes["salvar"]:
            exportar(df, ticker, OUTPUT_DIR)

        dados_comparativo[ticker] = df

    # Gráfico comparativo (só se mais de 1 ação)
    if opcoes["graficos"] and len(dados_comparativo) > 1:
        pc = grafico_comparativo(dados_comparativo, OUTPUT_DIR)
        print(f"\n  📊 Comparativo salvo: {pc}")

    print("\n✅ Análise concluída! Arquivos salvos em:", OUTPUT_DIR)


if __name__ == "__main__":
    main()
