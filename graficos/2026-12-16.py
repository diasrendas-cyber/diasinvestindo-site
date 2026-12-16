"""Gráficos da edição de 16/12/2026. Rodar da raiz: python3 graficos/2026-12-16.py
Todos os números vêm das notícias da edição (conferidos em verificacao/2026-12-16.md)."""
import sys, os, datetime as dt
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from grafico import *

# 1) JORNADA — degraus 44 > 42 > 40 com as datas das duas etapas
fig, ax = quadro("Fim da escala 6x1",
                 "Jornada cai para 42 horas com o mesmo salário",
                 "Limite de horas de trabalho por semana.", "", area=(0.05, 0.12, 0.90, 0.60))
D1, D2 = dt.date(2026, 12, 16), dt.date(2027, 12, 16)
A, B = dt.date(2026, 7, 1), dt.date(2028, 5, 31)
ax.plot([A, D1], [44, 44], color=CINZA, lw=8, solid_capstyle="butt")
ax.plot([D1, D1], [44, 42], color=CINZA, lw=2.5, ls=(0, (3, 3)))
ax.plot([D1, D2], [42, 42], color=AZUL, lw=10, solid_capstyle="butt")
ax.plot([D2, D2], [42, 40], color=CINZA, lw=2.5, ls=(0, (3, 3)))
ax.plot([D2, B], [40, 40], color=CINZA, lw=8, solid_capstyle="butt")
for x0, x1, y, t, c, f in [(A, D1, 44, "44h", APAGADO, 34), (D1, D2, 42, "42h", AZUL, 48), (D2, B, 40, "40h", APAGADO, 34)]:
    ax.text(x0 + (x1 - x0) / 2, y + 0.25, t, ha="center", va="bottom", fontsize=f, color=c, weight="bold")
ax.text(A + (D1 - A) / 2, 43.7, "até 15/12/2026", ha="center", va="top", fontsize=17, color=APAGADO)
ax.text(D1 + (D2 - D1) / 2, 41.65, "desde 16/12/2026\nduas folgas por semana", ha="center", va="top", fontsize=19, color=AZUL, weight="bold")
ax.text(D2 + (B - D2) / 2, 39.7, "em 16/12/2027", ha="center", va="top", fontsize=17, color=APAGADO)
ax.set_xlim(A, B); ax.set_ylim(38.8, 45.6)
limpar(ax); ax.set_xticks([]); ax.set_yticks([])
salvar(fig, "2026-12-16-1")

# 2) COPOM — projeções do BC contra o teto da meta
fig, ax = quadro("Ata do Copom · 15/12",
                 "BC vê inflação acima do teto até 2027",
                 "Projeções do Banco Central para a inflação em 12 meses, em %.", "", area=(0.05, 0.17, 0.90, 0.56))
X = [dt.date(2026, 12, 31), dt.date(2027, 12, 31), dt.date(2028, 6, 30)]
Y = [5.5, 5.1, 3.6]
L, R = dt.date(2026, 9, 15), dt.date(2028, 11, 20)
ax.axhspan(4.5, 6.5, color=VERMELHO_BG, alpha=.55, lw=0)
ax.axhline(4.5, color=TINTA, lw=2, ls=(0, (4, 3))); ax.axhline(3, color=CINZA, lw=2)
ax.text(L, 4.43, "Teto da meta: 4,5%", va="top", fontsize=17, color=TINTA, weight="bold")
ax.text(L, 2.93, "Meta: 3%", va="top", fontsize=17, color=APAGADO, weight="bold")
ax.plot(X[:2], Y[:2], color=VERMELHO, lw=5); ax.plot(X[1:], Y[1:], color=CINZA, lw=5, zorder=1)
ax.scatter(X[:2], Y[:2], s=260, color=VERMELHO, zorder=3); ax.scatter(X[2:], Y[2:], s=200, color=APAGADO, zorder=3)
ax.text(X[0], 5.66, "5,5%", ha="center", va="bottom", fontsize=30, color=VERMELHO, weight="bold")
ax.text(X[1], 5.26, "5,1%", ha="center", va="bottom", fontsize=30, color=VERMELHO, weight="bold")
ax.text(X[1] - dt.timedelta(days=62), 4.86, "em novembro, era 4,7%", ha="right", va="center", fontsize=17, color=TINTA)
ax.text(X[2] + dt.timedelta(days=16), 3.66, "3,6%", ha="left", va="center", fontsize=26, color=APAGADO, weight="bold")
ax.set_xlim(L, R); ax.set_ylim(2.5, 6.5); limpar(ax)
ax.set_xticks(X); ax.set_xticklabels(["fim de 2026", "fim de 2027", "2º tri 2028"], fontsize=17); ax.set_yticks([])
salvar(fig, "2026-12-16-2")

# 3) IBOVESPA — um quadrado por pregão de dezembro
F = [("30/11", 178348), ("01/12", 174631), ("02/12", 172625), ("03/12", 170703), ("04/12", 170284), ("07/12", 168867),
     ("08/12", 167726), ("09/12", 168112), ("10/12", 165566), ("11/12", 165174), ("14/12", 163550), ("15/12", 162465.66)]
caiu = [b[1] < a[1] for a, b in zip(F, F[1:])]
assert sum(caiu) == 10 and len(caiu) == 11
assert round((F[-1][1] / F[0][1] - 1) * 100, 2) == -8.91 and round((F[0][1] / F[-1][1] - 1) * 100, 1) == 9.8
fig, ax = quadro("Ibovespa · dezembro de 2026",
                 "Bolsa caiu em 10 dos 11 pregões do mês",
                 "Cada quadrado é um pregão, de 01/12 a 15/12.", "", area=(0.05, 0.10, 0.90, 0.62))
for i, (q, (d, _)) in enumerate(zip(caiu, F[1:])):
    ax.add_patch(plt.Rectangle((i + .06, 1.6), .88, 1.25, color=VERMELHO if q else CINZA, lw=0))
    ax.text(i + .5, 2.22, "▼" if q else "▲", ha="center", va="center", fontsize=28, color="white" if q else TINTA)
    ax.text(i + .5, 1.45, d[:2], ha="center", va="top", fontsize=18, color=TINTA if q else APAGADO)
ax.text(.06, .62, "−8,91% no mês", ha="left", va="center", fontsize=34, color=VERMELHO, weight="bold")
ax.text(.06, .12, "menor nível desde 13/01", ha="left", va="center", fontsize=17, color=TINTA)
ax.text(10.94, .62, "+9,8%", ha="right", va="center", fontsize=28, color=APAGADO, weight="bold")
ax.text(10.94, .12, "para voltar a 30/11", ha="right", va="center", fontsize=17, color=APAGADO)
ax.set_xlim(0, 11); ax.set_ylim(-.15, 3)
limpar(ax); ax.set_xticks([]); ax.set_yticks([])
salvar(fig, "2026-12-16-3")
