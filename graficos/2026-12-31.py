"""Gráficos da edição de 31/12/2026. Rodar da raiz: python3 graficos/2026-12-31.py
Todos os números vêm das notícias da edição (conferidas em verificacao/2026-12-31.md)."""
import sys, os, datetime as dt
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from grafico import *
import matplotlib
import matplotlib.dates as mdates

def moldura(chapeu, titulo, sub):
    fig, ax = quadro(chapeu, titulo, sub, "")
    ax.remove()
    return fig

# 1) IBOVESPA — linha com eventos (pontos conferidos, ligados por tracejado)
fig = moldura("Bolsa · Ibovespa em 2026",
              "Bolsa chegou perto de +30% e fechou com +4,3%",
              "Fechamentos em pontos: fim de 2025, recorde de 9/10, 30/11 e último pregão (30/12).")
ax = fig.add_axes([0.07, 0.14, 0.80, 0.55])
limpar(ax)
d = [dt.date(2025, 12, 30), dt.date(2026, 10, 9), dt.date(2026, 11, 30), dt.date(2026, 12, 30)]
v = [161125, 209067, 178348, 168104]
ax.set_xlim(dt.date(2025, 12, 1), dt.date(2027, 1, 31)); ax.set_ylim(150000, 222000)
ax.axhline(161125, color=CLARO, lw=1, ls=":")
ax.plot(d, v, color=CINZA, lw=1.6, ls="--")
ax.scatter(d[:3], v[:3], s=60, color=CINZA, zorder=3)
ax.scatter([d[3]], [v[3]], s=110, color=AZUL, zorder=4)
ax.text(d[0], v[0] + 3000, "161.125\nfim de 2025", fontsize=11, color=APAGADO, va="bottom")
ax.text(d[1] - dt.timedelta(days=8), v[1] + 2500, "recorde: 209.067 (9/out)\nquase +30% no ano", fontsize=11, color=TINTA, ha="right", va="bottom")
ax.annotate("26/out: -13,88% em um\npregão, após o 2º turno", xy=(dt.date(2026, 10, 26), 192000),
            xytext=(dt.date(2026, 6, 1), 182000), fontsize=11, color=VERMELHO, ha="center",
            arrowprops=dict(arrowstyle="->", color=VERMELHO, lw=1.2))
ax.text(d[2], v[2] + 4000, "178.348\n(30/nov)", fontsize=10, color=APAGADO, ha="center", va="bottom")
ax.text(d[3] + dt.timedelta(days=6), v[3] - 1500, "168.104\n+4,33%", fontsize=14, color=AZUL, weight="bold", va="top")
ax.set_yticks([]); ax.xaxis.set_major_locator(mdates.MonthLocator(bymonth=[1, 4, 7, 10]))
ax.xaxis.set_major_formatter(mdates.DateFormatter("%m/%Y"))
ax.tick_params(colors=APAGADO, labelsize=10)
salvar(fig, "2026-12-31-1")

# 2) RANKING — barras ordenadas
fig = moldura("Investimentos · retorno em 2026",
              "Bolsa rendeu menos que a poupança em 2026",
              "Retorno bruto no ano, até 30/12, sem impostos e taxas.")
ax = fig.add_axes([0.20, 0.12, 0.70, 0.60])
limpar(ax)
itens = [("CDI", 13.95, "quase 14%"), ("Poupança", 8.29, "8,29%"), ("Ibovespa", 4.33, "4,33%"),
         ("IFIX", -3.97, "-3,97%"), ("Small Caps", -12.52, "-12,52%"), ("Bitcoin", -42.17, "-42,17%")]
ax.set_xlim(-58, 22); ax.set_ylim(len(itens) - 0.4, -0.6)
for i, (r, val, lab) in enumerate(itens):
    cor = AZUL if r == "Ibovespa" else (APAGADO if r == "Poupança" else CINZA)
    ax.barh(i, val, height=0.62, color=cor)
    x = val + (0.8 if val >= 0 else -0.8)
    ax.text(x, i, lab, va="center", ha="left" if val >= 0 else "right", fontsize=13,
            color=AZUL if r == "Ibovespa" else TINTA, weight="bold" if r in ("Ibovespa", "Poupança") else "normal")
ax.axvline(0, color=TINTA, lw=0.8)
ax.set_yticks(range(len(itens))); ax.set_yticklabels([i[0] for i in itens], fontsize=13)
ax.get_yticklabels()[2].set_color(AZUL); ax.get_yticklabels()[2].set_weight("bold")
ax.set_xticks([])
salvar(fig, "2026-12-31-2")

# 3) DÍVIDA — inclinação antes x depois
fig = moldura("Fiscal · dívida bruta do governo geral",
              "Dívida bruta sobe 4,6 pontos em um ano",
              "Em % do PIB. Novembro de 2026: maior nível desde março de 2021.")
ax = fig.add_axes([0.10, 0.12, 0.55, 0.60])
limpar(ax)
ax.set_xlim(-0.5, 1.5); ax.set_ylim(77, 85.5)
ax.plot([0, 1], [79.0, 83.6], color=VERMELHO, lw=2.4)
ax.scatter([0], [79.0], s=90, color=CINZA, zorder=3)
ax.scatter([1], [83.6], s=130, color=VERMELHO, zorder=4)
ax.scatter([1], [83.3], s=40, color=CINZA, zorder=3)
ax.text(-0.08, 79.0, "79,0%", ha="right", va="center", fontsize=15, color=APAGADO)
ax.text(1.08, 83.75, "83,6%", ha="left", va="center", fontsize=18, color=VERMELHO, weight="bold")
ax.text(1.08, 83.05, "out/26: 83,3%", ha="left", va="center", fontsize=10, color=APAGADO)
ax.set_xticks([0, 1]); ax.set_xticklabels(["nov/2025", "nov/2026"], fontsize=13)
ax.tick_params(colors=APAGADO, length=0); ax.set_yticks([])
fig.text(0.70, 0.55, "Em novembro, a dívida\nsubiu 0,3 ponto:", fontsize=12, color=TINTA, weight="bold", va="top")
fig.text(0.70, 0.44, "juros  +0,7\ncâmbio  +0,1\ncrescimento do PIB  -0,5", fontsize=12, color=APAGADO, va="top", linespacing=1.6)
salvar(fig, "2026-12-31-3")
