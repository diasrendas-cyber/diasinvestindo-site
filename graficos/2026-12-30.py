"""Gráficos da edição de 30/12/2026. Rodar da raiz: python3 graficos/2026-12-30.py
Todos os números vêm das notícias da edição (conferidos em verificacao/2026-12-30.md).
Notícia 3 (Magalu) fica sem gráfico: o fechamento de 29/12 diverge entre as fontes; ganha caricatura de objeto (Passo 5A).
Notícia 4 (audiência de IA) fica sem gráfico: sem número; ganha caricatura (Passo 5A)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from grafico import *

# 1) DESEMPREGO — inclinação: trimestre até agosto x trimestre até novembro
antes, agora = 5.3, 5.0
assert round(antes - agora, 1) == 0.3
fig, ax = quadro("Emprego · Pnad Contínua (IBGE)", "Desemprego cai a 5,0%, o menor da série",
                 "Taxa de desocupação, em %, por trimestre móvel de 2026.", "", area=(0.12, 0.12, 0.40, 0.60))
limpar(ax)
ax.set_xlim(-0.6, 1.6); ax.set_ylim(4.7, 5.6)
ax.plot([0, 1], [antes, agora], color=AZUL, lw=5, solid_capstyle="round")
ax.scatter([0], [antes], s=220, color=CINZA, zorder=3); ax.scatter([1], [agora], s=280, color=AZUL, zorder=3)
ax.text(-0.1, antes, "5,3%", ha="right", va="center", fontsize=22, color=APAGADO, weight="bold")
ax.text(1.1, agora, "5,0%", ha="left", va="center", fontsize=26, color=AZUL, weight="bold")
ax.set_xticks([0, 1]); ax.set_xticklabels(["até agosto", "até novembro"], fontsize=17); ax.get_xticklabels()[1].set_weight("bold")
ax.set_yticks([])
fig.text(0.62, 0.58, "−0,3 p.p.", fontsize=30, color=AZUL, weight="bold")
fig.text(0.62, 0.50, "menor taxa desde 2012", fontsize=15, color=TINTA, weight="bold")
fig.text(0.62, 0.34, "Ocupados: 103,8 milhões\nRenda média: R$ 3.843 (+2,8%)", fontsize=14, color=APAGADO, linespacing=1.6)
salvar(fig, "2026-12-30-1")

# 2) IGP-M — comparação de duas barras: 2025 x 2026, com exemplo de aluguel
a25, a26 = -1.05, 6.73
assert round(2000 * 1.0673, 2) == 2134.60
fig, ax = quadro("Inflação · IGP-M (FGV)", "IGP-M vira de −1,05% para +6,73% no ano",
                 "Variação acumulada no ano, em %. Dezembro: +0,43%.", "", area=(0.08, 0.13, 0.46, 0.58))
limpar(ax)
ax.bar([0], [a25], width=0.55, color=CINZA); ax.bar([1], [a26], width=0.55, color=VERMELHO)
ax.axhline(0, color=TINTA, lw=1.2)
ax.text(0, a25 - 0.35, "−1,05%", ha="center", va="top", fontsize=22, color=APAGADO, weight="bold")
ax.text(1, a26 + 0.25, "+6,73%", ha="center", va="bottom", fontsize=26, color=VERMELHO, weight="bold")
ax.set_xlim(-0.6, 1.6); ax.set_ylim(-2.6, 8.4)
ax.set_xticks([0, 1]); ax.set_xticklabels(["2025", "2026"], fontsize=18); ax.get_xticklabels()[1].set_weight("bold")
ax.set_yticks([])
fig.text(0.60, 0.60, "Aluguel de R$ 2.000", fontsize=16, color=TINTA, weight="bold")
fig.text(0.60, 0.50, "vai a R$ 2.134,60", fontsize=26, color=VERMELHO, weight="bold")
fig.text(0.60, 0.42, "+R$ 134,60 por mês", fontsize=15, color=VERMELHO, weight="bold")
fig.text(0.60, 0.28, "Contratos corrigidos pelo IGP-M\ncom reajuste em janeiro", fontsize=13, color=APAGADO, linespacing=1.5)
salvar(fig, "2026-12-30-2")
