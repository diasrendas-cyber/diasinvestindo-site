"""Gráficos da edição de 04/12/2026. Rodar da raiz: python3 graficos/2026-12-04.py
Todos os números vêm das notícias da edição (conferidas em verificacao/2026-12-04.md)."""
import sys, os, datetime as dt
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from grafico import *

# 1) IBOVESPA — linha com fases anotadas (eixo de datas real): três quedas seguidas
PTS = [(dt.date(2026, 11, 26), 176800), (dt.date(2026, 11, 27), 176573), (dt.date(2026, 11, 30), 178348),
       (dt.date(2026, 12, 1), 174631), (dt.date(2026, 12, 2), 172625), (dt.date(2026, 12, 3), 170703)]
fig, ax = quadro("Ibovespa · fechamento por pregão",
                 "Bolsa perde 4,3% em três pregões",
                 "Pontos no fechamento, de 26/11 a 03/12/2026.", "",
                 area=(0.07, 0.14, 0.78, 0.54))
limpar(ax)
xs = [d for d, _ in PTS]; ys = [v for _, v in PTS]
ax.plot(xs[:3], ys[:3], color=CINZA, lw=3)
ax.scatter(xs[:3], ys[:3], s=45, color=CINZA, zorder=3)
ax.plot(xs[2:], ys[2:], color=VERMELHO, lw=4)
ax.scatter(xs[3:], ys[3:], s=[80, 80, 180], color=VERMELHO, zorder=5)
ax.text(xs[0], ys[0] + 500, "176.800", ha="center", va="bottom", fontsize=13, color=APAGADO)
ax.text(xs[2], ys[2] + 500, "178.348", ha="center", va="bottom", fontsize=16, color=TINTA, weight="bold")
ax.text(xs[5], ys[5] - 700, "170.703\n−1,11%", ha="center", va="top", fontsize=16, color=VERMELHO, weight="bold")
ax.text(dt.date(2026, 11, 27) + dt.timedelta(hours=6), 172300, "Dez: PIB fraco, indústria\nem queda e dúvida fiscal",
        ha="center", va="center", fontsize=14, color=VERMELHO, weight="bold")
ax.set_xlim(dt.date(2026, 11, 25), dt.date(2026, 12, 4)); ax.set_ylim(167500, 180500)
ax.set_xticks(xs); ax.set_xticklabels([d.strftime("%d/%m") for d in xs], fontsize=12)
ax.set_yticks([])
fig.text(0.865, 0.40, "−7.645\npontos\n(−4,29%)", fontsize=15, color=VERMELHO, weight="bold", va="center")
salvar(fig, "2026-12-04-1")

# 2) INDÚSTRIA — barras divergentes por categoria (out ante set); destaque nos duráveis
fig, ax = quadro("Indústria · outubro de 2026",
                 "Duráveis puxam a indústria para baixo",
                 "Variação de outubro ante setembro de 2026, em %.", "",
                 area=(0.30, 0.14, 0.42, 0.54))
limpar(ax)
SET = [("Bens duráveis", -2.6, VERMELHO, VERMELHO), ("Bens de capital", -0.8, CINZA, APAGADO),
       ("Intermediários", -0.2, CINZA, APAGADO), ("Semi e não duráveis", 0.4, CINZA, APAGADO),
       ("Indústria geral", -0.2, TINTA, TINTA)]
for i, (nome, v, cor, ct) in enumerate(SET):
    y = len(SET) - 1 - i
    ax.barh(y, v, height=0.55, color=cor)
    lab = br(v, 1, sufixo="%") if v < 0 else "+" + br(v, 1, sufixo="%")
    ax.text(v + (0.06 if v >= 0 else -0.06), y, lab, ha="left" if v >= 0 else "right", va="center",
            fontsize=17, color=ct, weight="bold")
ax.axvline(0, color=APAGADO, lw=1.2)
ax.set_yticks(range(len(SET) - 1, -1, -1)); ax.set_yticklabels([s[0] for s in SET], fontsize=16)
ax.set_xlim(-4.1, 1.1); ax.set_ylim(-0.6, len(SET) - 0.4); ax.set_xticks([])
fig.text(0.76, 0.50, "Perda desde\nmaio: −4,5%", fontsize=16, color=VERMELHO, weight="bold", va="center")
fig.text(0.76, 0.33, "Abaixo do nível\npré-pandemia", fontsize=15, color=TINTA, va="center")
salvar(fig, "2026-12-04-2")

# 3) AUXÍLIO-DESEMPREGO EUA — ponto e alvo: semana anterior, esperado e realizado
fig, ax = quadro("EUA · pedidos de auxílio-desemprego",
                 "Pedidos caem ao menor nível desde 1969",
                 "Pedidos iniciais por semana, em milhares. Semana até 28/11/2026.", "",
                 area=(0.08, 0.16, 0.84, 0.46))
limpar(ax)
ax.plot([175, 200], [0, 0], color=CLARO, lw=4, zorder=1)
ax.scatter([191], [0], s=320, color=CINZA, zorder=3)
ax.scatter([195], [0], s=320, facecolor="white", edgecolor=APAGADO, lw=2.5, zorder=3)
ax.scatter([181], [0], s=420, color=AZUL, zorder=4)
ax.text(191, 0.28, "191 mil\nsemana anterior", ha="center", va="bottom", fontsize=14, color=APAGADO)
ax.text(195, -0.28, "195 mil\nesperado", ha="center", va="top", fontsize=14, color=APAGADO)
ax.text(181, 0.28, "181 mil\nrealizado", ha="center", va="bottom", fontsize=18, color=AZUL, weight="bold")
ax.annotate("", xy=(181.8, -0.18), xytext=(194.2, -0.18),
            arrowprops=dict(arrowstyle="->", color=AZUL, lw=2.5))
ax.text(188, -0.32, "14 mil abaixo\ndo esperado", ha="center", va="top", fontsize=15, color=AZUL, weight="bold")
ax.set_xlim(175, 200); ax.set_ylim(-1.0, 1.0); ax.set_yticks([]); ax.set_xticks([])
salvar(fig, "2026-12-04-3")
