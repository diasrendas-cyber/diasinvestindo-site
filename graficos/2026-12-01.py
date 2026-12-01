"""Gráficos da edição de 01/12/2026. Rodar da raiz: python3 graficos/2026-12-01.py
Todos os números vêm das notícias da edição (conferidas em verificacao/2026-12-01.md)."""
import sys, os, datetime as dt
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from grafico import *

# 1) CAGED — inclinação: saldo de outubro de 2025 x outubro de 2026, com texto dos setores
fig, ax = quadro("Emprego · Novo Caged de outubro",
                 "Vagas de outubro caem de 92 mil para 3,3 mil",
                 "Saldo de empregos com carteira (admissões menos desligamentos) no mês de outubro.", "",
                 area=(0.10, 0.13, 0.42, 0.58))
limpar(ax)
antes, agora = 92.1, 3.271
ax.plot([0, 1], [antes, agora], color=VERMELHO, lw=4)
ax.scatter([0], [antes], s=160, color=CINZA, zorder=3)
ax.scatter([1], [agora], s=220, color=VERMELHO, zorder=4)
ax.text(-0.08, antes, "92,1 mil", ha="right", va="center", fontsize=15, color=APAGADO, weight="bold")
ax.text(1.08, agora, "3.271", ha="left", va="center", fontsize=17, color=VERMELHO, weight="bold")
ax.set_xlim(-0.55, 1.55); ax.set_ylim(-8, 105)
ax.set_xticks([0, 1]); ax.set_xticklabels(["out/2025", "out/2026"], fontsize=12)
ax.set_yticks([])
fig.text(0.58, 0.62, "Pior outubro desde 2020", fontsize=13, color=VERMELHO, weight="bold")
fig.text(0.58, 0.52, "Ainda contrataram:", fontsize=11, color=TINTA, weight="bold")
fig.text(0.58, 0.455, "serviços +28,3 mil · comércio +12,6 mil", fontsize=11, color=APAGADO)
fig.text(0.58, 0.36, "Fecharam vagas:", fontsize=11, color=VERMELHO, weight="bold")
fig.text(0.58, 0.295, "construção −15,5 mil · indústria −11,8 mil", fontsize=11, color=APAGADO)
fig.text(0.58, 0.235, "agropecuária −10,4 mil", fontsize=11, color=APAGADO)
salvar(fig, "2026-12-01-1")

# 2) IBOVESPA — linha com eventos (eixo de datas real: 20/11 feriado; 21-22 e 28-29/11 fins de semana)
PTS = [(dt.date(2026, 11, 19), 166376), (dt.date(2026, 11, 23), 164796), (dt.date(2026, 11, 24), 164090),
       (dt.date(2026, 11, 25), 166685), (dt.date(2026, 11, 26), 176800), (dt.date(2026, 11, 27), 176573),
       (dt.date(2026, 11, 30), 178348)]
fig, ax = quadro("Ibovespa · fechamento por pregão",
                 "Bolsa fecha novembro com alta de 6,21%",
                 "Pontos no fechamento, de 19/11 a 30/11/2026. Novembro é o 2º melhor mês do ano.", "",
                 area=(0.07, 0.14, 0.80, 0.54))
limpar(ax)
xs = [d for d, _ in PTS]; ys = [v for _, v in PTS]
ax.plot(xs[:4], ys[:4], color=CINZA, lw=3)
ax.scatter(xs[:4], ys[:4], s=45, color=CINZA, zorder=3)
ax.plot(xs[3:], ys[3:], color=AZUL, lw=4)
ax.scatter(xs[4:6], ys[4:6], s=60, color=AZUL, zorder=4)
ax.scatter([xs[-1]], [ys[-1]], s=170, color=AZUL, zorder=5)
ax.text(xs[0], ys[0] + 900, "166.376", ha="center", va="bottom", fontsize=12, color=APAGADO)
ax.text(xs[2], ys[2] - 900, "164.090", ha="center", va="top", fontsize=12, color=APAGADO)
ax.text(xs[-1], ys[-1] + 1000, "178.348", ha="center", va="bottom", fontsize=16, color=AZUL, weight="bold")
ax.text(dt.date(2026, 11, 21), 161200, "23–24/nov:\nduas quedas", ha="center", fontsize=11, color=APAGADO)
ax.text(dt.date(2026, 11, 23) + dt.timedelta(hours=18), 173500, "26/nov: efeito\nTrabuco, +6,07%",
        ha="center", va="center", fontsize=12, color=AZUL, weight="bold")
ax.text(dt.date(2026, 11, 28) + dt.timedelta(hours=12), 173000, "30/nov:\n+1,01%",
        ha="center", va="center", fontsize=12, color=AZUL, weight="bold")
ax.set_xlim(dt.date(2026, 11, 18), dt.date(2026, 12, 1)); ax.set_ylim(159500, 182500)
ax.set_xticks(xs); ax.set_xticklabels([d.strftime("%d/%m") for d in xs], fontsize=11)
ax.set_yticks([])
salvar(fig, "2026-12-01-2")
