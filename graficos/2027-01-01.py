"""Gráficos da edição de 01/01/2027. Rodar da raiz: python3 graficos/2027-01-01.py
Todos os números vêm das notícias da edição (conferidas em verificacao/2027-01-01.md)."""
import sys, os, datetime as dt
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from grafico import *
import matplotlib.dates as mdates

def moldura(chapeu, titulo, sub):
    fig, ax = quadro(chapeu, titulo, sub, "")
    ax.remove()
    return fig

# 1) SALÁRIO MÍNIMO — escada: 2026 -> inflação (INPC) -> ganho real (2,5%) = 2027
fig = moldura("Economia · salário mínimo",
              "Mínimo ganha R$ 122 e 2,5% acima da inflação",
              "Valor mensal em R$. Regra: INPC em 12 meses até nov/2026 + PIB de 2025.")
ax = fig.add_axes([0.08, 0.13, 0.84, 0.56])
limpar(ax)
base, infl, fim = 1621.0, 1621 * 1.0489, 1743.0   # 1.700,27; 1.742,77 arredondado a 1.743
ax.set_xlim(-0.5, 2.6); ax.set_ylim(1560, 1790)
ax.plot([0, 1], [base, infl], color=CINZA, lw=3)
ax.plot([1, 2], [infl, fim], color=AZUL, lw=4)
ax.scatter([0, 1], [base, infl], s=110, color=CINZA, zorder=3)
ax.scatter([2], [fim], s=170, color=AZUL, zorder=4)
ax.text(0, base - 12, "R$ 1.621", ha="center", va="top", fontsize=17, color=TINTA)
ax.text(0.5, (base + infl) / 2 + 8, "+4,89% pela\ninflação (INPC)", ha="right", va="bottom", fontsize=13, color=APAGADO)
ax.text(1.5, (infl + fim) / 2 + 8, "+2,5% de\nganho real", ha="right", va="bottom", fontsize=14, color=AZUL, weight="bold")
ax.text(2, fim + 12, "R$ 1.743", ha="center", va="bottom", fontsize=20, color=AZUL, weight="bold")
ax.set_xticks([0, 1, 2]); ax.set_xticklabels(["2026", "após a inflação", "2027"], fontsize=13)
ax.tick_params(colors=APAGADO, length=0); ax.set_yticks([])
salvar(fig, "2027-01-01-1")

# 2) REFORMA TRIBUTÁRIA — linha do tempo com o "hoje" marcado
fig = moldura("Negócios · reforma tributária do consumo",
              "Novos tributos só começam em 1º de março",
              "Cronograma após o acordo homologado no STF em 21/12/2026.")
ax = fig.add_axes([0.06, 0.14, 0.88, 0.56])
ax.axis("off")
D = lambda a, m, d: mdates.date2num(dt.date(a, m, d))
ax.set_xlim(D(2026, 9, 1), D(2033, 12, 31)); ax.set_ylim(-1, 1)
ax.plot([D(2026, 11, 1), D(2033, 9, 1)], [0, 0], color=CINZA, lw=3)
ax.plot([D(2027, 1, 1), D(2027, 3, 1)], [0, 0], color=AZUL, lw=7, solid_capstyle="butt")
eventos = [
    (D(2027, 1, 1), "HOJE, 1º/jan", "PIS, Cofins e\nIPI seguem", -1, VERMELHO),
    (D(2027, 3, 1), "1º/mar/2027", "começam CBS, IBS\ne Imposto Seletivo", 1, AZUL),
    (D(2029, 1, 1), "2029", "ICMS e ISS\ncomeçam a cair", -1, APAGADO),
    (D(2033, 1, 1), "2033", "ICMS e ISS\nsão extintos", 1, APAGADO),
]
for x, quando, oque, lado, cor in eventos:
    ax.scatter([x], [0], s=150 if cor != APAGADO else 90, color=cor, zorder=4)
    y = 0.16 * lado
    ax.plot([x, x], [0, y * 0.8], color=cor, lw=1)
    if lado > 0:
        ax.text(x, y + 0.02, oque, ha="left", va="bottom", fontsize=13, color=TINTA)
        ax.text(x, y + 0.36, quando, ha="left", va="bottom", fontsize=15, color=cor, weight="bold")
    else:
        ax.text(x, y - 0.02, quando, ha="left", va="top", fontsize=15, color=cor, weight="bold")
        ax.text(x, y - 0.21, oque, ha="left", va="top", fontsize=13, color=TINTA)
salvar(fig, "2027-01-01-2")

# 3) WALL STREET — barras ordenadas, S&P 500 em destaque
fig = moldura("Mercados · bolsas dos EUA em 2026",
              "S&P 500 sobe 6,1%, menor alta desde 2022",
              "Variação no ano, em %, até o fechamento de 31/12/2026.")
ax = fig.add_axes([0.17, 0.16, 0.45, 0.50])
limpar(ax)
itens = [("S&P 500", 6.1, "+6,1%"), ("Nasdaq", 5.4, "+5,4%"), ("Dow Jones", 3.0, "+3%")]
ax.set_xlim(0, 8); ax.set_ylim(len(itens) - 0.4, -0.6)
for i, (r, v, lab) in enumerate(itens):
    cor = AZUL if i == 0 else CINZA
    ax.barh(i, v, height=0.6, color=cor)
    ax.text(v + 0.15, i, lab, va="center", fontsize=16, color=AZUL if i == 0 else TINTA, weight="bold" if i == 0 else "normal")
ax.set_yticks(range(3)); ax.set_yticklabels([x[0] for x in itens], fontsize=14)
ax.get_yticklabels()[0].set_color(AZUL); ax.get_yticklabels()[0].set_weight("bold")
ax.set_xticks([])
fig.text(0.67, 0.62, "Nos três anos anteriores,\no S&P 500 subiu mais\nde 10% em cada um.", fontsize=14, color=TINTA, va="top", linespacing=1.4)
fig.text(0.67, 0.38, "31/12: quarta queda seguida,\n-0,9%, a 7.265,61 pontos.", fontsize=13, color=APAGADO, va="top", linespacing=1.4)
salvar(fig, "2027-01-01-3")

# 4) CHIPS — número grande
fig = moldura("Tecnologia · lei de exportação de chips",
              "Multa máxima por infração sobe 4 vezes",
              "Multa civil máxima nos EUA, em dólares, por infração.")
fig.text(0.07, 0.60, "antes: US$ 300 mil", fontsize=30, color=CINZA, va="center", weight="bold")
fig.text(0.07, 0.43, "US$ 1,2 milhão", fontsize=62, color=AZUL, va="center", weight="bold")
fig.text(0.07, 0.265, "a partir de 1º/1/2027", fontsize=18, color=AZUL, va="center")
fig.text(0.07, 0.17, "Prazo para punir violações também dobra: de 5 para 10 anos.", fontsize=15, color=TINTA, va="center")
salvar(fig, "2027-01-01-4")
