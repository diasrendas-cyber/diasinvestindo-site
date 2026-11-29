"""Gráficos da edição de 29/11/2026. Rodar da raiz: python3 graficos/2026-11-29.py
Todos os números vêm das notícias da edição (conferidas em verificacao/2026-11-29.md)."""
import sys, os, datetime as dt
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from grafico import *
import matplotlib
import matplotlib.dates as mdates

def moldura(chapeu, titulo, sub):
    fig, ax = quadro(chapeu, titulo, sub, "")
    ax.remove()
    return fig

# 1) BLACK FRIDAY — inclinação do tíquete médio
fig = moldura("Black Friday · comércio eletrônico",
              "Mais pedidos, mas tíquete médio cai 5,5%",
              "Valor médio por compra na sexta-feira de Black Friday, em reais.")
ax = fig.add_axes([0.12, 0.14, 0.44, 0.56])
limpar(ax)
ax.set_xlim(-0.35, 1.35); ax.set_ylim(505, 562)
antes, agora = 549.83, 519.79
assert abs((agora / antes - 1) * 100 + 5.46) < 0.01
ax.plot([0, 1], [antes, agora], color=VERMELHO, lw=3)
ax.scatter([0], [antes], s=140, color=CINZA, zorder=3)
ax.scatter([1], [agora], s=180, color=VERMELHO, zorder=4)
ax.text(-0.08, antes, br(antes, 2, "R$ "), ha="right", va="center", fontsize=15, color=APAGADO)
ax.text(1.08, agora, br(agora, 2, "R$ "), ha="left", va="center", fontsize=18, color=VERMELHO, weight="bold")
ax.text(1.08, agora - 4.5, "-5,5%", ha="left", va="center", fontsize=14, color=VERMELHO, weight="bold")
ax.set_xticks([0, 1]); ax.set_xticklabels(["2025", "2026"], fontsize=13)
ax.get_xticklabels()[1].set_weight("bold")
ax.tick_params(axis="x", colors=TINTA, length=0)
ax.set_yticks([])
fig.text(0.76, 0.56, "Pedidos", fontsize=13, color=APAGADO)
fig.text(0.76, 0.47, "+10,5%", fontsize=26, color=TINTA, weight="bold")
fig.text(0.76, 0.36, "Faturamento", fontsize=13, color=APAGADO)
fig.text(0.76, 0.27, "+3%", fontsize=26, color=TINTA, weight="bold")
fig.text(0.76, 0.21, "R$ 5,45 bilhões", fontsize=12, color=APAGADO)
salvar(fig, "2026-11-29-1")

# 2) PIB — todas as prévias abaixo de zero
fig = moldura("PIB do 3º trimestre · sai em 2/dez",
              "Todas as prévias apontam PIB negativo",
              "Variação do 3º tri de 2026 sobre o 2º tri, em %.")
ax = fig.add_axes([0.30, 0.14, 0.62, 0.56])
limpar(ax)
dados = [("Monitor do PIB (FGV)", -0.2), ("XP", -0.2), ("Bloomberg Economics", -0.5), ("IBC-Br (Banco Central)", -0.9)]
ax.set_xlim(-1.15, 0.35); ax.set_ylim(-0.6, len(dados) - 0.4)
ax.axvspan(-1.15, 0, color=VERMELHO_BG, lw=0)
ax.axvline(0, color=TINTA, lw=1.4)
ax.text(0.02, len(dados) - 0.55, "zero", fontsize=12, color=TINTA, va="top")
for i, (nome, v) in enumerate(dados):
    cor = VERMELHO if i == len(dados) - 1 else CINZA
    ax.plot([v, 0], [i, i], color=cor, lw=2)
    ax.scatter([v], [i], s=170, color=cor, zorder=3)
    ax.text(v - 0.05, i, br(v, 1, "", "%"), ha="right", va="center", fontsize=15,
            color=cor if cor == VERMELHO else TINTA, weight="bold")
ax.set_yticks(range(len(dados))); ax.set_yticklabels([n for n, _ in dados], fontsize=13)
ax.get_yticklabels()[-1].set_color(VERMELHO); ax.get_yticklabels()[-1].set_weight("bold")
ax.tick_params(axis="y", length=0, colors=TINTA)
ax.set_xticks([])
salvar(fig, "2026-11-29-2")

# 3) ANTHROPIC — linha até a barreira do IPO
fig = moldura("Anthropic · ação na Nasdaq",
              "Ação volta acima do preço do IPO",
              "Fechamento por pregão, em US\\$. Linha tracejada: preço da oferta, US\\$ 83.")
ax = fig.add_axes([0.07, 0.14, 0.80, 0.56])
limpar(ax)
d = [dt.date(2026, 11, x) for x in (19, 20, 23, 24, 25, 27)]
v = [97.17, 88.91, 87.64, 81.9, 82.79, 91.88]
assert abs((91.88 / 82.79 - 1) * 100 - 10.98) < 0.01
ax.set_ylim(76, 102)
ax.set_xlim(dt.date(2026, 11, 18), dt.date(2026, 11, 29))
ax.axhline(83, ls="--", color=APAGADO, lw=1.2)
ax.text(dt.date(2026, 11, 18), 83.5, "IPO: US$ 83", color=APAGADO, fontsize=12, va="bottom")
ax.axvspan(dt.datetime(2026, 11, 23, 12), dt.datetime(2026, 11, 26), color=CLARO, lw=0, alpha=0.6)
ax.text(dt.datetime(2026, 11, 24, 18), 77, "2 pregões\nabaixo do IPO", ha="center", fontsize=11, color=APAGADO)
ax.plot(d[:-1], v[:-1], color=CINZA, lw=2.4)
ax.plot(d[-2:], v[-2:], color=AZUL, lw=3)
ax.scatter(d[:-1], v[:-1], s=30, color=CINZA, zorder=3)
ax.scatter([d[-1]], [v[-1]], s=110, color=AZUL, zorder=4)
ax.text(d[0], v[0] + 1, "US$ 97,17", ha="left", va="bottom", fontsize=12, color=TINTA)
ax.text(dt.datetime(2026, 11, 27, 9), v[-1], "US$ 91,88\n+10,98%", ha="left", va="center",
        fontsize=14, color=AZUL, weight="bold")
ax.set_yticks([])
ax.tick_params(colors=APAGADO, labelsize=11)
ax.set_xticks(d)
ax.xaxis.set_major_formatter(mdates.DateFormatter("%d/nov"))
salvar(fig, "2026-11-29-3")
