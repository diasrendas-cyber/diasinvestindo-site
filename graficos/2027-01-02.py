"""Gráficos da edição de 02/01/2027. Rodar da raiz: python3 graficos/2027-01-02.py
Todos os números vêm das notícias da edição (conferidas em verificacao/2027-01-02.md)."""
import sys, os, datetime as dt
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from grafico import *
import matplotlib, matplotlib.patches

# 1) ROTATIVO DO CARTÃO — linha do tempo com o "hoje" marcado e a janela de seis meses
fig, ax = quadro("Cartão de crédito · Resolução BCB 610",
                 "Rotativo repetido corta limite em julho",
                 "Etapas da regra do Banco Central para quem financia a fatura no rotativo.", "",
                 area=(0.05, 0.10, 0.90, 0.62))
limpar(ax)
EV = [(0, "25/11/2026", "BC aprova\na regra", CINZA, APAGADO),
      (1, "01/01/2027", "Bancos cruzam\ndados de todo o\nsistema financeiro", AZUL, AZUL),
      (3, "01/07/2027", "3 faturas no rotativo\nem 6 meses: limite\ntravado e reduzido", VERMELHO, VERMELHO)]
ax.plot([0, 3], [0, 0], color=CLARO, lw=6, zorder=1)
ax.plot([0, 1], [0, 0], color=CINZA, lw=6, zorder=2)
for x, data, txt, cor, ctxt in EV:
    ax.scatter([x], [0], s=460 if cor != CINZA else 280, color=cor, zorder=4)
    ax.text(x, 0.30, data, ha="center", va="bottom", fontsize=17, color=ctxt, weight="bold")
    ax.text(x, -0.30, txt, ha="center", va="top", fontsize=14.5, color=ctxt, linespacing=1.15)
ax.text(1, 0.78, "HOJE", ha="center", va="bottom", fontsize=13, color=AZUL, weight="bold")
ax.annotate("", xy=(1.4, 0.92), xytext=(2.92, 0.92), arrowprops=dict(arrowstyle="<->", color=VERMELHO, lw=1.6))
ax.text(2.16, 1.0, "janela de seis meses", ha="center", va="bottom", fontsize=13, color=VERMELHO, weight="bold")
ax.set_xlim(-0.6, 3.6); ax.set_ylim(-1.35, 1.2)
ax.set_xticks([]); ax.set_yticks([])
salvar(fig, "2027-01-02-1")

# 2) LCI — inclinação antes x depois da taxa de empate com CDB de 100% do CDI
antes, depois = 85.0, 85.0 / 0.95   # 89,47 -> 89,5
fig, ax = quadro("Renda fixa · LCI e LCA novas",
                 "LCI nova precisa pagar 89,5% do CDI",
                 "Taxa que empata com um CDB de 100% do CDI em prazo acima de 2 anos (IR de 15%).", "",
                 area=(0.12, 0.10, 0.76, 0.62))
limpar(ax)
ax.plot([0, 1], [antes, depois], color=AZUL, lw=4, zorder=2)
ax.scatter([0], [antes], s=380, color=CINZA, zorder=3)
ax.scatter([1], [depois], s=480, color=AZUL, zorder=3)
ax.text(-0.1, antes, "85% do CDI", ha="right", va="center", fontsize=22, color=APAGADO, weight="bold")
ax.text(1.06, depois, br(depois, 1) + "%\ndo CDI", ha="left", va="center", fontsize=24, color=AZUL, weight="bold")
ax.text(0, 83.4, "Isenta\n(emitida até 2026)", ha="center", va="top", fontsize=14, color=APAGADO)
ax.text(1, 83.4, "Com IR de 5%\n(emitida em 2027)", ha="center", va="top", fontsize=14, color=AZUL, weight="bold")
ax.text(0.5, 88.6, "+" + br(depois - antes, 1) + " pontos", ha="center", va="bottom", fontsize=15, color=AZUL, weight="bold", rotation=0)
ax.set_xlim(-0.75, 1.75); ax.set_ylim(80.5, 91.5)
ax.set_xticks([]); ax.set_yticks([])
salvar(fig, "2027-01-02-2")

# 3) IPVA SP — calendário de janeiro com os vencimentos por final de placa
VENC = {11: "1", 12: "2", 13: "3", 14: "4", 15: "5", 18: "6", 19: "7", 20: "8", 21: "9", 22: "0"}
fig, ax = quadro("IPVA 2027 · São Paulo",
                 "Desconto de 3% vale de 11 a 22 de janeiro",
                 "Janeiro de 2027: dia do vencimento da cota única com desconto, por final de placa.", "",
                 area=(0.05, 0.06, 0.90, 0.68))
limpar(ax)
DIAS = ["dom", "seg", "ter", "qua", "qui", "sex", "sáb"]
for c, n in enumerate(DIAS):
    ax.text(c + 0.5, 6.3, n, ha="center", va="center", fontsize=12, color=APAGADO, weight="semibold")
primeiro = dt.date(2027, 1, 1)
for dia in range(1, 32):
    d = primeiro.replace(day=dia)
    col = (d.weekday() + 1) % 7
    lin = 5 - ((dia + (primeiro.weekday() + 1) % 7 - 1) // 7)
    x, y = col, lin
    if dia in VENC:
        ax.add_patch(matplotlib.patches.FancyBboxPatch((x + 0.06, y + 0.06), 0.88, 0.82, boxstyle="round,pad=0,rounding_size=0.08", color=AZUL, zorder=1))
        ax.text(x + 0.5, y + 0.66, str(dia), ha="center", va="center", fontsize=13, color="white", weight="bold")
        ax.text(x + 0.5, y + 0.30, "placa " + VENC[dia], ha="center", va="center", fontsize=11.5, color="white")
    else:
        cor = AZUL if dia == 2 else APAGADO
        ax.text(x + 0.5, y + 0.5, str(dia), ha="center", va="center", fontsize=12, color=cor, weight="bold" if dia == 2 else "normal")
        if dia == 2:
            ax.text(x + 0.5, y + 0.2, "hoje", ha="center", va="center", fontsize=10, color=AZUL, weight="bold")
ax.set_xlim(-0.1, 7.1); ax.set_ylim(-0.05, 6.6)
ax.set_xticks([]); ax.set_yticks([])
salvar(fig, "2027-01-02-3")
