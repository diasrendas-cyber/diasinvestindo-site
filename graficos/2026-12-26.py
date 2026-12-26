"""Gráficos da edição de 26/12/2026. Rodar da raiz: python3 graficos/2026-12-26.py
Todos os números vêm das notícias da edição (conferidos em verificacao/2026-12-26.md)."""
import sys, os, datetime as dt
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from grafico import *
from matplotlib.patches import Rectangle

# 1) BOLSA FAMÍLIA — antes x depois em grade de dias (10 dias úteis -> 4 dias úteis)
fig, ax = quadro("Economia · Bolsa Família", "Bolsa Família será pago em 4 dias, não 10",
                 "Dias úteis de pagamento por mês, até 2026 e a partir de 2027.", "", area=(0.07, 0.12, 0.86, 0.58))
for i in range(10):
    ax.add_patch(Rectangle((i * 1.1, 1.2), 1, 1, color=CINZA))
for i in range(4):
    ax.add_patch(Rectangle((i * 1.1, -0.4), 1, 1, color=AZUL))
ax.text(-0.3, 1.7, "Até 2026", ha="right", va="center", fontsize=20, color=APAGADO, weight="bold")
ax.text(-0.3, 0.1, "2027", ha="right", va="center", fontsize=22, color=AZUL, weight="bold")
ax.text(11.2, 1.7, "10 dias", ha="left", va="center", fontsize=24, color=APAGADO, weight="bold")
ax.text(4.6, 0.1, "4 dias", ha="left", va="center", fontsize=30, color=AZUL, weight="bold")
ax.text(8.0, 0.1, "Jan–fev: transição\nMarço: modelo definitivo", ha="left", va="center", fontsize=15, color=TINTA, linespacing=1.5)
ax.set_xlim(-3.2, 13.6); ax.set_ylim(-0.8, 2.6); ax.set_aspect("auto")
limpar(ax); ax.set_xticks([]); ax.set_yticks([])
for sp in ax.spines.values(): sp.set_visible(False)
salvar(fig, "2026-12-26-1")

# 3) P-79 — grade de 12 plataformas: 7 anteriores, P-79 (8ª) em destaque, 4 a caminho
fig, ax = quadro("Negócios · petróleo", "P-79 é a 8ª das 12 plataformas de Búzios",
                 "Plataformas do campo, no pré-sal da Bacia de Santos; P-79 chegou a 180 mil barris/dia em 23/12.", "",
                 area=(0.07, 0.12, 0.86, 0.58))
for i in range(12):
    c = CINZA if i < 7 else (AZUL if i == 7 else "white")
    ax.add_patch(Rectangle((i * 1.15, 0), 1, 1, facecolor=c, edgecolor=CINZA if i > 7 else c, lw=2.5))
ax.text(7 * 1.15 + 0.5, 1.25, "P-79", ha="center", va="bottom", fontsize=22, color=AZUL, weight="bold")
ax.text(3 * 1.15 + 0.5, -0.3, "7 já em operação", ha="center", va="top", fontsize=17, color=APAGADO, weight="bold")
ax.text(9.5 * 1.15 + 0.5, -0.3, "4 previstas\n(P-80 e P-82 em 2027)", ha="center", va="top", fontsize=15, color=APAGADO, linespacing=1.4)
ax.set_xlim(-0.5, 14.2); ax.set_ylim(-1.5, 2.0)
limpar(ax); ax.set_xticks([]); ax.set_yticks([])
for sp in ax.spines.values(): sp.set_visible(False)
salvar(fig, "2026-12-26-3")

# 4) NEWCASTLE — linha do tempo com eventos (eixo de datas real)
d0, d1 = dt.date(2026, 10, 18), dt.date(2026, 12, 23)
dias = (d1 - d0).days
assert dias == 66 and 469 + 3342 == 3811
fig, ax = quadro("Economia · agropecuária", "SC encerra os 5 focos de Newcastle em 66 dias",
                 "Doença das aves em granjas de perus de Santa Catarina, de outubro a dezembro de 2026.", "",
                 area=(0.07, 0.12, 0.86, 0.58))
x0, x1 = 0, dias
ax.plot([x0, x1], [0, 0], color=VERMELHO, lw=9, solid_capstyle="round", zorder=2)
ax.scatter([x0], [0], s=380, color=VERMELHO, zorder=3); ax.scatter([x1], [0], s=380, color=TINTA, zorder=3)
ax.text(x0, 0.18, "18/10\n1º foco confirmado", ha="left", va="bottom", fontsize=16, color=VERMELHO, weight="bold", linespacing=1.3)
ax.text(x1, 0.18, "23/12\nações concluídas", ha="right", va="bottom", fontsize=16, color=TINTA, weight="bold", linespacing=1.3)
ax.text(dias / 2, -0.2, "Out–nov: 5 focos, todos em granjas de perus", ha="center", va="top", fontsize=15, color=APAGADO, weight="bold")
ax.text(dias / 2, -0.52, "3.811 inspeções sem sinal da doença", ha="center", va="top", fontsize=15, color=APAGADO, weight="bold")
ax.text(dias / 2, 0.55, "66 dias", ha="center", va="center", fontsize=32, color=VERMELHO, weight="bold")
ax.set_xlim(-4, dias + 4); ax.set_ylim(-1, 1)
limpar(ax); ax.set_xticks([]); ax.set_yticks([])
for sp in ax.spines.values(): sp.set_visible(False)
salvar(fig, "2026-12-26-4")
