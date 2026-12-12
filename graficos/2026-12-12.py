"""Gráficos da edição de 12/12/2026. Rodar da raiz: python3 graficos/2026-12-12.py
Todos os números vêm das notícias da edição (conferidos em verificacao/2026-12-12.md)."""
import sys, os, datetime as dt
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from grafico import *

# 1) IPCA — faixa da meta (12 meses) + mês
fig, ax = quadro("IPCA · novembro de 2026",
                 "Inflação em 12 meses fura o teto",
                 "IPCA acumulado em 12 meses até novembro, em %, e a faixa da meta (piso, meta e teto).", "",
                 area=(0.50, 0.10, 0.45, 0.63))
banda_meta(ax, 4.82, "4,82%", ymin=0.5, ymax=5.8)
fig.text(0.05, 0.62, "No mês", fontsize=14, color=APAGADO, weight="semibold")
fig.text(0.05, 0.47, "0,36%", fontsize=44, color=TINTA, weight="bold")
fig.text(0.05, 0.38, "em novembro", fontsize=14, color=TINTA)
fig.text(0.05, 0.25, "Outubro: 0,14%", fontsize=14, color=APAGADO)
fig.text(0.05, 0.18, "Alimentos: +1,70%", fontsize=14, color=VERMELHO, weight="bold")
salvar(fig, "2026-12-12-1")

# 2) PEC DO AJUSTE FISCAL — inclinação antes x depois
fig, ax = quadro("Ajuste fiscal · PEC aprovada em 11/12",
                 "Economia de 2027 cai para R$ 70 bi",
                 "Economia estimada pelo governo para 2027, em R$ bilhões, antes e depois das mudanças na Câmara.", "",
                 area=(0.15, 0.12, 0.70, 0.60))
ax.plot([0, 1], [78.4, 70], color=VERMELHO, lw=4)
ax.scatter([0], [78.4], s=500, color=CINZA, zorder=3)
ax.scatter([1], [70], s=500, color=VERMELHO, zorder=3)
ax.text(-0.10, 78.4, "R$ 78,4 bi", ha="right", va="center", fontsize=24, color=APAGADO, weight="bold")
ax.text(1.10, 70, "R$ 70 bi", ha="left", va="center", fontsize=26, color=VERMELHO, weight="bold")
ax.text(0, 81.2, "Proposta original", ha="center", fontsize=15, color=APAGADO)
ax.text(1, 72.8, "Texto aprovado", ha="center", fontsize=15, color=TINTA, weight="bold")
ax.text(0.5, 76.6, "−R$ 8,4 bi", ha="left", va="bottom", fontsize=20, color=VERMELHO, weight="bold")
ax.set_xlim(-0.55, 1.55); ax.set_ylim(66, 84)
ax.set_xticks([]); ax.set_yticks([])
salvar(fig, "2026-12-12-2")

# 3) IBOVESPA — linha com fases (eixo de datas real; fins de semana fora)
PTS = [(dt.date(2026, 11, 30), 178348), (dt.date(2026, 12, 1), 174631), (dt.date(2026, 12, 2), 172625),
       (dt.date(2026, 12, 3), 170703), (dt.date(2026, 12, 4), 170284), (dt.date(2026, 12, 7), 168867),
       (dt.date(2026, 12, 8), 167726), (dt.date(2026, 12, 9), 168112), (dt.date(2026, 12, 10), 165566),
       (dt.date(2026, 12, 11), 165174)]
fig, ax = quadro("Ibovespa · fechamento diário",
                 "Ibovespa perde 7,4% em dezembro",
                 "Pontos no fechamento, de 30/11 a 11/12/2026.", "",
                 area=(0.07, 0.13, 0.86, 0.58))
xs = [p[0] for p in PTS]; ys = [p[1] for p in PTS]
ax.axvspan(dt.date(2026, 12, 4), dt.date(2026, 12, 11), color=VERMELHO_BG, lw=0)
ax.plot(xs[:5], ys[:5], color=CINZA, lw=3.5)
ax.plot(xs[4:], ys[4:], color=VERMELHO, lw=4)
ax.scatter([xs[0], xs[-1]], [ys[0], ys[-1]], s=160, color=[CINZA, VERMELHO], zorder=3)
ax.text(xs[0], ys[0] + 700, "178.348", ha="left", va="bottom", fontsize=17, color=TINTA, weight="bold")
ax.text(xs[-1], ys[-1] - 900, "165.174", ha="right", va="top", fontsize=19, color=VERMELHO, weight="bold")
ax.text(dt.date(2026, 12, 5), 177300, "Semana: −3,0%", ha="left", fontsize=17, color=VERMELHO, weight="bold")
ax.text(dt.date(2026, 12, 5), 175600, "pacote fiscal e Copom no radar", ha="left", fontsize=13, color=TINTA)
ax.text(dt.date(2026, 11, 30), 166500, "1ª semana:\n−4,5%", ha="left", fontsize=15, color=APAGADO, weight="bold")
ax.set_xlim(dt.date(2026, 11, 29), dt.date(2026, 12, 12)); ax.set_ylim(161000, 181500)
TK = [xs[0], xs[4], xs[-1]]
ax.set_xticks(TK); ax.set_xticklabels([d.strftime("%d/%m") for d in TK], fontsize=14)
ax.set_yticks([])
salvar(fig, "2026-12-12-3")
