"""Gráficos da edição de 13/12/2026. Rodar da raiz: python3 graficos/2026-12-13.py
Todos os números vêm das notícias da edição (conferidos em verificacao/2026-12-13.md)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from grafico import *

# 1) TARIFA HORA CERTA — linha do tempo de próximos passos, com o "hoje" marcado
fig, ax = quadro("Energia · Tarifa Hora Certa",
                 "Preço por horário chega em 3 fases",
                 "Início da cobrança automática por faixa de consumo médio mensal (kWh), baixa tensão.", "",
                 area=(0.06, 0.12, 0.88, 0.58))
ax.plot([2026.95, 2031.6], [0, 0], color=CINZA, lw=4, zorder=1)
ax.scatter([2026.95], [0], s=260, color=APAGADO, zorder=3)
ax.text(2026.95, 0.16, "Hoje", ha="center", fontsize=20, color=APAGADO, weight="bold")
ax.text(2026.95, -0.24, "aprovada\nem 11/12", ha="center", va="top", fontsize=15, color=APAGADO)
FASES = [(2028.25, "abr/28", "1.800 kWh\nou mais"), (2029.25, "abr/29", "1.000 kWh\nou mais"),
         (2031.25, "abr/31", "500 kWh\nou mais")]
for x, quando, quem in FASES:
    ax.scatter([x], [0], s=420, color=AZUL, zorder=3)
    ax.text(x, 0.16, quando, ha="center", fontsize=20, color=AZUL, weight="bold")
    ax.text(x, -0.24, quem, ha="center", va="top", fontsize=16, color=TINTA, weight="bold")
fig.text(0.05, 0.68, "Cerca de 95% dos consumidores de baixa tensão ficam fora da regra automática",
         ha="left", fontsize=12, color=TINTA)
ax.set_xlim(2026.5, 2031.8); ax.set_ylim(-0.9, 0.8)
ax.set_xticks([]); ax.set_yticks([])
salvar(fig, "2026-12-13-1")

# 2) BRENT — inclinação antes x depois (fechamentos de 10/12 e 11/12)
fig, ax = quadro("Petróleo · Brent, US$ por barril",
                 "Brent cai 6% em um dia, a US$ 84,77",
                 "Fechamento do contrato para fevereiro em 10/12 e 11/12/2026.", "",
                 area=(0.15, 0.12, 0.70, 0.60))
ax.plot([0, 1], [90.18, 84.77], color=AZUL, lw=4)
ax.scatter([0], [90.18], s=500, color=CINZA, zorder=3)
ax.scatter([1], [84.77], s=500, color=AZUL, zorder=3)
ax.text(-0.10, 90.18, "US$ 90,18", ha="right", va="center", fontsize=24, color=APAGADO, weight="bold")
ax.text(1.10, 84.77, "US$ 84,77", ha="left", va="center", fontsize=26, color=AZUL, weight="bold")
ax.text(0, 91.3, "Quinta, 10/12", ha="center", fontsize=15, color=APAGADO)
ax.text(1, 83.3, "Sexta, 11/12", ha="center", va="top", fontsize=15, color=TINTA, weight="bold")
ax.text(0.62, 89.2, "−US$ 5,41 (−6%)", ha="left", va="bottom", fontsize=20, color=AZUL, weight="bold")
ax.text(0.62, 88.9, "menor fechamento desde agosto", ha="left", va="top", fontsize=14, color=TINTA)
ax.set_xlim(-0.55, 1.55); ax.set_ylim(81.5, 92.5)
ax.set_xticks([]); ax.set_yticks([])
salvar(fig, "2026-12-13-2")

# 3) BROADCOM — barra 100% empilhada: parte da receita que vem de chips de IA
TOTAL, IA = 35.442, 22.3
fig, ax = quadro("Broadcom · 4º trimestre fiscal de 2026",
                 "IA já é 63% da receita da Broadcom",
                 "Receita do trimestre encerrado em 1º/11/2026, em US$ bilhões.", "",
                 area=(0.06, 0.20, 0.88, 0.40))
ax.barh([0], [IA], color=AZUL, height=0.6)
ax.barh([0], [TOTAL - IA], left=[IA], color=CINZA, height=0.6)
ax.text(IA / 2, 0, "Chips de IA\nUS$ 22,3 bi", ha="center", va="center", fontsize=22, color="white", weight="bold")
ax.text(IA + (TOTAL - IA) / 2, 0, "Demais\nnegócios", ha="center", va="center", fontsize=18, color=TINTA, weight="bold")
ax.text(0, 0.55, "Chips de IA: +245% em um ano", ha="left", fontsize=19, color=AZUL, weight="bold")
ax.text(TOTAL, 0.55, "Total: US$ 35,4 bi (+97%)", ha="right", fontsize=17, color=TINTA)
ax.set_xlim(0, TOTAL); ax.set_ylim(-0.5, 0.85)
ax.set_xticks([]); ax.set_yticks([])
salvar(fig, "2026-12-13-3")
