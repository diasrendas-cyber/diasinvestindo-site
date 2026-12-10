"""Gráficos da edição de 10/12/2026. Rodar da raiz: python3 graficos/2026-12-10.py
Todos os números vêm das notícias da edição (conferidas em verificacao/2026-12-10.md)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from grafico import *

# 1) COPOM — Selic em degraus com fases anotadas (fim de cada mês de 2026)
MESES = ["Jan", "Fev", "Mar", "Abr", "Mai", "Jun", "Jul", "Ago", "Set", "Out", "Nov", "Dez"]
SELIC = [15, 15, 14.75, 14.5, 14.5, 14.25, 14.25, 14, 13.75, 13.75, 13.75, 13.75]
fig, ax = quadro("Copom · taxa Selic",
                 "Selic fica em 13,75% pela 2ª vez seguida",
                 "Taxa vigente no fim de cada mês de 2026, em % ao ano.", "",
                 area=(0.07, 0.13, 0.86, 0.56))
limpar(ax)
x = list(range(12))
ax.step(x[:9], SELIC[:9], where="post", color=CINZA, lw=4)
ax.step(x[8:], SELIC[8:], where="post", color=AZUL, lw=6)
ax.text(0, 15.08, "15%", ha="left", va="bottom", fontsize=18, color=APAGADO, weight="bold")
ax.text(11, 13.83, "13,75%", ha="right", va="bottom", fontsize=22, color=AZUL, weight="bold")
ax.text(4.6, 14.85, "Mar–Set: 5 cortes\nde 0,25 ponto", ha="center", va="center", fontsize=16, color=TINTA)
ax.text(9.7, 14.45, "Out–Dez: pausa\n(decisão de 09/12)", ha="center", va="center", fontsize=16, color=AZUL, weight="bold")
ax.set_xlim(-0.3, 11.3); ax.set_ylim(13.4, 15.4)
ax.set_xticks(x); ax.set_xticklabels(MESES, fontsize=13)
ax.set_yticks([])
salvar(fig, "2026-12-10-1")

# 2) FED x SELIC — inclinação antes/depois e diferencial
fig, ax = quadro("Juros · Brasil x EUA",
                 "Fed sobe e diferença cai a 9,5 pontos",
                 "Selic e teto da faixa de juros dos EUA, antes e depois de 09/12/2026, em % ao ano.", "",
                 area=(0.12, 0.13, 0.50, 0.58))
limpar(ax)
ax.plot([0, 1], [13.75, 13.75], color=CINZA, lw=4)
ax.scatter([0, 1], [13.75, 13.75], s=200, color=CINZA, zorder=3)
ax.plot([0, 1], [4.0, 4.25], color=AZUL, lw=5)
ax.scatter([0], [4.0], s=200, color=CINZA, zorder=3)
ax.scatter([1], [4.25], s=280, color=AZUL, zorder=4)
ax.text(-0.08, 13.75, "Selic 13,75%", ha="right", va="center", fontsize=16, color=APAGADO, weight="bold")
ax.text(1.08, 13.75, "13,75%", ha="left", va="center", fontsize=16, color=APAGADO, weight="bold")
ax.text(-0.08, 4.0, "Fed 4%", ha="right", va="center", fontsize=16, color=APAGADO, weight="bold")
ax.text(1.08, 4.25, "4,25%", ha="left", va="center", fontsize=20, color=AZUL, weight="bold")
ax.set_xlim(-0.75, 1.45); ax.set_ylim(2.5, 15.2)
ax.set_xticks([0, 1]); ax.set_xticklabels(["Antes", "Depois"], fontsize=14)
ax.set_yticks([])
fig.text(0.66, 0.60, "Diferença entre as taxas", fontsize=14, color=TINTA, weight="bold")
fig.text(0.66, 0.50, "9,75 pontos", fontsize=18, color=APAGADO)
fig.text(0.66, 0.39, "9,5 pontos", fontsize=26, color=AZUL, weight="bold")
fig.text(0.66, 0.22, "Alta de 0,25 ponto no Fed;\nSelic mantida no mesmo dia", fontsize=13, color=TINTA)
salvar(fig, "2026-12-10-2")

# 3) NUBANK — comparação de duas barras (programa anterior x novo)
fig, ax = quadro("Nubank · recompra de ações",
                 "Nubank dobra a recompra: até US$ 2 bi",
                 "Valor máximo de cada programa de recompra, em US$ bilhões.", "",
                 area=(0.07, 0.13, 0.55, 0.58))
limpar(ax)
ax.bar([0, 1], [1, 2], color=[CINZA, AZUL], width=0.55)
ax.text(0, 1.05, "US$ 1 bi", ha="center", va="bottom", fontsize=20, color=APAGADO, weight="bold")
ax.text(1, 2.05, "US$ 2 bi", ha="center", va="bottom", fontsize=24, color=AZUL, weight="bold")
ax.set_xticks([0, 1]); ax.set_xticklabels(["Junho de 2026\n(já usado)", "Novo programa\n(até dez/2027)"], fontsize=14)
ax.set_xlim(-0.6, 1.6); ax.set_ylim(0, 2.5); ax.set_yticks([])
fig.text(0.67, 0.58, "2x", fontsize=40, color=AZUL, weight="bold")
fig.text(0.67, 0.45, "o programa anterior", fontsize=15, color=TINTA)
fig.text(0.67, 0.25, "Meta para 2031: retorno\nsobre o patrimônio acima\nde 40% (hoje, 32%)", fontsize=13, color=APAGADO)
salvar(fig, "2026-12-10-3")

# 4) SAMSUNG — número grande com comparação
fig, ax = quadro("Samsung · aquisição",
                 "Samsung faz a maior compra da sua história",
                 "Valor da compra da Modexus (refrigeração para data centers de IA), anunciada em 09/12/2026.", "",
                 area=(0.07, 0.13, 0.86, 0.58))
ax.axis("off")
fig.text(0.07, 0.52, "US$ 14,5 bi", fontsize=56, color=AZUL, weight="bold", va="center")
fig.text(0.07, 0.22, "pela Modexus, em dinheiro\n(US$ 267,35 por ação)", fontsize=17, color=TINTA)
fig.text(0.68, 0.58, "Recorde anterior", fontsize=14, color=APAGADO, weight="bold")
fig.text(0.68, 0.47, "US$ 8 bi", fontsize=30, color=APAGADO, weight="bold")
fig.text(0.68, 0.39, "Harman, em 2017", fontsize=14, color=APAGADO)
fig.text(0.68, 0.22, "Nova compra:\n81% maior", fontsize=15, color=AZUL, weight="bold")
salvar(fig, "2026-12-10-4")
