"""Gráficos da edição de 24/12/2026. Rodar da raiz: python3 graficos/2026-12-24.py
Todos os números vêm das notícias da edição (conferidos em verificacao/2026-12-24.md)."""
import sys, os, datetime as dt
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from grafico import *

# 1) IPCA-15 — faixa da meta: acumulado de 2026 acima do teto
assert round(5.08 - 4.5, 2) == 0.58 and round(0.67 - 0.22, 2) == 0.45
fig, ax = quadro("Inflação · IPCA-15 de dezembro", "Prévia da inflação fecha 2026 acima do teto",
                 "IPCA-15 acumulado em 2026 e a faixa da meta (1,5% a 4,5%).", "", area=(0.08, 0.10, 0.50, 0.62))
banda_meta(ax, 5.08, "5,08%", ymin=0.5, ymax=6.2)
fig.text(0.63, 0.62, "+0,58 p.p.", ha="left", va="center", fontsize=26, color=VERMELHO, weight="bold")
fig.text(0.63, 0.545, "acima do teto de 4,5%", ha="left", va="center", fontsize=14, color=VERMELHO, weight="bold")
fig.text(0.63, 0.40, "Dezembro: +0,67% no mês\nNovembro: +0,22%", ha="left", va="center", fontsize=14, color=APAGADO,
         weight="bold", linespacing=1.5)
fig.text(0.63, 0.27, "Maior alta anual desde 2022", ha="left", va="center", fontsize=13, color=APAGADO)
salvar(fig, "2026-12-24-1")

# 3) IBOVESPA — distância até o fechamento de novembro, com o dia marcado
F = [(30, 11, 178348), (1, 12, 174631), (2, 12, 172625), (3, 12, 170703), (4, 12, 170284), (7, 12, 168867), (8, 12, 167726),
     (9, 12, 168112), (10, 12, 165566), (11, 12, 165174), (14, 12, 163550), (15, 12, 162466), (16, 12, 163610),
     (17, 12, 165026), (18, 12, 165061), (21, 12, 167388), (22, 12, 165945), (23, 12, 166987)]
X = [dt.date(2026, m, d) for d, m, _ in F]; Y = [v for *_, v in F]
assert round((Y[-1] / Y[-2] - 1) * 100, 2) == 0.63 and round((Y[-1] / Y[0] - 1) * 100, 2) == -6.37
fig, ax = quadro("Ibovespa · fechamento diário", "Bolsa sobe 0,63%, mas perde 6,37% no mês",
                 "Pontos no fechamento, de 30/11 a 23/12/2026.", "", area=(0.06, 0.13, 0.80, 0.59))
ax.axhline(Y[0], color=APAGADO, lw=1.5, ls=(0, (4, 3)))
ax.text(dt.date(2026, 12, 9), Y[0] + 500, "fim de novembro: 178.348", ha="center", va="bottom", fontsize=17, color=APAGADO, weight="bold")
ax.fill_between(X, Y, Y[0], color=VERMELHO_BG, zorder=1)
ax.plot(X[:-1], Y[:-1], color=CINZA, lw=5, solid_capstyle="round", zorder=2)
ax.plot(X[-2:], Y[-2:], color=AZUL, lw=8, solid_capstyle="round", zorder=3)
ax.scatter([X[-1]], [Y[-1]], s=280, color=AZUL, zorder=4)
ax.annotate("", xy=(X[-1], Y[-1] + 300), xytext=(X[-1], Y[0] - 300),
            arrowprops=dict(arrowstyle="<->", color=VERMELHO, lw=2.5))
ax.text(dt.datetime(2026, 12, 23, 14), 172800, "−6,37%\nno mês", ha="left", va="center", fontsize=24, color=VERMELHO, weight="bold")
ax.text(dt.datetime(2026, 12, 23, 14), 166000, "166.987\n+0,63%", ha="left", va="top", fontsize=21, color=AZUL, weight="bold")
ax.text(dt.date(2026, 12, 15), 161300, "23/12: equipe de Trabuco\ne prévia da inflação", ha="center", va="top", fontsize=17,
        color=APAGADO, weight="bold")
ax.set_xlim(dt.date(2026, 11, 29), dt.date(2026, 12, 29)); ax.set_ylim(156500, 181500)
limpar(ax); TK = [X[0], X[11], X[-1]]
ax.set_xticks(TK); ax.set_xticklabels([x.strftime("%d/%m") for x in TK], fontsize=17); ax.set_yticks([])
salvar(fig, "2026-12-24-3")
