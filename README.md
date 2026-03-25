# 📊 Analisador de Ações

Sistema em Python para coletar dados da bolsa de valores, calcular indicadores técnicos e gerar gráficos de investimento — tudo direto no terminal.

---

## 🚀 Funcionalidades

- ✅ Coleta dados reais de qualquer ação (B3, NYSE, NASDAQ)
- ✅ Calcula **Médias Móveis** (MM20 e MM50)
- ✅ Calcula **RSI** (Índice de Força Relativa)
- ✅ Calcula **Bandas de Bollinger**
- ✅ Gera gráficos de preço, volume e RSI
- ✅ Gráfico **comparativo** de múltiplos ativos
- ✅ Exporta dados em **Excel, CSV e JSON**
- ✅ Suporta ações BR (`.SA`), EUA, FIIs e ETFs

---

## 🛠️ Tecnologias

| Biblioteca    | Uso                                      |
|---------------|------------------------------------------|
| `yfinance`    | Coleta dados reais da bolsa              |
| `pandas`      | Manipulação e análise dos dados          |
| `matplotlib`  | Geração de gráficos                      |
| `openpyxl`    | Exportação para Excel                    |

---

## ⚙️ Instalação e uso

```bash
# 1. Clone o repositório
git clone https://github.com/Kayquebrigadeiro/Analisador_acoes.git
cd Analisador_acoes

# 2. Crie e ative um ambiente virtual
python -m venv venv
source venv/bin/activate      # Linux/Mac
venv\Scripts\activate         # Windows

# 3. Instale as dependências
pip install -r requirements.txt

# 4. Execute
python main.py
```

---

## 🖥️ Exemplo de uso

```
📊 ANALISADOR DE AÇÕES — Python

📋 Ações sugeridas:
   Brasileiras (B3): PETR4.SA, VALE3.SA, ITUB4.SA...
   Americanas: AAPL, MSFT, GOOGL...

✏️  Tickers: PETR4.SA, VALE3.SA

📅 Período: [4] 1 ano

====================================================
  📈 Petróleo Brasileiro S.A.- Petrobras (PETR4.SA)
====================================================
  Preço atual    : BRL 38.42
  Variação       : +12.30% no período
  Máxima período : BRL 42.10
  Mínima período : BRL 32.80
  RSI (14)       : 54.3 — 🟡 Neutro
====================================================
```

---

## 📁 Estrutura do projeto

```
analisador_acoes/
│
├── main.py          # Menu interativo e fluxo principal
├── config.py        # Configurações e listas de ativos
├── coletor.py       # Coleta dados via yfinance
├── analise.py       # Cálculo de indicadores técnicos
├── graficos.py      # Geração de gráficos com Matplotlib
├── exportar.py      # Exportação Excel / CSV / JSON
├── requirements.txt
├── README.md
└── output/          # Arquivos gerados automaticamente
    ├── PETR4.SA_TIMESTAMP.xlsx
    ├── PETR4.SA_TIMESTAMP.png
    └── comparativo_TIMESTAMP.png
```

---

## 📈 Indicadores calculados

| Indicador          | Descrição                                              |
|--------------------|--------------------------------------------------------|
| **MM20**           | Média Móvel de 20 dias — tendência de curto prazo      |
| **MM50**           | Média Móvel de 50 dias — tendência de médio prazo      |
| **RSI (14)**       | Força relativa: <30 sobrevendido, >70 sobrecomprado    |
| **Bollinger**      | Bandas de volatilidade ao redor do preço               |

---

## ⚠️ Aviso

Este projeto é **educacional**. Não constitui recomendação de investimento.

---

## 👨‍💻 Autor

**Kayque Moura Gregorio** — [LinkedIn](https://www.linkedin.com/in/kayque-gregorio-b8a1133a4/) · [GitHub](https://github.com/Kayquebrigadeiro)
