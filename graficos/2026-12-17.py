"""Gráficos da edição de 17/12/2026. Rodar da raiz: python3 graficos/2026-12-17.py
Todos os números vêm das notícias da edição (conferidos em verificacao/2026-12-17.md)."""
import sys, os, datetime as dt
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from grafico import *

# 1) IR DE 5% — dois títulos e a data que separa isento de tributado
fig, ax = quadro("Renda fixa · Lei 15.588",
                 "Data de emissão define quem paga os 5%",
                 "IR sobre o rendimento de LCI, LCA, LIG, CRI e CRA para pessoa física.", "", area=(0.05, 0.08, 0.90, 0.64))
ax.plot([4.4, 4.4], [0.15, 3.35], color=TINTA, lw=2.5, ls=(0, (4, 3)))
ax.text(4.4, 3.45, "virada do ano", ha="center", va="bottom", fontsize=18, color=TINTA, weight="bold")
ax.plot([1.2, 9.6], [2.35, 2.35], color=CINZA, lw=14, solid_capstyle="butt")
ax.scatter([1.2], [2.35], s=420, color=APAGADO, zorder=3)
ax.text(0.1, 2.72, "Emitido até 31/12/2026", ha="left", va="bottom", fontsize=18, color=APAGADO, weight="bold")
ax.text(9.6, 2.72, "isento até vencer", ha="right", va="bottom", fontsize=24, color=APAGADO, weight="bold")
ax.plot([4.95, 9.6], [0.85, 0.85], color=VERMELHO, lw=14, solid_capstyle="butt")
ax.scatter([4.95], [0.85], s=420, color=VERMELHO, zorder=3)
ax.text(4.7, 1.22, "Emitido a partir de 01/01/2027", ha="left", va="bottom", fontsize=17.5, color=VERMELHO, weight="bold")
ax.text(9.6, 0.50, "paga 5%", ha="right", va="top", fontsize=34, color=VERMELHO, weight="bold")
ax.text(0.1, 0.85, "FIIs e Fiagros:\no fundo paga 5%\nnos papéis novos", ha="left", va="center", fontsize=17, color=TINTA)
ax.set_xlim(0, 10); ax.set_ylim(-0.35, 4)
limpar(ax); ax.set_xticks([]); ax.set_yticks([])
salvar(fig, "2026-12-17-1")

# 2) IBOVESPA — perda do mês e o que a alta de 16/12 devolveu
F = [(30, 11, 178348), (1, 12, 174631), (2, 12, 172625), (3, 12, 170703), (4, 12, 170284), (7, 12, 168867), (8, 12, 167726),
     (9, 12, 168112), (10, 12, 165566), (11, 12, 165174), (14, 12, 163550), (15, 12, 162466), (16, 12, 163610)]
X = [dt.date(2026, m, d) for d, m, _ in F]; Y = [v for *_, v in F]
assert Y[0] - Y[-2] == 15882 and Y[-1] - Y[-2] == 1144 and round(1144 / 15882 * 100) == 7
assert round((Y[-1] / Y[0] - 1) * 100, 2) == -8.26 and round((Y[-1] / Y[-2] - 1) * 100, 2) == 0.70
assert sum(b > a for a, b in zip(Y, Y[1:])) == 2 and len(Y) == 13
fig, ax = quadro("Ibovespa · fechamento diário",
                 "Alta recupera só 7% da perda de dezembro",
                 "Pontos no fechamento, de 30/11 a 16/12/2026.", "", area=(0.06, 0.15, 0.88, 0.57))
ax.plot(X[:-1], Y[:-1], color=CINZA, lw=5, solid_capstyle="round")
ax.plot(X[-2:], Y[-2:], color=AZUL, lw=8, solid_capstyle="round", zorder=3)
ax.scatter([X[-1]], [Y[-1]], s=240, color=AZUL, zorder=4)
ax.text(X[0], 179100, "178.348", ha="left", va="bottom", fontsize=20, color=APAGADO, weight="bold")
ax.text(dt.datetime(2026, 12, 16, 12), 163610, "163.610", ha="left", va="center", fontsize=24, color=AZUL, weight="bold")
ax.text(X[-2], 161500, "162.466", ha="center", va="top", fontsize=19, color=APAGADO, weight="bold")
ax.text(dt.date(2026, 12, 4), 165800, "até 15/12:\n−15.882 pontos", ha="center", va="top", fontsize=20, color=APAGADO, weight="bold")
ax.text(dt.date(2026, 12, 16), 171500, "em 16/12:\n+1.144 pontos", ha="center", va="bottom", fontsize=22, color=AZUL, weight="bold")
ax.plot([X[-1], X[-1]], [165000, 171000], color=AZUL, lw=1.5)
ax.set_xlim(dt.date(2026, 11, 29), dt.date(2026, 12, 21)); ax.set_ylim(158500, 181500)
limpar(ax); TK = [X[0], X[5], X[-1]]
ax.set_xticks(TK); ax.set_xticklabels([x.strftime("%d/%m") for x in TK], fontsize=16); ax.set_yticks([])
salvar(fig, "2026-12-17-2")

# 3) ORÇAMENTO — 100 quadrados = R$ 7,45 trilhões
V = [3.82, 3.42, 0.2097]; T = sum(V)
P = [round(v / T * 100) for v in V]
assert round(T, 2) == 7.45 and P == [51, 46, 3]
fig, ax = quadro("Orçamento de 2027",
                 "Metade do Orçamento é despesa financeira",
                 "Proposta de R$ 7,45 trilhões. Cada quadrado é 1% do total.", "", area=(0.05, 0.07, 0.90, 0.66))
for i in range(100):
    c, l = divmod(i, 5)
    cor = AZUL if i < 51 else (CINZA if i < 97 else APAGADO)
    ax.add_patch(plt.Rectangle((c + .06, 4 - l + .06), .88, .88, color=cor, lw=0))
ax.text(0.06, -0.35, "R$ 3,82 tri", ha="left", va="top", fontsize=32, color=AZUL, weight="bold")
ax.text(0.06, -1.85, "51%: financeiras, ligadas\nsobretudo à dívida", ha="left", va="top", fontsize=17, color=AZUL)
ax.text(10.4, -0.35, "R$ 3,42 tri", ha="left", va="top", fontsize=26, color=APAGADO, weight="bold")
ax.text(10.4, -1.65, "46%: INSS, salários,\nsaúde, educação", ha="left", va="top", fontsize=17, color=APAGADO)
ax.text(19.94, -0.45, "3%", ha="right", va="top", fontsize=22, color=APAGADO, weight="bold")
ax.text(19.94, -1.65, "estatais", ha="right", va="top", fontsize=17, color=APAGADO)
ax.set_xlim(0, 20); ax.set_ylim(-3.6, 5.1)
limpar(ax); ax.set_xticks([]); ax.set_yticks([])
salvar(fig, "2026-12-17-3")

# 4) IA — parcela de tarefas que a IA faria sozinha, com a expectativa tracejada
fig, ax = quadro("IA · trabalho",
                 "Para usuários, IA já faria 44% das tarefas",
                 "Opinião de cerca de 650 usuários do Claude empregados: o que ela faria sozinha, em %.", "", area=(0.06, 0.16, 0.88, 0.56))
D = [dt.date(2026, 4, 15), dt.date(2026, 10, 15), dt.date(2027, 4, 15)]; Z = [36, 44, 51]
ax.plot(D[:2], Z[:2], color=AZUL, lw=7, solid_capstyle="round")
ax.plot(D[1:], Z[1:], color=CINZA, lw=4, ls=(0, (3, 2)), zorder=1)
ax.scatter([D[0]], [36], s=220, color=APAGADO, zorder=3); ax.scatter([D[1]], [44], s=380, color=AZUL, zorder=3)
ax.scatter([D[2]], [51], s=220, facecolors="white", edgecolors=APAGADO, linewidths=3, zorder=3)
ax.text(D[0], 38, "36%", ha="center", va="bottom", fontsize=28, color=APAGADO, weight="bold")
ax.text(D[1], 46.5, "44%", ha="center", va="bottom", fontsize=42, color=AZUL, weight="bold")
ax.text(D[2], 53, "51%", ha="center", va="bottom", fontsize=28, color=APAGADO, weight="bold")
ax.text(D[2], 48.5, "o que eles\nesperam", ha="center", va="top", fontsize=17, color=APAGADO)
ax.text(dt.date(2026, 8, 10), 37.5, "+8 pontos em seis meses", ha="left", va="top", fontsize=20, color=AZUL, weight="bold")
ax.set_xlim(dt.date(2026, 2, 20), dt.date(2027, 6, 5)); ax.set_ylim(32, 59)
limpar(ax); ax.set_xticks(D); ax.set_xticklabels(["abr/2026", "out/2026", "abr/2027"], fontsize=17); ax.set_yticks([])
salvar(fig, "2026-12-17-4")
