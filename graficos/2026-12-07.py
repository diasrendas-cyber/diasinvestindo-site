"""Gráficos da edição de 07/12/2026. Rodar da raiz: python3 graficos/2026-12-07.py
Todos os números vêm das notícias da edição (conferidas em verificacao/2026-12-07.md)."""
import sys, os
import datetime as dt
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from grafico import *

# 1) PACOTE FISCAL — barra 100% empilhada: composição estimada (cerca de R$ 50 bi + pelo menos R$ 20 bi)
fig, ax = quadro("Pacote fiscal · composição estimada (R$ bilhões)",
                 "Cerca de R$ 50 bi do pacote viriam de cortes",
                 "Impacto total de R\\$ 70 bi a R\\$ 80 bi, conforme o desenho final.", "",
                 area=(0.07, 0.16, 0.86, 0.50))
limpar(ax)
ax.barh([0], [50], color=AZUL, height=0.5)
ax.barh([0], [20], left=[50], color=CINZA, height=0.5)
ax.barh([0], [10], left=[70], color="white", edgecolor=CINZA, hatch="//", lw=1.5, height=0.5)
ax.text(25, 0, "~R$ 50 bi\ncontenção de gastos", ha="center", va="center", fontsize=21, color="white", weight="bold")
ax.text(60, 0, "R$ 20 bi+\nreceitas", ha="center", va="center", fontsize=18, color="white", weight="bold")
ax.text(75, -0.38, "até\nR$ 80 bi", ha="center", va="top", fontsize=15, color=APAGADO)
ax.text(0, 0.38, "Emendas: corte de cerca de 30%, economia de R\\$ 10 bi a R\\$ 15 bi", ha="left", va="bottom",
        fontsize=16, color=TINTA)
ax.set_xlim(0, 81); ax.set_ylim(-0.9, 0.8); ax.set_xticks([]); ax.set_yticks([])
salvar(fig, "2026-12-07-1")

# 2) BALANÇA COMERCIAL — inclinação nov/2025 x nov/2026, com o recorde de nov/2023 como barreira
fig, ax = quadro("Balança comercial · saldo de novembro (US$ bilhões)",
                 "Saldo sobe 33%, ainda abaixo do recorde",
                 "Novembro de 2025 e de 2026. Recorde do mês: novembro de 2023.", "",
                 area=(0.12, 0.14, 0.66, 0.56))
limpar(ax)
ax.axhline(8.79, color=APAGADO, lw=2, ls="--")
ax.text(-0.5, 8.92, "Recorde: nov/2023, US$ 8,79 bi", ha="left", va="bottom", fontsize=16, color=APAGADO)
ax.plot([0, 1], [5.76, 7.66], color=AZUL, lw=5)
ax.scatter([0], [5.76], s=260, color=CINZA, zorder=4)
ax.scatter([1], [7.66], s=380, color=AZUL, zorder=4)
ax.text(-0.06, 5.76, "Nov/2025\nUS$ 5,76 bi", ha="right", va="center", fontsize=17, color=APAGADO, weight="bold")
ax.text(1.06, 7.66, "Nov/2026\nUS$ 7,66 bi", ha="left", va="center", fontsize=19, color=AZUL, weight="bold")
ax.text(0.5, 6.95, "+33%", ha="right", va="bottom", fontsize=24, color=AZUL, weight="bold")
ax.set_xlim(-0.55, 1.75); ax.set_ylim(4.8, 9.6); ax.set_xticks([]); ax.set_yticks([])
salvar(fig, "2026-12-07-2")

# 3) CRIPTOGRAFIA — linha do tempo com o "hoje" marcado e o prazo antecipado
fig, ax = quadro("Criptografia pós-quântica · prazos anunciados",
                 "IA antecipa troca de criptografia para 2027",
                 "OpenAI e Anthropic: migração que levaria vários anos fica para o 1º semestre de 2027.", "",
                 area=(0.06, 0.14, 0.88, 0.56))
limpar(ax)
d0, d1 = dt.date(2026, 11, 20), dt.date(2027, 7, 10)
ax.plot([d0, d1], [0, 0], color=CLARO, lw=6, zorder=1)
ax.plot([dt.date(2027, 1, 1), dt.date(2027, 6, 30)], [0, 0], color=AZUL, lw=10, zorder=2)
ax.text(dt.date(2027, 3, 31), 0.32, "1º semestre de 2027", ha="center", va="bottom", fontsize=21, color=AZUL, weight="bold")
ax.text(dt.date(2027, 3, 31), -0.3, "OpenAI e Anthropic\nconcluem a migração", ha="center", va="top", fontsize=17, color=AZUL, weight="bold")
ax.scatter([dt.date(2026, 12, 2)], [0], s=320, color=CINZA, zorder=3)
ax.scatter([dt.date(2026, 12, 5)], [0], s=320, color=AZUL, zorder=3)
ax.text(dt.date(2026, 11, 22), 0.32, "02/12: NSA pede\ntransição imediata", ha="left", va="bottom", fontsize=16, color=APAGADO)
ax.text(dt.date(2026, 11, 22), -0.3, "05/12: anúncio\ndo novo prazo", ha="left", va="top", fontsize=16, color=TINTA, weight="bold")
ax.plot([dt.date(2026, 12, 7)] * 2, [-0.12, 0.12], color=APAGADO, lw=2)
ax.text(dt.date(2026, 12, 12), 0.06, "hoje", ha="left", va="bottom", fontsize=13, color=APAGADO)
ax.set_xlim(dt.date(2026, 11, 15), dt.date(2027, 7, 15)); ax.set_ylim(-1.2, 1.0)
ax.set_xticks([]); ax.set_yticks([])
salvar(fig, "2026-12-07-3")
