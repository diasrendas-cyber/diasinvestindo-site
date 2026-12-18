"""Gráficos da edição de 18/12/2026. Rodar da raiz: python3 graficos/2026-12-18.py
Todos os números vêm das notícias da edição (conferidos em verificacao/2026-12-18.md)."""
import sys, os, datetime as dt
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from grafico import *

# 1) RELATÓRIO DO BC — inclinação: inflação cruza o teto, PIB cai à metade
fig, ax = quadro("Projeções do BC para 2027", "Inflação fura o teto, e PIB cai à metade",
                 "Em %, relatório de setembro e de dezembro de 2026.", "", area=(0.05, 0.12, 0.90, 0.60))
ax.plot([-0.55, 1.62], [4.5, 4.5], color=TINTA, lw=2, ls=(0, (4, 3)), zorder=1)
ax.text(-0.55, 4.62, "Teto 4,5%", ha="left", va="bottom", fontsize=18, color=TINTA, weight="bold")
ax.plot([0, 1], [3.9, 5.1], color=VERMELHO, lw=7, zorder=3); ax.scatter([0, 1], [3.9, 5.1], s=260, color=VERMELHO, zorder=4)
ax.plot([0, 1], [1.4, 0.7], color=APAGADO, lw=5, zorder=3); ax.scatter([0, 1], [1.4, 0.7], s=220, color=APAGADO, zorder=4)
ax.text(-0.07, 3.75, "3,9%", ha="right", va="center", fontsize=25, color=VERMELHO, weight="bold")
ax.text(1.07, 5.2, "5,1%", ha="left", va="center", fontsize=36, color=VERMELHO, weight="bold")
ax.text(-0.07, 1.4, "1,4%", ha="right", va="center", fontsize=25, color=APAGADO, weight="bold")
ax.text(1.07, 0.7, "0,7%", ha="left", va="center", fontsize=32, color=APAGADO, weight="bold")
ax.text(0.5, 3.75, "Inflação", ha="left", va="center", fontsize=22, color=VERMELHO, weight="bold")
ax.text(0.5, 1.5, "PIB", ha="left", va="center", fontsize=22, color=APAGADO, weight="bold")
ax.set_xlim(-0.57, 1.64); ax.set_ylim(0, 5.9)
limpar(ax); ax.set_xticks([0, 1]); ax.set_xticklabels(["set/2026", "dez/2026"], fontsize=17); ax.set_yticks([])
salvar(fig, "2026-12-18-1")

# 2) BOLSAS — variação do dia, só o Ibovespa em destaque
fig, ax = quadro("Bolsas · 17/12/2026", "Ibovespa sobe, mas bem menos que Nova York",
                 "Variação no fechamento do dia, em %.", "", area=(0.05, 0.08, 0.90, 0.65))
B = [("Nasdaq", 4.14), ("S&P 500", 3.19), ("Dow Jones", 2.21), ("Ibovespa", 0.87)]
for i, (n, v) in enumerate(B):
    c = AZUL if n == "Ibovespa" else CINZA
    ax.barh(-i, v, height=0.66, color=c)
    ax.text(-0.08, -i, n, ha="right", va="center", fontsize=21, color=AZUL if n == "Ibovespa" else APAGADO, weight="bold")
    ax.text(v + 0.07, -i, "+" + br(v, 2, sufixo="%"), ha="left", va="center", fontsize=27 if n == "Ibovespa" else 22,
            color=AZUL if n == "Ibovespa" else APAGADO, weight="bold")
ax.set_xlim(-1.5, 5.1); ax.set_ylim(-3.5, 0.5)
limpar(ax); ax.set_xticks([]); ax.set_yticks([])
salvar(fig, "2026-12-18-2")

# 3) ORÇAMENTO — superávit previsto na régua da meta
assert round(108.5 - 73.2, 1) == 35.3 and round(73.2 / 2, 1) == 36.6
fig, ax = quadro("Orçamento de 2027", "Superávit previsto supera a meta em R$ 35 bi",
                 "Resultado primário do governo, em R$ bilhões.", "", area=(0.05, 0.08, 0.90, 0.64))
ax.plot([0, 120], [0, 0], color=CLARO, lw=16, solid_capstyle="butt", zorder=1)
ax.plot([73.2, 108.5], [0, 0], color=AZUL, lw=16, solid_capstyle="butt", zorder=2)
for x in (36.6, 73.2):
    ax.plot([x, x], [-0.42, 0.42], color=TINTA if x > 40 else APAGADO, lw=3, zorder=3)
ax.scatter([108.5], [0], s=620, color=AZUL, zorder=4)
ax.text(36.6, -0.55, "36,6", ha="center", va="top", fontsize=25, color=APAGADO, weight="bold")
ax.text(36.6, -1.15, "mínimo\ntolerado", ha="center", va="top", fontsize=17, color=APAGADO)
ax.text(73.2, -0.55, "73,2", ha="center", va="top", fontsize=29, color=TINTA, weight="bold")
ax.text(73.2, -1.2, "meta", ha="center", va="top", fontsize=19, color=TINTA)
ax.text(108.5, -0.55, "108,5", ha="center", va="top", fontsize=38, color=AZUL, weight="bold")
ax.text(108.5, -1.38, "previsto", ha="center", va="top", fontsize=20, color=AZUL)
ax.text(90.8, 0.5, "folga de 35,3", ha="center", va="bottom", fontsize=24, color=AZUL, weight="bold")
ax.text(0, 0.5, "zero", ha="left", va="bottom", fontsize=17, color=APAGADO)
ax.set_xlim(-1, 122); ax.set_ylim(-2.3, 1.5)
limpar(ax); ax.set_xticks([]); ax.set_yticks([])
salvar(fig, "2026-12-18-3")

# 4) MICRON — receita por trimestre fiscal, com a previsão da empresa
D = [dt.date(2025, 11, 27), dt.date(2026, 2, 26), dt.date(2026, 5, 28), dt.date(2026, 9, 3), dt.date(2026, 12, 3)]
R = [13.643, 23.860, 41.456, 54.229, 63.613]
assert round(R[-1] / R[0], 1) == 4.7 and round((R[-1] / R[0] - 1) * 100) == 366
fig, ax = quadro("Micron · chips de memória", "Receita multiplica por 4,7 em um ano",
                 "US$ bilhões por trimestre, na data de encerramento.", "", area=(0.05, 0.14, 0.90, 0.58))
P = dt.date(2027, 3, 4)
ax.plot(D, R, color=AZUL, lw=7, solid_capstyle="round", zorder=2)
ax.plot([D[-1], P], [R[-1], 68], color=CINZA, lw=4, ls=(0, (3, 2)), zorder=1)
ax.scatter(D[1:4], R[1:4], s=110, color=AZUL, zorder=3); ax.scatter([D[0], D[-1]], [R[0], R[-1]], s=330, color=AZUL, zorder=3)
ax.scatter([P], [68], s=220, facecolors="white", edgecolors=APAGADO, linewidths=3, zorder=3)
ax.text(D[0], 19, "13,6", ha="center", va="bottom", fontsize=28, color=AZUL, weight="bold")
ax.text(dt.date(2026, 11, 28), 69, "63,6", ha="center", va="bottom", fontsize=38, color=AZUL, weight="bold")
ax.text(P, 73, "68", ha="center", va="bottom", fontsize=26, color=APAGADO, weight="bold")
ax.text(P, 61, "previsão\nda empresa", ha="center", va="top", fontsize=17, color=APAGADO)
ax.text(dt.date(2026, 6, 20), 33, "IA puxa a demanda:\n+366% em 12 meses", ha="left", va="top", fontsize=20, color=TINTA, weight="bold")
ax.set_xlim(dt.date(2025, 10, 20), dt.date(2027, 4, 22)); ax.set_ylim(5, 88)
limpar(ax); ax.set_xticks([D[0], D[2], D[-1]]); ax.set_xticklabels(["nov/2025", "mai/2026", "dez/2026"], fontsize=17); ax.set_yticks([])
salvar(fig, "2026-12-18-4")
