"""Gráficos da edição de 11/12/2026. Rodar da raiz: python3 graficos/2026-12-11.py
Todos os números vêm das notícias da edição (conferidas em verificacao/2026-12-11.md)."""
import sys, os, datetime as dt
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from grafico import *

# 1) IR SOBRE LCI/LCA — linha do tempo com o "hoje" marcado
fig, ax = quadro("Impostos · renda fixa",
                 "LCI e LCA novas pagam IR de 5% em 2027",
                 "Etapas do projeto aprovado pelo Congresso; títulos emitidos até 31/12/2026 seguem isentos.", "",
                 area=(0.05, 0.12, 0.90, 0.58))
limpar(ax)
EV = [(0, "09/12", "Câmara\naprova\n361 x 122", CINZA, APAGADO),
      (1, "11/12", "Congresso\nconclui;\nvai à sanção", AZUL, AZUL),
      (2, "31/12", "Último dia\nde emissão\nisenta", CINZA, TINTA),
      (3, "01/01/27", "IR de 5%\nnos títulos\nnovos", VERMELHO, VERMELHO),
      (4, "Abr/27", "CSLL de\nbancos 25%,\nCide-Digital", CINZA, APAGADO)]
ax.plot([0, 4], [0, 0], color=CLARO, lw=6, zorder=1)
ax.plot([0, 1], [0, 0], color=CINZA, lw=6, zorder=2)
for x, data, txt, cor, ctxt in EV:
    ax.scatter([x], [0], s=420 if cor != CINZA else 260, color=cor, zorder=4)
    ax.text(x, 0.32, data, ha="center", va="bottom", fontsize=19, color=ctxt, weight="bold")
    ax.text(x, -0.30, txt, ha="center", va="top", fontsize=16, color=ctxt, linespacing=1.15)
ax.text(1, 0.95, "HOJE", ha="center", va="bottom", fontsize=14, color=AZUL, weight="bold")
ax.set_xlim(-0.55, 4.55); ax.set_ylim(-1.3, 1.3)
ax.set_xticks([]); ax.set_yticks([])
salvar(fig, "2026-12-11-1")

# 2) IBOVESPA — linha com eventos (eixo de datas real; fins de semana fora)
PTS = [(dt.date(2026, 11, 26), 176800), (dt.date(2026, 11, 27), 176573), (dt.date(2026, 11, 30), 178348),
       (dt.date(2026, 12, 1), 174631), (dt.date(2026, 12, 2), 172625), (dt.date(2026, 12, 3), 170703),
       (dt.date(2026, 12, 4), 170284), (dt.date(2026, 12, 7), 168867), (dt.date(2026, 12, 8), 167726),
       (dt.date(2026, 12, 9), 168112), (dt.date(2026, 12, 10), 165566)]
fig, ax = quadro("Ibovespa · fechamento por pregão",
                 "Bolsa volta a cair com PEC mais fraca",
                 "Pontos no fechamento, de 26/11 a 10/12/2026.", "",
                 area=(0.07, 0.14, 0.70, 0.54))
limpar(ax)
xs = [d for d, _ in PTS]; ys = [v for _, v in PTS]
ax.plot(xs[:-1], ys[:-1], color=CINZA, lw=3)
ax.scatter(xs[:-1], ys[:-1], s=45, color=CINZA, zorder=3)
ax.plot(xs[-2:], ys[-2:], color=VERMELHO, lw=5)
ax.scatter([xs[-1]], [ys[-1]], s=220, color=VERMELHO, zorder=5)
ax.text(xs[2], ys[2] + 500, "178.348", ha="center", va="bottom", fontsize=16, color=TINTA, weight="bold")
ax.text(xs[-1] - dt.timedelta(days=0.4), ys[-1] - 300, "165.566\n−1,51%", ha="right", va="top", fontsize=17, color=VERMELHO, weight="bold")
ax.annotate("09/12: Copom e Fed\n+0,23%", xy=(xs[-2], ys[-2]), xytext=(dt.date(2026, 12, 7), 174800),
            fontsize=13, color=TINTA, ha="center", arrowprops=dict(arrowstyle="-", color=APAGADO, lw=1))
fig.text(0.80, 0.46, "10/12:\nSenado\naprova PEC\ncom corte\nmenor", fontsize=15, color=VERMELHO, weight="bold", va="center")
ax.set_xlim(dt.date(2026, 11, 25), dt.date(2026, 12, 11)); ax.set_ylim(161500, 180500)
TK = [xs[0], xs[2], xs[6], xs[-1]]
ax.set_xticks(TK); ax.set_xticklabels([d.strftime("%d/%m") for d in TK], fontsize=14)
ax.set_yticks([])
salvar(fig, "2026-12-11-2")

# 3) CPI DOS EUA — distância até a meta de 2% do Fed
fig, ax = quadro("EUA · inflação ao consumidor",
                 "Inflação dos EUA segue longe da meta",
                 "Alta de preços em 12 meses até novembro de 2026, em %, e meta de 2% do Fed.", "",
                 area=(0.10, 0.13, 0.80, 0.58))
limpar(ax)
ax.plot([2.0, 2.0], [-0.6, 1.5], color=APAGADO, lw=2, ls="--")
ax.text(2.0, 1.58, "Meta do Fed\n2%", ha="center", va="bottom", fontsize=16, color=APAGADO, weight="bold")
for y, nome, v in [(1, "Índice cheio", 3.7), (0, "Núcleo (sem\nalimentos e energia)", 2.9)]:
    ax.plot([2.0, v], [y, y], color=VERMELHO_BG if 'VERMELHO_BG' in globals() else CLARO, lw=14, solid_capstyle="butt", zorder=1)
    ax.scatter([v], [y], s=520, color=VERMELHO, zorder=3)
    ax.text(v + 0.12, y, br(v, 1, sufixo="%"), ha="left", va="center", fontsize=26, color=VERMELHO, weight="bold")
    ax.text(1.42, y, nome, ha="right", va="center", fontsize=15, color=TINTA)
    ax.text((2.0 + v) / 2, y - 0.24, "+" + br(v - 2.0, 1) + " ponto", ha="center", va="top", fontsize=13, color=VERMELHO)
ax.set_xlim(0.0, 4.6); ax.set_ylim(-0.6, 2.2)
ax.set_xticks([]); ax.set_yticks([])
salvar(fig, "2026-12-11-3")
