"""Gráficos da edição de 23/12/2026. Rodar da raiz: python3 graficos/2026-12-23.py
Todos os números vêm das notícias da edição (conferidos em verificacao/2026-12-23.md)."""
import sys, os, datetime as dt
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from grafico import *

# 1) MEI — linha do tempo de etapas (sem escala de tempo), com o "hoje" marcado
P = [("13/10/2026", "entram débitos\nvencidos até\nesta data", CINZA, APAGADO),
     ("21/10/2026", "lei é\nsancionada", CINZA, APAGADO),
     ("1º/1/2027", "baixa\nautomática,\nsem pedido", AZUL, AZUL),
     ("fev. a jul./2027", "pagar em dia\no DAS de\njan. a jun.", VERMELHO, VERMELHO)]
fig, ax = quadro("MEI · perdão de dívidas", "Perdão vale em 1º/1, mas exige DAS em dia",
                 "Etapas da Lei Complementar 238/2026 (sem escala de tempo).", "", area=(0.05, 0.10, 0.90, 0.62))
ax.plot([0, 3], [0, 0], color=CLARO, lw=8, zorder=1); ax.plot([2, 3], [0, 0], color=AZUL, lw=8, zorder=2)
for i, (q, t, cor, ct) in enumerate(P):
    ax.scatter([i], [0], s=600 if i >= 2 else 380, color=cor, zorder=3)
    ax.text(i, 0.22, q, ha="center", va="bottom", fontsize=17 if i >= 2 else 15, color=ct, weight="bold")
    ax.text(i, -0.22, t, ha="center", va="top", fontsize=15, color=ct, linespacing=1.25, weight="bold" if i >= 2 else "normal")
ax.plot([1.5, 1.5], [-0.12, 0.5], color=TINTA, lw=1.5, ls=(0, (3, 3)))
ax.text(1.5, 0.53, "hoje, 23/12", ha="center", va="bottom", fontsize=14, color=TINTA, weight="bold")
ax.set_xlim(-0.6, 3.6); ax.set_ylim(-1.35, 0.85); limpar(ax); ax.set_xticks([]); ax.set_yticks([])
salvar(fig, "2026-12-23-1")

# 2) IBOVESPA — distância até o fechamento de novembro
F = [(30, 11, 178348), (1, 12, 174631), (2, 12, 172625), (3, 12, 170703), (4, 12, 170284), (7, 12, 168867), (8, 12, 167726),
     (9, 12, 168112), (10, 12, 165566), (11, 12, 165174), (14, 12, 163550), (15, 12, 162466), (16, 12, 163610),
     (17, 12, 165026), (18, 12, 165061), (21, 12, 167388), (22, 12, 165945)]
X = [dt.date(2026, m, d) for d, m, _ in F]; Y = [v for *_, v in F]
assert round((Y[-1] / Y[-2] - 1) * 100, 2) == -0.86 and round((Y[-1] / Y[0] - 1) * 100, 2) == -6.95
assert all(b > a for a, b in zip(Y[-6:-2], Y[-5:-1]))
fig, ax = quadro("Ibovespa · fechamento diário", "Bolsa ainda está 6,95% abaixo de novembro",
                 "Pontos no fechamento, de 30/11 a 22/12/2026.", "", area=(0.06, 0.13, 0.86, 0.59))
ax.axhline(Y[0], color=APAGADO, lw=1.5, ls=(0, (4, 3)))
ax.text(dt.date(2026, 12, 9), Y[0] + 500, "fim de novembro: 178.348", ha="center", va="bottom", fontsize=17, color=APAGADO, weight="bold")
ax.fill_between(X, Y, Y[0], color=VERMELHO_BG, zorder=1)
ax.plot(X[:-1], Y[:-1], color=CINZA, lw=5, solid_capstyle="round", zorder=2)
ax.plot(X[-2:], Y[-2:], color=VERMELHO, lw=8, solid_capstyle="round", zorder=3)
ax.scatter([X[-1]], [Y[-1]], s=280, color=VERMELHO, zorder=4)
ax.annotate("", xy=(X[-1], Y[-1] + 300), xytext=(X[-1], Y[0] - 300),
            arrowprops=dict(arrowstyle="<->", color=VERMELHO, lw=2.5))
ax.text(dt.datetime(2026, 12, 22, 14), 172500, "−6,95%\nno mês", ha="left", va="center", fontsize=24, color=VERMELHO, weight="bold")
ax.text(dt.datetime(2026, 12, 22, 14), 165200, "165.945", ha="left", va="top", fontsize=22, color=VERMELHO, weight="bold")
ax.text(dt.date(2026, 12, 15), 161300, "16 a 21/12: quatro altas\n22/12: −0,86%", ha="center", va="top", fontsize=17, color=APAGADO, weight="bold")
ax.set_xlim(dt.date(2026, 11, 29), dt.date(2026, 12, 27)); ax.set_ylim(156500, 181500)
limpar(ax); TK = [X[0], X[11], X[-1]]
ax.set_xticks(TK); ax.set_xticklabels([x.strftime("%d/%m") for x in TK], fontsize=17); ax.set_yticks([])
salvar(fig, "2026-12-23-2")

# 4) ANTHROPIC — inclinação antes x depois: preço não muda
fig, ax = quadro("Inteligência artificial · preços", "Modelos novos, preço igual ao anterior",
                 "US$ por milhão de tokens, versão anterior x 5.6 (linhas fora de escala).", "", area=(0.10, 0.10, 0.80, 0.62))
L = [("Opus · saída", 20, AZUL, 3), ("Sonnet · saída", 10, CINZA, 2), ("Opus · entrada", 4, AZUL, 1), ("Sonnet · entrada", 2, CINZA, 0)]
for nome, v, cor, y in L:  # posições igualmente espaçadas (sem eixo de valor): o que importa é a linha reta
    ax.plot([0, 1], [y, y], color=cor, lw=6 if cor == AZUL else 4, solid_capstyle="round")
    ax.scatter([0], [y], s=220, color=CINZA, zorder=3); ax.scatter([1], [y], s=320, color=cor, zorder=3)
    ct = AZUL if cor == AZUL else APAGADO
    ax.text(-0.06, y, f"US$ {v}", ha="right", va="center", fontsize=18, color=ct, weight="bold")
    ax.text(1.06, y, f"US$ {v}  {nome}", ha="left", va="center", fontsize=18, color=ct, weight="bold")
ax.set_xlim(-0.45, 1.9); ax.set_ylim(-0.6, 3.6); limpar(ax); ax.set_yticks([])
ax.set_xticks([0, 1]); ax.set_xticklabels(["versão anterior", "versão 5.6"], fontsize=16)
salvar(fig, "2026-12-23-4")
