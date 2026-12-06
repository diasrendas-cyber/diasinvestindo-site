"""Gráficos da edição de 06/12/2026. Rodar da raiz: python3 graficos/2026-12-06.py
Todos os números vêm das notícias da edição (conferidas em verificacao/2026-12-06.md)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from grafico import *

# 1) SELIC — linha em degraus com fases anotadas (taxa vigente no fim de cada mês de 2026)
MES = ["Jan", "Fev", "Mar", "Abr", "Mai", "Jun", "Jul", "Ago", "Set", "Out", "Nov"]
SEL = [15, 15, 14.75, 14.5, 14.5, 14.25, 14.25, 14, 13.75, 13.75, 13.75]
fig, ax = quadro("Selic · taxa no fim de cada mês",
                 "Selic parada em 13,75% desde setembro",
                 "% ao ano, jan a nov/2026. Copom decide de novo em 09/12.", "",
                 area=(0.07, 0.14, 0.74, 0.54))
limpar(ax)
x = list(range(len(SEL)))
ax.step(x[:9], SEL[:9], where="post", color=CINZA, lw=3.5)
ax.step(x[8:], SEL[8:], where="post", color=AZUL, lw=5)
ax.text(0, 15.08, "15%", ha="left", va="bottom", fontsize=17, color=APAGADO, weight="bold")
ax.text(4.2, 14.85, "Mar–Set: 5 cortes,\n−1,25 ponto", ha="center", va="bottom", fontsize=15, color=APAGADO)
ax.text(9, 13.98, "Out–Nov: pausa\nem 13,75%", ha="center", va="bottom", fontsize=16, color=AZUL, weight="bold")
ax.set_xticks(x); ax.set_xticklabels(MES, fontsize=12)
ax.set_xlim(-0.3, 10.6); ax.set_ylim(13.3, 15.4); ax.set_yticks([])
fig.text(0.825, 0.42, "09/12:\nmercado\nespera\nmanutenção", fontsize=15, color=TINTA, weight="bold", va="center")
salvar(fig, "2026-12-06-1")

# 2) NVIDIA — linha do tempo dos próximos passos, com o "hoje" marcado
fig, ax = quadro("Nvidia · relatório trimestral à SEC",
                 "Nvidia tem até quarta para entregar balanço",
                 "Datas de 2026. Prazo original do 10-Q era 04/12.", "",
                 area=(0.07, 0.14, 0.86, 0.54))
limpar(ax)
import datetime as dt
E = [(dt.date(2026, 11, 8), "08/11", "Conselho abre\ninvestigação", CINZA, APAGADO),
     (dt.date(2026, 12, 4), "04/12", "Aviso de atraso;\nação cai 7,81%", VERMELHO, VERMELHO),
     (dt.date(2026, 12, 9), "09/12", "Novo prazo\ndo relatório", AZUL, AZUL)]
ax.plot([dt.date(2026, 11, 5), dt.date(2026, 12, 12)], [0, 0], color=CLARO, lw=6, zorder=1)
for i, (d, rot, txt, cor, ct) in enumerate(E):
    ax.scatter([d], [0], s=420, color=cor, zorder=3)
    al = ["center", "right", "left"][i]; dx = [0, -0.6, 0.6][i]
    ax.text(d + dt.timedelta(days=dx), 0.32, rot, ha=al, va="bottom", fontsize=19, color=ct, weight="bold")
    ax.text(d + dt.timedelta(days=dx), -0.3, txt, ha=al, va="top", fontsize=16, color=ct, weight="bold" if i else "normal")
ax.text(dt.date(2026, 12, 6), -0.16, "hoje", ha="center", va="top", fontsize=13, color=APAGADO)
ax.plot([dt.date(2026, 12, 6)] * 2, [-0.1, 0.1], color=APAGADO, lw=2)
ax.set_xlim(dt.date(2026, 11, 2), dt.date(2026, 12, 21)); ax.set_ylim(-1.2, 0.9)
ax.set_xticks([]); ax.set_yticks([])
salvar(fig, "2026-12-06-2")

# 3) TSMC — comparação de duas barras: plano inicial (2020) x novo aporte (04/12/2026)
fig, ax = quadro("TSMC · investimento no Arizona (US$ bilhões)",
                 "Novo aporte é mais de 8 vezes o plano de 2020",
                 "Plano inicial de 2020 e aporte adicional anunciado em 04/12/2026.", "",
                 area=(0.22, 0.14, 0.70, 0.54))
limpar(ax)
ax.barh([1, 0], [12, 100], color=[CINZA, AZUL], height=0.55)
ax.text(13.5, 1, "US$ 12 bi", va="center", fontsize=18, color=APAGADO, weight="bold")
ax.text(98, 0, "US$ 100 bi", va="center", ha="right", fontsize=20, color="white", weight="bold")
ax.set_yticks([1, 0]); ax.set_yticklabels(["2020: plano\ninicial", "04/12/2026:\nnovo aporte"], fontsize=15)
ax.tick_params(axis="y", length=0)
ax.set_xlim(0, 112); ax.set_xticks([]); ax.set_ylim(-0.5, 1.5)
salvar(fig, "2026-12-06-3")

# 4) COGNITION — linha do valor nas rodadas de 2026 (meses em escala real)
fig, ax = quadro("Cognition · valor nas rodadas de 2026",
                 "Cognition triplica de valor desde maio",
                 "Avaliação em cada rodada, em US$ bilhões.", "",
                 area=(0.10, 0.14, 0.70, 0.54))
limpar(ax)
mx = [5, 9, 12]; v = [26, 48, 78]
ax.plot(mx[:2], v[:2], color=CINZA, lw=3.5)
ax.plot(mx[1:], v[1:], color=AZUL, lw=5)
ax.scatter(mx, v, s=[160, 160, 340], color=[CINZA, CINZA, AZUL], zorder=4)
ax.text(5, 26 - 5, "Mai\nUS$ 26 bi", ha="center", va="top", fontsize=16, color=APAGADO)
ax.text(9, 48 - 5, "Set\nUS$ 48 bi", ha="center", va="top", fontsize=16, color=APAGADO)
ax.text(12, 78 + 5, "Dez: US$ 78 bi", ha="right", va="bottom", fontsize=19, color=AZUL, weight="bold")
ax.set_xlim(4, 12.8); ax.set_ylim(0, 100); ax.set_xticks([]); ax.set_yticks([])
fig.text(0.82, 0.42, "3 vezes\no valor\nde maio", fontsize=18, color=AZUL, weight="bold", va="center")
salvar(fig, "2026-12-06-4")
