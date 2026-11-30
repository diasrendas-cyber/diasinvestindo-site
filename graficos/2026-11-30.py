"""Gráficos da edição de 30/11/2026. Rodar da raiz: python3 graficos/2026-11-30.py
Todos os números vêm das notícias da edição (conferidas em verificacao/2026-11-30.md)."""
import sys, os, datetime as dt
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from grafico import *
import matplotlib.dates as mdates
from matplotlib.patches import Rectangle

def moldura(chapeu, titulo, sub):
    fig, ax = quadro(chapeu, titulo, sub, "")
    ax.remove()
    return fig

# 1) FOCUS — IPCA 2026 esperado, semana a semana, contra o teto da meta
FOCUS = [(dt.date(2026, 11, 2), 5.22), (dt.date(2026, 11, 9), 5.22), (dt.date(2026, 11, 16), 5.11),
         (dt.date(2026, 11, 23), 5.15), (dt.date(2026, 11, 30), 5.17)]
TITULO_FOCUS = "Inflação esperada segue acima do teto"
if FOCUS[-1][1] is not None:
    fig, ax = quadro("Boletim Focus · IPCA de 2026",
                     TITULO_FOCUS,
                     "Mediana das projeções do mercado para a inflação de 2026, em %, por semana.", "",
                     area=(0.08, 0.15, 0.80, 0.53))
    limpar(ax)
    xs = [d for d, _ in FOCUS]; ys = [v for _, v in FOCUS]
    ax.axhline(4.5, color=VERMELHO, ls="--", lw=1.3)
    ax.text(xs[0] - dt.timedelta(days=0.6), 4.53, "teto da meta: 4,5%", color=VERMELHO, fontsize=10, va="bottom")
    ax.fill_between([xs[0] - dt.timedelta(days=1), xs[-1] + dt.timedelta(days=1)], 4.5, 5.6, color=VERMELHO_BG, zorder=0)
    ax.plot(xs[:-1], ys[:-1], color=CINZA, lw=3, marker="o", ms=9)
    ax.plot(xs[-2:], ys[-2:], color=VERMELHO, lw=3.5)
    ax.plot(xs[-1], ys[-1], "o", color=VERMELHO, ms=13)
    for i, (d, v) in enumerate(FOCUS):
        ult = i == len(FOCUS) - 1
        ax.text(d, v + 0.07, br(v, 2, sufixo="%"), ha="center", fontsize=13 if ult else 11,
                color=VERMELHO if ult else APAGADO, weight="bold" if ult else "normal")
    ax.set_ylim(4.2, 5.6); ax.set_yticks([])
    ax.set_xlim(xs[0] - dt.timedelta(days=1.5), xs[-1] + dt.timedelta(days=1.5))
    ax.set_xticks(xs); ax.set_xticklabels([d.strftime("%d/%m") for d in xs], fontsize=11)
    salvar(fig, "2026-11-30-1-v2")

# 2) OPEP+ — linha do tempo dos próximos passos
fig = moldura("Petróleo · Opep+", "Cotas de 2027 só em junho",
              "Metas atuais mantidas no 1º trimestre; decisão pode ser antecipada se o mercado permitir.")
ax = fig.add_axes([0.06, 0.14, 0.88, 0.56]); limpar(ax)
d0, d1 = dt.date(2026, 11, 15), dt.date(2027, 6, 30)
ax.set_xlim(d0, d1); ax.set_ylim(-1.3, 1.5)
ax.plot([d0, d1], [0, 0], color=CINZA, lw=3)
ini_t1, fim_t1 = dt.date(2027, 1, 1), dt.date(2027, 3, 31)
ax.add_patch(Rectangle((mdates.date2num(ini_t1), -0.16), mdates.date2num(fim_t1) - mdates.date2num(ini_t1), 0.32, color=CLARO, zorder=1))
ax.text(ini_t1 + (fim_t1 - ini_t1) / 2, -0.42, "1º tri: metas atuais", ha="center", fontsize=11, color=APAGADO, va="top")
eventos = [(dt.date(2026, 11, 29), "29/11", "Reunião termina\nsem cotas de 2027", APAGADO, 1),
           (dt.date(2027, 3, 31), "Fim de março", "Prazo da revisão\nde capacidade", APAGADO, 1),
           (dt.date(2027, 6, 6), "6/6/2027", "Decisão das\ncotas do ano", AZUL, 1)]
for d, quando, porque, cor, lado in eventos:
    ax.plot(d, 0, "o", ms=16 if cor == AZUL else 12, color=cor, zorder=3)
    ax.plot([d, d], [0.15, 0.55], color=cor, lw=1.2)
    ha = "left" if d < dt.date(2027, 1, 1) else ("right" if d > dt.date(2027, 5, 1) else "center")
    ax.text(d, 0.62, quando, ha=ha, fontsize=14, weight="bold", color=TINTA if cor != AZUL else AZUL, va="bottom")
    ax.text(d, 1.05, porque, ha=ha, fontsize=11, color=AZUL if cor == AZUL else APAGADO, va="bottom", linespacing=1.3)
ax.set_xticks([]); ax.set_yticks([])
salvar(fig, "2026-11-30-2-v2")

# 3) CHINA — inclinação outubro x novembro contra a linha de 50
fig, ax = quadro("China · PMI oficial de novembro", "Indústria segue abaixo de 50",
                 "Índices de gerentes de compras, em pontos. Acima de 50 = expansão; abaixo = contração.", "",
                 area=(0.30, 0.13, 0.44, 0.57))
limpar(ax)
series = [("PMI da indústria", 49.3, 49.4, VERMELHO, True),
          ("Produção", 49.8, 50.5, CINZA, False),
          ("Novas encomendas", 49.4, 49.4, CINZA, False),
          ("PMI não industrial", 49.7, 49.7, CINZA, False)]
ax.axhline(50, color=TINTA, ls="--", lw=1.2)
ax.text(1.04, 50.02, "50", color=TINTA, fontsize=11, va="bottom", transform=ax.get_yaxis_transform())
for nome, a, b, cor, dest in series:
    lw = 4 if dest else 2.2
    ax.plot([0, 1], [a, b], color=cor, lw=lw, marker="o", ms=10 if dest else 7, zorder=3 if dest else 2)
dy = {"PMI da indústria": -0.12, "Novas encomendas": 0.07, "PMI não industrial": -0.03, "Produção": 0.0}
dl = {"PMI da indústria": -0.02, "Novas encomendas": 0.07, "PMI não industrial": -0.04, "Produção": 0.05}
for nome, a, b, cor, dest in series:
    c = VERMELHO if dest else APAGADO
    ax.text(-0.04, a + dl[nome], f"{nome}  {br(a, 1)}", ha="right", va="center",
            fontsize=12 if dest else 10.5, color=c, weight="bold" if dest else "normal")
    ax.text(1.04, b + dy[nome], f"{br(b, 1)}  {nome}" if not dest else f"{br(b, 1)}", ha="left", va="center",
            fontsize=13 if dest else 10.5, color=c, weight="bold" if dest else "normal")
ax.set_xlim(-0.02, 1.02); ax.set_ylim(49.0, 50.8)
ax.set_xticks([0, 1]); ax.set_xticklabels(["Outubro", "Novembro"], fontsize=12)
ax.set_yticks([])
ax.text(0.5, 49.1, "2º mês seguido abaixo de 50", ha="center", color=VERMELHO, fontsize=12, weight="bold")
salvar(fig, "2026-11-30-3-v2")

# 4) AGENTES DE IA — grade de quadrados: 0,4% = 1 em cada 250
fig = moldura("Inteligência artificial · comércio eletrônico", "Agentes de IA: 1 em cada 250 compras",
              "Fatia das transações online no mundo feitas por agentes de compras (0,4%).")
ax = fig.add_axes([0.06, 0.12, 0.62, 0.58]); ax.axis("off")
cols, rows = 25, 10
for i in range(cols * rows):
    r, c = divmod(i, cols)
    dest = (r == 0 and c == cols - 1)
    ax.add_patch(Rectangle((c, rows - 1 - r), 0.82, 0.82, color=VERMELHO if dest else CLARO))
ax.set_xlim(-0.2, cols); ax.set_ylim(-0.2, rows); ax.set_aspect("equal")
ax2 = fig.add_axes([0.71, 0.12, 0.26, 0.58]); ax2.axis("off")
ax2.text(0, 0.92, "0,4%", fontsize=40, weight="bold", color=VERMELHO, va="top")
ax2.text(0, 0.62, "das transações\n(e 0,2% do valor)", fontsize=13, color=TINTA, va="top", linespacing=1.3)
ax2.text(0, 0.28, "Shopify: vendas por\nagentes 3,3 vezes\nas de um ano antes", fontsize=11.5, color=APAGADO, va="top", linespacing=1.3)
salvar(fig, "2026-11-30-4-v2")
