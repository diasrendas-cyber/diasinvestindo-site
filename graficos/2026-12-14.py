"""Gráficos da edição de 14/12/2026. Rodar da raiz: python3 graficos/2026-12-14.py
Todos os números vêm das notícias da edição (conferidos em verificacao/2026-12-14.md)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from grafico import *

# 1) SALÁRIO MÍNIMO — inclinação antes x depois, com a composição do reajuste
fig, ax = quadro("Economia · Salário mínimo",
                 "Mínimo sobe R\\$ 122 e vai a R\\$ 1.743",
                 "Valor mensal em 2026 e a partir de 1º/1/2027.", "",
                 area=(0.15, 0.12, 0.70, 0.60))
ax.plot([0, 1], [1621, 1743], color=AZUL, lw=4)
ax.scatter([0], [1621], s=500, color=CINZA, zorder=3)
ax.scatter([1], [1743], s=500, color=AZUL, zorder=3)
ax.text(-0.10, 1621, "R$ 1.621", ha="right", va="center", fontsize=26, color=APAGADO, weight="bold")
ax.text(1.14, 1743, "R$ 1.743", ha="left", va="center", fontsize=28, color=AZUL, weight="bold")
ax.text(0, 1600, "2026", ha="center", va="top", fontsize=17, color=APAGADO)
ax.text(1, 1764, "2027", ha="center", va="bottom", fontsize=17, color=TINTA, weight="bold")
ax.text(0.52, 1655, "+R$ 122 (+7,5%)", ha="left", va="bottom", fontsize=22, color=AZUL, weight="bold")
ax.text(0.52, 1651, "INPC de 4,89% + ganho real de 2,5%,\no máximo permitido pelo arcabouço", ha="left", va="top",
        fontsize=15, color=TINTA)
ax.set_xlim(-0.55, 1.75); ax.set_ylim(1570, 1800)
ax.set_xticks([]); ax.set_yticks([])
salvar(fig, "2026-12-14-1")

# 2) ESCALA 6X1 — degraus da jornada com o "hoje" e as fases anotadas
fig, ax = quadro("Trabalho · Fim da escala 6x1",
                 "Jornada máxima cai de 44h para 40h até 2027",
                 "Horas semanais pela Emenda 141/2026. STF decide até 15/12 se mantém a 1ª etapa.", "",
                 area=(0.07, 0.12, 0.86, 0.56))
X = [0, 1, 2.6]
H = [44, 42, 40]
ax.step([X[0], X[1], X[2], 3.3], [44, 42, 40, 40], where="post", color=CINZA, lw=4, zorder=1)
ax.plot([X[1], X[2]], [42, 42], color=AZUL, lw=6, zorder=2)
ax.plot([X[1], X[1]], [44, 42], color=AZUL, lw=6, zorder=2)
ax.text(0.5, 44.25, "44h", ha="center", fontsize=24, color=APAGADO, weight="bold")
ax.text(1.8, 42.25, "42h", ha="center", fontsize=28, color=AZUL, weight="bold")
ax.text(2.95, 40.25, "40h", ha="center", fontsize=24, color=APAGADO, weight="bold")
ax.text(0.5, 43.7, "até 15/12/2026", ha="center", va="top", fontsize=15, color=APAGADO)
ax.text(1.8, 41.7, "a partir de 16/12/2026\n(em julgamento no STF)", ha="center", va="top", fontsize=15, color=AZUL, weight="bold")
ax.text(2.95, 39.7, "dez/2027", ha="center", va="top", fontsize=15, color=APAGADO)
ax.set_xlim(-0.05, 3.35); ax.set_ylim(38.6, 45.2)
ax.set_xticks([]); ax.set_yticks([])
salvar(fig, "2026-12-14-2")

# 4) DEEPSEEK — valor nas rodadas de 2026 e alvo do IPO (único gráfico de barras da edição)
fig, ax = quadro("IA · DeepSeek",
                 "DeepSeek quer valer quase o triplo",
                 "Avaliação em US$ bilhões: rodadas de 2026 e alvo da estreia em Xangai.", "",
                 area=(0.07, 0.12, 0.86, 0.56))
rot = ["Jun/26", "Out/26", "Estreia (alvo)"]
val = [52, 90, 250]
cores = [CINZA, CINZA, AZUL]
ax.bar(range(3), val, color=cores, width=0.6)
for i, v in enumerate(val):
    ax.text(i, v + 6, f"~US$ {v} bi", ha="center", va="bottom", fontsize=24 if i == 2 else 20,
            color=AZUL if i == 2 else APAGADO, weight="bold")
    ax.text(i, -8, rot[i], ha="center", va="top", fontsize=18, color=TINTA if i == 2 else APAGADO,
            weight="bold" if i == 2 else "normal")
ax.text(1.0, 205, "2,8 vezes o valor\nde outubro", ha="center", va="center", fontsize=19, color=AZUL, weight="bold")
ax.set_xlim(-0.6, 2.6); ax.set_ylim(-45, 290)
ax.set_xticks([]); ax.set_yticks([])
for s in ax.spines.values(): s.set_visible(False)
salvar(fig, "2026-12-14-4")
