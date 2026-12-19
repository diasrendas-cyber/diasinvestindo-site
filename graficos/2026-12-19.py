"""Gráficos da edição de 19/12/2026. Rodar da raiz: python3 graficos/2026-12-19.py
Todos os números vêm das notícias da edição (conferidos em verificacao/2026-12-19.md)."""
import sys, os, datetime as dt
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from grafico import *

# 1) REFORMA TRIBUTÁRIA — linha do tempo, destaque no que começa agora
assert round(10.5 - 0.1, 1) == 10.4
fig, ax = quadro("Reforma tributária", "Novo imposto começa em 1º de janeiro",
                 "Etapas da troca de tributos sobre o consumo, de 2027 a 2033.", "", area=(0.05, 0.10, 0.90, 0.62))
ax.plot([2027, 2033], [0, 0], color=CINZA, lw=8, solid_capstyle="round", zorder=1)
ax.plot([2027, 2029], [0, 0], color=AZUL, lw=12, solid_capstyle="round", zorder=2)
ax.scatter([2027], [0], s=700, color=AZUL, zorder=3); ax.scatter([2029, 2033], [0, 0], s=330, color=APAGADO, zorder=3)
for x, a, t, c, s, ha in [(2026.8, "2027", "CBS de 10,4%\nsubstitui\nPIS e Cofins", AZUL, 40, "left"),
                      (2029, "2029", "IBS ocupa aos poucos\no lugar de\nICMS e ISS", APAGADO, 30, "left"),
                      (2033.2, "2033", "troca\nconcluída", APAGADO, 30, "right")]:
    ax.text(x, 0.35, a, ha=ha, va="bottom", fontsize=s, color=c, weight="bold")
    ax.text(x, -0.4, t, ha=ha, va="top", fontsize=20 if c == AZUL else 19, color=c, weight="bold" if c == AZUL else "normal", linespacing=1.35)
ax.set_xlim(2026.7, 2033.35); ax.set_ylim(-2.1, 1.5)
limpar(ax); ax.set_xticks([]); ax.set_yticks([])
salvar(fig, "2026-12-19-1")

# 2) MINHA CASA, MINHA VIDA — inclinação: juro antes e depois
assert round(7.66 - 7, 2) == round(8.16 - 7.5, 2) == 0.66
fig, ax = quadro("Minha Casa, Minha Vida", "Juro da classe média cai para 9% ao ano",
                 "Taxa anual do financiamento, antes e depois da decisão de 17/12/2026.", "", area=(0.05, 0.16, 0.90, 0.56))
ax.plot([0, 1], [10, 9], color=AZUL, lw=8, zorder=3); ax.scatter([0, 1], [10, 9], s=300, color=AZUL, zorder=4)
ax.plot([0, 1], [7.66, 7], color=CINZA, lw=5, zorder=2); ax.scatter([0, 1], [7.66, 7], s=200, color=CINZA, zorder=3)
ax.text(-0.06, 10, "10%", ha="right", va="center", fontsize=30, color=AZUL, weight="bold")
ax.text(1.06, 9, "9%", ha="left", va="center", fontsize=44, color=AZUL, weight="bold")
ax.text(-0.06, 7.66, "7,66%", ha="right", va="center", fontsize=24, color=APAGADO, weight="bold")
ax.text(1.06, 7, "7%", ha="left", va="center", fontsize=30, color=APAGADO, weight="bold")
ax.text(0.5, 9.75, "Classe média\n(parte do grupo)", ha="left", va="bottom", fontsize=21, color=AZUL, weight="bold")
ax.text(0.5, 7.5, "Faixa 3, cotistas do FGTS\nrenda de R\\$ 5 mil a R\\$ 7,6 mil", ha="left", va="bottom", fontsize=18, color=APAGADO, weight="bold")
ax.set_xlim(-0.42, 1.42); ax.set_ylim(6.5, 10.9)
limpar(ax); ax.set_xticks([0, 1]); ax.set_xticklabels(["antes", "aprovado"], fontsize=19); ax.set_yticks([])
salvar(fig, "2026-12-19-2")

# 3) DÓLAR — a queda da semana veio quase toda em um dia
X = [dt.date(2026, 12, d) for d in (11, 14, 15, 16, 17, 18)]; Y = [5.750, 5.773, 5.771, 5.777, 5.677, 5.659]
assert round((5.6592 / 5.7503 - 1) * 100, 2) == -1.58 and round((5.6592 / 5.6770 - 1) * 100, 2) == -0.31
fig, ax = quadro("Dólar comercial", "Dólar cai 1,6% na semana, a R$ 5,66",
                 "Fechamento diário, em R$, de 11/12 a 18/12/2026.", "", area=(0.05, 0.14, 0.90, 0.58))
ax.plot(X[:4], Y[:4], color=CINZA, lw=6, solid_capstyle="round", zorder=2)
ax.plot(X[3:], Y[3:], color=AZUL, lw=8, solid_capstyle="round", zorder=3)
ax.scatter([X[0]], [Y[0]], s=200, color=CINZA, zorder=4); ax.scatter([X[-1]], [Y[-1]], s=340, color=AZUL, zorder=4)
ax.text(X[0], 5.738, "5,750", ha="center", va="top", fontsize=25, color=APAGADO, weight="bold")
ax.text(X[3], 5.785, "5,777", ha="center", va="bottom", fontsize=25, color=APAGADO, weight="bold")
ax.text(dt.datetime(2026, 12, 18, 6), 5.659, "5,659", ha="left", va="center", fontsize=38, color=AZUL, weight="bold")
ax.text(dt.datetime(2026, 12, 17, 2), 5.735, "17/12: −1,72%\nem um só dia", ha="left", va="center", fontsize=21, color=AZUL, weight="bold")
ax.set_xlim(dt.datetime(2026, 12, 10, 8), dt.datetime(2026, 12, 20, 4)); ax.set_ylim(5.63, 5.825)
limpar(ax); ax.set_xticks([X[0], X[1], X[3], X[5]]); ax.set_xticklabels(["11/12", "14/12", "16/12", "18/12"], fontsize=17); ax.set_yticks([])
salvar(fig, "2026-12-19-3")
