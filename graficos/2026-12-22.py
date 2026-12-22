"""Gráficos da edição de 22/12/2026. Rodar da raiz: python3 graficos/2026-12-22.py
Todos os números vêm das notícias da edição (conferidos em verificacao/2026-12-22.md)."""
import sys, os, datetime as dt
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from grafico import *

# 1) FOCUS — inclinação em dois quadros: inflação esperada sobe, juro esperado cai
fig, ax = quadro("Boletim Focus · projeções para 2027", "Inflação prevista sobe; juro previsto cai",
                 "Mediana do mercado para 2027: semana anterior x Focus de 21/12/2026, em %.", "", area=(0.06, 0.12, 0.40, 0.58))
ax2 = fig.add_axes((0.56, 0.12, 0.38, 0.58))
ax.axhline(4.5, color=VERMELHO, lw=1.5, ls=(0, (4, 3)))
ax.text(-0.75, 4.38, "teto da meta: 4,5%", ha="left", va="top", fontsize=15, color=VERMELHO)
ax.plot([0, 1], [5.32, 5.38], color=VERMELHO, lw=7, solid_capstyle="round")
ax.scatter([0], [5.32], s=260, color=CINZA, zorder=3); ax.scatter([1], [5.38], s=360, color=VERMELHO, zorder=3)
ax.text(-0.07, 5.32, "5,32%", ha="right", va="center", fontsize=19, color=APAGADO, weight="bold")
ax.text(1.07, 5.42, "5,38%", ha="left", va="bottom", fontsize=24, color=VERMELHO, weight="bold")
ax.text(-0.75, 6.15, "IPCA de 2027", ha="left", va="center", fontsize=19, color=TINTA, weight="bold")
ax.set_xlim(-0.75, 1.75); ax.set_ylim(4.0, 6.3)
ax2.plot([0, 1], [13.0, 12.75], color=AZUL, lw=7, solid_capstyle="round")
ax2.scatter([0], [13.0], s=260, color=CINZA, zorder=3); ax2.scatter([1], [12.75], s=360, color=AZUL, zorder=3)
ax2.text(-0.07, 13.0, "13%", ha="right", va="center", fontsize=19, color=APAGADO, weight="bold")
ax2.text(1.13, 12.75, "12,75%", ha="left", va="center", fontsize=24, color=AZUL, weight="bold")
ax2.text(-0.75, 13.45, "Selic no fim de 2027", ha="left", va="center", fontsize=19, color=TINTA, weight="bold")
ax2.set_xlim(-0.75, 1.75); ax2.set_ylim(12.25, 13.55)
for a in (ax, ax2):
    limpar(a); a.set_yticks([]); a.set_xticks([0, 1]); a.set_xticklabels(["antes", "21/12"], fontsize=15)
salvar(fig, "2026-12-22-1")

# 2) REFORMA — linha do tempo de passos, com o "hoje" marcado
P = [("18/12", "STF nega\nsuspensão\npor 7 a 3", CINZA, APAGADO), ("21/12", "Toffoli\nhomologa\no acordo", CINZA, APAGADO),
     ("hoje, 22/12", "plenário\nvirtual até\nas 18h", TINTA, TINTA), ("1º/1 a 28/2", "valem as\nregras de\n2026", CINZA, APAGADO),
     ("1º/3/2027", "começa a\ncobrança de\nCBS e IBS", AZUL, AZUL)]
fig, ax = quadro("Reforma tributária", "Cobrança fica para 1º de março de 2027",
                 "Passos do acordo homologado no STF (etapas, sem escala de tempo).", "", area=(0.05, 0.10, 0.90, 0.62))
ax.plot([0, 4], [0, 0], color=CLARO, lw=8, zorder=1); ax.plot([3, 4], [0, 0], color=AZUL, lw=8, zorder=2)
for i, (q, t, cor, ct) in enumerate(P):
    ax.scatter([i], [0], s=700 if i == 4 else 380, color=cor, zorder=3)
    ax.text(i, 0.22, q, ha="center", va="bottom", fontsize=17 if i == 4 else 15, color=ct, weight="bold")
    ax.text(i, -0.22, t, ha="center", va="top", fontsize=15, color=ct, linespacing=1.25, weight="bold" if i == 4 else "normal")
ax.set_xlim(-0.55, 4.55); ax.set_ylim(-1.35, 0.7); limpar(ax); ax.set_xticks([]); ax.set_yticks([])
salvar(fig, "2026-12-22-2")

# 3) IBOVESPA — linha com fases: queda até 15/12 e quatro altas
F = [(30, 11, 178348), (1, 12, 174631), (2, 12, 172625), (3, 12, 170703), (4, 12, 170284), (7, 12, 168867), (8, 12, 167726),
     (9, 12, 168112), (10, 12, 165566), (11, 12, 165174), (14, 12, 163550), (15, 12, 162466), (16, 12, 163610),
     (17, 12, 165026), (18, 12, 165061), (21, 12, 167388)]
X = [dt.date(2026, m, d) for d, m, _ in F]; Y = [v for *_, v in F]
assert all(b > a for a, b in zip(Y[-5:], Y[-4:])) and round((Y[-1] / Y[-2] - 1) * 100, 2) == 1.41
assert round((Y[-1] - Y[11]) / (Y[0] - Y[11]) * 100) == 31 and round((Y[-1] / Y[0] - 1) * 100, 2) == -6.15
fig, ax = quadro("Ibovespa · fechamento diário", "Quatro altas devolvem 31% da perda do mês",
                 "Pontos no fechamento, de 30/11 a 21/12/2026.", "", area=(0.06, 0.15, 0.88, 0.57))
ax.plot(X[:12], Y[:12], color=CINZA, lw=5, solid_capstyle="round")
ax.plot(X[11:], Y[11:], color=AZUL, lw=8, solid_capstyle="round", zorder=3)
ax.scatter([X[-1]], [Y[-1]], s=260, color=AZUL, zorder=4)
ax.text(X[0], 179100, "178.348", ha="left", va="bottom", fontsize=21, color=APAGADO, weight="bold")
ax.text(X[11], 161500, "162.466", ha="center", va="top", fontsize=20, color=APAGADO, weight="bold")
ax.text(dt.datetime(2026, 12, 21, 12), 167388, "167.388", ha="left", va="center", fontsize=26, color=AZUL, weight="bold")
ax.text(dt.date(2026, 12, 4), 165600, "30/11 a 15/12:\n−15.882 pontos", ha="center", va="top", fontsize=20, color=APAGADO, weight="bold")
ax.text(dt.date(2026, 12, 17), 172300, "16 a 21/12:\nquatro altas", ha="center", va="bottom", fontsize=22, color=AZUL, weight="bold")
ax.set_xlim(dt.date(2026, 11, 29), dt.date(2026, 12, 25)); ax.set_ylim(158500, 181500)
limpar(ax); TK = [X[0], X[11], X[-1]]
ax.set_xticks(TK); ax.set_xticklabels([x.strftime("%d/%m") for x in TK], fontsize=17); ax.set_yticks([])
salvar(fig, "2026-12-22-3")
