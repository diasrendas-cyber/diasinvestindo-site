"""Gráficos da edição de 05/12/2026. Rodar da raiz: python3 graficos/2026-12-05.py
Todos os números vêm das notícias da edição (conferidas em verificacao/2026-12-05.md)."""
import sys, os, datetime as dt
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from grafico import *

# 1) IBOVESPA — linha com fases anotadas (eixo de datas real): quatro quedas seguidas
PTS = [(dt.date(2026, 11, 26), 176800), (dt.date(2026, 11, 27), 176573), (dt.date(2026, 11, 30), 178348),
       (dt.date(2026, 12, 1), 174631), (dt.date(2026, 12, 2), 172625), (dt.date(2026, 12, 3), 170703),
       (dt.date(2026, 12, 4), 170284)]
fig, ax = quadro("Ibovespa · fechamento por pregão",
                 "Bolsa cai 4 pregões seguidos e perde 4,5%",
                 "Pontos no fechamento, de 26/11 a 04/12/2026.", "",
                 area=(0.07, 0.14, 0.76, 0.54))
limpar(ax)
xs = [d for d, _ in PTS]; ys = [v for _, v in PTS]
ax.plot(xs[:3], ys[:3], color=CINZA, lw=3)
ax.scatter(xs[:3], ys[:3], s=45, color=CINZA, zorder=3)
ax.plot(xs[2:], ys[2:], color=VERMELHO, lw=4)
ax.scatter(xs[3:], ys[3:], s=[80, 80, 80, 200], color=VERMELHO, zorder=5)
ax.text(xs[2], ys[2] + 500, "178.348", ha="center", va="bottom", fontsize=16, color=TINTA, weight="bold")
ax.text(xs[6], ys[6] - 700, "170.284\n−0,25%", ha="center", va="top", fontsize=16, color=VERMELHO, weight="bold")
ax.text(dt.date(2026, 11, 27) + dt.timedelta(hours=12), 172200, "Dezembro: 4 quedas\ncom dúvida fiscal",
        ha="center", va="center", fontsize=15, color=VERMELHO, weight="bold")
ax.set_xlim(dt.date(2026, 11, 25), dt.date(2026, 12, 5)); ax.set_ylim(164000, 180500)
ax.set_xticks(xs); ax.set_xticklabels([d.strftime("%d/%m") for d in xs], fontsize=12)
ax.set_yticks([])
fig.text(0.855, 0.40, "−8.064\npontos\n(−4,52%)", fontsize=15, color=VERMELHO, weight="bold", va="center")
salvar(fig, "2026-12-05-1")

# 2) EMPREGO EUA — linha de 3 meses com a linha do esperado (ponto e alvo no último mês)
MES = ["Set", "Out", "Nov"]; V = [3, 144, -6]
fig, ax = quadro("EUA · vagas criadas por mês",
                 "Emprego nos EUA encolhe em novembro",
                 "Vagas fora do setor agrícola, em milhares (setembro e outubro revisados).", "",
                 area=(0.09, 0.14, 0.70, 0.54))
limpar(ax)
x = [0, 1, 2]
ax.axhline(0, color=APAGADO, lw=1.2)
ax.plot(x[:2], V[:2], color=CINZA, lw=3)
ax.plot(x[1:], V[1:], color=VERMELHO, lw=4)
ax.scatter(x[:2], V[:2], s=60, color=CINZA, zorder=3)
ax.scatter([2], [-6], s=260, color=VERMELHO, zorder=5)
ax.scatter([2], [90], s=260, facecolor="white", edgecolor=APAGADO, lw=2.5, zorder=4)
ax.text(-0.08, 3 + 6, "3 mil", ha="right", va="bottom", fontsize=16, color=APAGADO)
ax.text(1, 144 + 10, "144 mil", ha="center", va="bottom", fontsize=16, color=TINTA, weight="bold")
ax.text(2.12, 90, "Esperado:\n+90 mil", ha="left", va="center", fontsize=15, color=APAGADO)
ax.text(2.12, -12, "Realizado:\n−6 mil", ha="left", va="top", fontsize=17, color=VERMELHO, weight="bold")
ax.set_xticks(x); ax.set_xticklabels(MES, fontsize=15)
ax.set_xlim(-0.45, 2.9); ax.set_ylim(-60, 185); ax.set_yticks([])
fig.text(0.81, 0.42, "Desemprego:\n4,1% → 4,0%", fontsize=15, color=TINTA, va="center")
salvar(fig, "2026-12-05-2")

# 4) ANTHROPIC — inclinação: preço do IPO x fechamento de 03/12
fig, ax = quadro("Anthropic · preço da ação (US$)",
                 "Ação sobe 46% desde o IPO",
                 "Preço do IPO (novembro) e fechamento de 03/12/2026, em US$.", "",
                 area=(0.12, 0.14, 0.62, 0.54))
limpar(ax)
ax.plot([0, 1], [83, 121.04], color=AZUL, lw=5)
ax.scatter([0], [83], s=260, color=CINZA, zorder=4)
ax.scatter([1], [121.04], s=320, color=AZUL, zorder=5)
ax.text(-0.06, 83, "IPO\nUS$ 83,00", ha="right", va="center", fontsize=17, color=APAGADO)
ax.text(1.06, 121.04, "03/12\nUS$ 121,04", ha="left", va="center", fontsize=19, color=AZUL, weight="bold")
ax.text(0.5, 108, "+46%", ha="right", va="bottom", fontsize=26, color=AZUL, weight="bold")
ax.set_xlim(-0.45, 1.45); ax.set_ylim(70, 132); ax.set_xticks([]); ax.set_yticks([])
fig.text(0.79, 0.42, "Entra no\nNasdaq-100\nem 21/12", fontsize=17, color=TINTA, weight="bold", va="center")
salvar(fig, "2026-12-05-4")
