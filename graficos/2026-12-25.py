"""Gráficos da edição de 25/12/2026. Rodar da raiz: python3 graficos/2026-12-25.py
Todos os números vêm das notícias da edição (conferidos em verificacao/2026-12-25.md)."""
import sys, os, datetime as dt
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from grafico import *

# 1) SALÁRIO MÍNIMO — antes x depois (inclinação)
assert 1743 - 1621 == 122 and round((1743 / 1621 - 1) * 100, 2) == 7.53 and round(1621 * 1.0489 * 1.025) == 1743
fig, ax = quadro("Economia · salário mínimo", "Salário mínimo sobe R\\$ 122 e vai a R\\$ 1.743",
                 "Valor mensal do piso nacional, em reais, em 2026 e a partir de 1º/1/2027.", "", area=(0.12, 0.12, 0.40, 0.60))
ax.plot([0, 1], [1621, 1743], color=AZUL, lw=7, solid_capstyle="round", zorder=2)
ax.scatter([0], [1621], s=420, color=CINZA, zorder=3); ax.scatter([1], [1743], s=420, color=AZUL, zorder=3)
ax.text(-0.13, 1621, "R\\$ 1.621", ha="right", va="center", fontsize=20, color=APAGADO, weight="bold")
ax.text(1.13, 1743, "R\\$ 1.743", ha="left", va="center", fontsize=22, color=AZUL, weight="bold")
ax.set_xlim(-0.75, 1.75); ax.set_ylim(1560, 1800)
limpar(ax); ax.set_yticks([]); ax.set_xticks([0, 1]); ax.set_xticklabels(["2026", "2027"], fontsize=20)
fig.text(0.66, 0.62, "+R\\$ 122", ha="left", va="center", fontsize=30, color=AZUL, weight="bold")
fig.text(0.66, 0.535, "alta de 7,53%", ha="left", va="center", fontsize=16, color=AZUL, weight="bold")
fig.text(0.66, 0.36, "INPC: 4,89%\nGanho real: 2,5%", ha="left", va="center", fontsize=15, color=APAGADO, weight="bold", linespacing=1.5)
fig.text(0.66, 0.24, "MEI: R\\$ 81,05 → R\\$ 87,15", ha="left", va="center", fontsize=13, color=APAGADO)
salvar(fig, "2026-12-25-1")

# 2) TRÉGUA EUA–CHINA — linha do tempo (eventos em sequência, datas escritas em cada marco)
E = [("Out/2025\nacordo em Busan", CINZA, APAGADO, 1), ("15/12/2026\nTrump e Xi no G20", CINZA, APAGADO, -1),
     ("23/12/2026\nprorrogação", TINTA, TINTA, 1), ("10/01/2027\nprazo anterior", CINZA, APAGADO, -1),
     ("10/07/2027\nnovo prazo", AZUL, AZUL, 1)]
fig, ax = quadro("Negócios · comércio EUA–China", "Trégua EUA–China ganha mais seis meses",
                 "Marcos do acordo comercial entre as duas maiores economias.", "", area=(0.06, 0.12, 0.88, 0.60))
ax.plot([0, 3], [0, 0], color=CINZA, lw=5, zorder=1)
ax.plot([3, 4], [0, 0], color=AZUL, lw=9, solid_capstyle="round", zorder=2)
for i, (txt, cp, ct, pos) in enumerate(E):
    ax.scatter([i], [0], s=300, color=cp, zorder=3)
    ax.text(i, 0.15 * pos, txt, ha="center", va="bottom" if pos > 0 else "top", fontsize=13, color=ct, weight="bold", linespacing=1.3)
ax.text(3.55, -0.82, "+6 meses", ha="center", va="center", fontsize=24, color=AZUL, weight="bold")
ax.set_xlim(-0.6, 4.6); ax.set_ylim(-1, 1)
limpar(ax); ax.set_xticks([]); ax.set_yticks([])
for sp in ax.spines.values(): sp.set_visible(False)
salvar(fig, "2026-12-25-2")

# 4) ARRECADAÇÃO — duas barras: com e sem receitas extras
assert round(8 + 3.605, 3) == 11.605
fig, ax = quadro("Economia · arrecadação federal", "Sem receitas extras, alta real cai a 2,81%",
                 "Crescimento real das receitas administradas pela Receita em novembro de 2026.", "", area=(0.25, 0.14, 0.62, 0.56))
ax.barh([1, 0], [7.97, 2.81], color=[CINZA, AZUL], height=0.55)
ax.text(7.97 + 0.15, 1, "+7,97%", va="center", ha="left", fontsize=26, color=APAGADO, weight="bold")
ax.text(2.81 + 0.15, 0, "+2,81%", va="center", ha="left", fontsize=30, color=AZUL, weight="bold")
ax.set_yticks([1, 0]); ax.set_yticklabels(["Total no mês", "Sem receitas\nextraordinárias"], fontsize=19)
ax.set_xlim(0, 10); ax.set_xticks([]); limpar(ax)
fig.text(0.08, 0.08, "Extras: R\\$ 8 bi de IRPJ/CSLL atípicos e R\\$ 3,6 bi do imposto sobre petróleo exportado",
         ha="left", fontsize=12, color=APAGADO)
salvar(fig, "2026-12-25-4")
