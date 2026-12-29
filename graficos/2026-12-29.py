"""Gráficos da edição de 29/12/2026. Rodar da raiz: python3 graficos/2026-12-29.py
Todos os números vêm das notícias da edição (conferidos em verificacao/2026-12-29.md).
Notícia 4 (lei de IA da China) fica sem gráfico: não há número que mereça gráfico; ganha caricatura de objeto (Passo 5A)."""
import sys, os, datetime as dt
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from grafico import *

# 1) FOCUS — faixa da meta: IPCA esperado para 2026 acima do teto
assert round(5.21 - 4.5, 2) == 0.71
fig, ax = quadro("Inflação · Boletim Focus de 28/12", "Mercado vê inflação de 2026 acima do teto",
                 "Mediana do IPCA esperado para 2026 e a faixa da meta (1,5% a 4,5%).", "", area=(0.08, 0.10, 0.50, 0.62))
banda_meta(ax, 5.21, "5,21%", ymin=0.5, ymax=6.2)
fig.text(0.63, 0.62, "+0,71 p.p.", ha="left", va="center", fontsize=26, color=VERMELHO, weight="bold")
fig.text(0.63, 0.545, "acima do teto de 4,5%", ha="left", va="center", fontsize=14, color=VERMELHO, weight="bold")
fig.text(0.63, 0.40, "Há 4 semanas: 5,17%\nSemana passada: 5,20%", ha="left", va="center", fontsize=14, color=APAGADO,
         weight="bold", linespacing=1.5)
fig.text(0.63, 0.25, "Para 2027: 5,38%\nPara 2028: 4,10%", ha="left", va="center", fontsize=13, color=APAGADO, linespacing=1.5)
salvar(fig, "2026-12-29-1")

# 2) IBOVESPA — linha do mês com o dia do ataque a Cuba anotado
F = [(30, 11, 178348), (1, 12, 174631), (2, 12, 172625), (3, 12, 170703), (4, 12, 170284), (7, 12, 168867), (8, 12, 167726),
     (9, 12, 168112), (10, 12, 165566), (11, 12, 165174), (14, 12, 163550), (15, 12, 162466), (16, 12, 163610),
     (17, 12, 165026), (18, 12, 165061), (21, 12, 167388), (22, 12, 165945), (23, 12, 166987), (28, 12, 166997)]
X = [dt.date(2026, m, d) for d, m, _ in F]; Y = [v for *_, v in F]
assert round((Y[-1] / Y[-2] - 1) * 100, 2) == 0.01 and round((Y[-1] / Y[0] - 1) * 100, 2) == -6.36
fig, ax = quadro("Ibovespa · fechamento diário", "Bolsa resiste a Cuba, mas perde 6,36% no mês",
                 "Pontos no fechamento, de 30/11 a 28/12/2026.", "", area=(0.06, 0.13, 0.78, 0.59))
ax.axhline(Y[0], color=APAGADO, lw=1.5, ls=(0, (4, 3)))
ax.text(dt.date(2026, 12, 9), Y[0] + 500, "fim de novembro: 178.348", ha="center", va="bottom", fontsize=17, color=APAGADO, weight="bold")
ax.fill_between(X, Y, Y[0], color=VERMELHO_BG, zorder=1)
ax.plot(X[:-1], Y[:-1], color=CINZA, lw=5, solid_capstyle="round", zorder=2)
ax.plot(X[-2:], Y[-2:], color=AZUL, lw=8, solid_capstyle="round", zorder=3)
ax.scatter([X[-1]], [Y[-1]], s=280, color=AZUL, zorder=4)
ax.annotate("", xy=(X[-1], Y[-1] + 300), xytext=(X[-1], Y[0] - 300), arrowprops=dict(arrowstyle="<->", color=VERMELHO, lw=2.5))
ax.text(dt.datetime(2026, 12, 28, 14), 172800, "−6,36%\nno mês", ha="left", va="center", fontsize=24, color=VERMELHO, weight="bold")
ax.text(dt.datetime(2026, 12, 28, 14), 166000, "166.997\n+0,01%", ha="left", va="top", fontsize=21, color=AZUL, weight="bold")
ax.annotate("28/12: ataque dos EUA\na Cuba; dólar +0,57%", xy=(dt.datetime(2026, 12, 25, 12), 166600),
            xytext=(dt.date(2026, 12, 10), 161200), ha="center", va="top", fontsize=16, color=APAGADO, weight="bold",
            arrowprops=dict(arrowstyle="->", color=APAGADO, lw=1.8))
ax.set_xlim(dt.date(2026, 11, 29), dt.date(2027, 1, 3)); ax.set_ylim(156500, 181500)
limpar(ax); TK = [X[0], X[-1]]
ax.set_xticks(TK); ax.set_xticklabels([x.strftime("%d/%m") for x in TK], fontsize=17); ax.set_yticks([])
salvar(fig, "2026-12-29-2")

# 3) MAGALU — inclinação antes x depois da notícia
antes, depois = 8.96, 10.07
assert round((depois / antes - 1) * 100, 2) == 12.39
fig, ax = quadro("Negócios · ação do Magazine Luiza (MGLU3)", "Magalu salta 12,39% com notícia da JD.com",
                 "Preço de fechamento, em reais: 23/12 x 28/12/2026.", "", area=(0.12, 0.12, 0.40, 0.60))
limpar(ax)
ax.set_xlim(-0.6, 1.6); ax.set_ylim(8.4, 10.6)
ax.plot([0, 1], [antes, depois], color=AZUL, lw=5, solid_capstyle="round")
ax.scatter([0], [antes], s=220, color=CINZA, zorder=3); ax.scatter([1], [depois], s=280, color=AZUL, zorder=3)
ax.text(-0.1, antes, "R$ 8,96", ha="right", va="center", fontsize=18, color=APAGADO, weight="bold")
ax.text(1.1, depois, "R$ 10,07", ha="left", va="center", fontsize=20, color=AZUL, weight="bold")
ax.set_xticks([0, 1]); ax.set_xticklabels(["23/12", "28/12"], fontsize=17); ax.get_xticklabels()[1].set_weight("bold")
ax.set_yticks([])
fig.text(0.64, 0.56, "+12,39%", fontsize=30, color=AZUL, weight="bold")
fig.text(0.64, 0.47, "maior alta do Ibovespa no dia", fontsize=12, color=TINTA)
fig.text(0.64, 0.33, "Fatia, preço e acordo\nainda não confirmados", fontsize=11, color=APAGADO, linespacing=1.5)
salvar(fig, "2026-12-29-3")
