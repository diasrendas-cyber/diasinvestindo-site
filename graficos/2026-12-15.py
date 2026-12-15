"""Gráficos da edição de 15/12/2026. Rodar da raiz: python3 graficos/2026-12-15.py
Todos os números vêm das notícias da edição (conferidos em verificacao/2026-12-15.md)."""
import sys, os, datetime as dt
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from grafico import *

# 1) STF — grade de votos com a linha da maioria
fig, ax = quadro("STF · jornada de 42 horas",
                 "Faltam 2 votos para a maioria no STF",
                 "Votos para iniciar em 16/12, até a noite de 14/12. Votação vai até 23h59 de 15/12.", "",
                 area=(0.05, 0.12, 0.90, 0.60))
for i in range(10):
    votou = i < 4
    ax.scatter([i], [0], s=1500, color=AZUL if votou else "white", edgecolors=AZUL if votou else CINZA, linewidths=3, zorder=3)
ax.plot([5.5, 5.5], [-0.75, 1.0], color=TINTA, lw=2.5, ls=(0, (4, 3)))
ax.text(5.5, 1.1, "maioria: 6 votos", ha="center", va="bottom", fontsize=19, color=TINTA, weight="bold")
ax.text(1.5, 0.65, "4 a favor", ha="center", va="bottom", fontsize=28, color=AZUL, weight="bold")
ax.text(1.5, -0.65, "nenhum contra", ha="center", va="top", fontsize=18, color=TINTA)
ax.text(7.6, -0.65, "6 ainda não votaram", ha="center", va="top", fontsize=18, color=APAGADO)
ax.set_xlim(-0.6, 9.6); ax.set_ylim(-1.4, 1.7)
limpar(ax); ax.set_xticks([]); ax.set_yticks([])
salvar(fig, "2026-12-15-1")

# 2) IBOVESPA — linha com cada pregão de queda em vermelho
PTS = [(dt.date(2026, 11, 30), 178348), (dt.date(2026, 12, 1), 174631), (dt.date(2026, 12, 2), 172625),
       (dt.date(2026, 12, 3), 170703), (dt.date(2026, 12, 4), 170284), (dt.date(2026, 12, 7), 168867),
       (dt.date(2026, 12, 8), 167726), (dt.date(2026, 12, 9), 168112), (dt.date(2026, 12, 10), 165566),
       (dt.date(2026, 12, 11), 165174), (dt.date(2026, 12, 14), 163550)]
assert sum(b[1] < a[1] for a, b in zip(PTS, PTS[1:])) == 9
fig, ax = quadro("Ibovespa · fechamento diário",
                 "Bolsa caiu em 9 dos 10 pregões do mês",
                 "Pontos no fechamento, de 30/11 a 14/12/2026.", "",
                 area=(0.07, 0.13, 0.86, 0.58))
for a, b in zip(PTS, PTS[1:]):
    ax.plot([a[0], b[0]], [a[1], b[1]], color=VERMELHO if b[1] < a[1] else CINZA, lw=5, solid_capstyle="round")
ax.scatter([PTS[-1][0]], [PTS[-1][1]], s=200, color=VERMELHO, zorder=3)
ax.text(PTS[0][0], 179100, "178.348", ha="left", va="bottom", fontsize=19, color=APAGADO, weight="bold")
ax.text(PTS[-1][0], 162600, "163.550", ha="right", va="top", fontsize=24, color=VERMELHO, weight="bold")
ax.text(dt.date(2026, 12, 9), 169000, "09/12: única alta", ha="center", va="bottom", fontsize=16, color=APAGADO, weight="bold")
ax.text(dt.date(2026, 12, 14), 178000, "−8,3% em dezembro", ha="right", fontsize=24, color=VERMELHO, weight="bold")
ax.text(dt.date(2026, 12, 14), 175500, "menor fechamento desde 13/01", ha="right", fontsize=16, color=TINTA)
ax.set_xlim(dt.date(2026, 11, 29), dt.date(2026, 12, 15)); ax.set_ylim(159000, 181500)
limpar(ax)
TK = [PTS[0][0], PTS[5][0], PTS[-1][0]]
ax.set_xticks(TK); ax.set_xticklabels([x.strftime("%d/%m") for x in TK], fontsize=15)
ax.set_yticks([])
salvar(fig, "2026-12-15-2")

# 3) FOCUS — dois caminhos para o IPCA de 2026 a partir do acumulado até novembro
assert round((1.0520 / 1.0447 - 1) * 100, 2) == 0.70 and round((1.045 / 1.0447 - 1) * 100, 2) == 0.03
fig, ax = quadro("Inflação · Boletim Focus de 14/12",
                 "Inflação do ano deve estourar o teto",
                 "IPCA acumulado em 2026, em %: até novembro e os dois caminhos para dezembro.", "",
                 area=(0.06, 0.12, 0.88, 0.60))
ax.axhline(4.5, color=TINTA, lw=2, ls=(0, (4, 3)), zorder=1)
ax.text(1.55, 4.515, "Teto da meta: 4,5%", ha="right", va="bottom", fontsize=16, color=TINTA, weight="bold")
ax.plot([0, 1], [4.47, 5.20], color=VERMELHO, lw=5)
ax.scatter([0], [4.47], s=22, color=APAGADO, zorder=3)
ax.scatter([1], [5.20], s=420, color=VERMELHO, zorder=3)
ax.text(0, 4.41, "4,47%", ha="center", va="top", fontsize=24, color=APAGADO, weight="bold")
ax.text(0, 4.25, "jan. a nov.", ha="center", va="top", fontsize=15, color=APAGADO)
ax.text(1.06, 5.20, "5,20%", ha="left", va="center", fontsize=30, color=VERMELHO, weight="bold")
ax.text(1.06, 5.08, "projeção do mercado", ha="left", va="top", fontsize=15, color=TINTA)
ax.text(0.44, 4.98, "exige +0,70%\nem dezembro", ha="right", va="center", fontsize=19, color=VERMELHO, weight="bold")
ax.text(1.0, 4.46, "ficar no teto exige\nno máximo +0,03%", ha="center", va="top", fontsize=17, color=APAGADO, weight="bold")
ax.set_xlim(-0.45, 1.6); ax.set_ylim(4.1, 5.4)
limpar(ax); ax.set_xticks([]); ax.set_yticks([])
salvar(fig, "2026-12-15-3")

# 4) OPENAI — realizado x meta (único gráfico de barras da edição)
fig, ax = quadro("IA · OpenAI",
                 "OpenAI vende 42% menos que a meta",
                 "Vendas do produto para empresas, com a meta igual a 100.", "",
                 area=(0.05, 0.12, 0.90, 0.60))
ax.barh([1], [100], color="white", edgecolor=CINZA, lw=2.5, height=0.62, ls="--")
ax.barh([1], [58], color=CINZA, height=0.62)
ax.barh([1], [42], left=[58], color=VERMELHO_BG, height=0.62)
ax.text(29, 1, "58 vendidos", ha="center", va="center", fontsize=24, color=TINTA, weight="bold")
ax.text(79, 1, "faltaram 42", ha="center", va="center", fontsize=26, color=VERMELHO, weight="bold")
ax.text(100, 1.40, "meta: 100", ha="right", va="bottom", fontsize=18, color=TINTA, weight="bold")
ax.text(0, 0.36, "Crescimento em novembro ante outubro", ha="left", va="center", fontsize=16, color=APAGADO)
ax.text(0, 0.06, "empresas: cerca de +1%", ha="left", va="center", fontsize=20, color=VERMELHO, weight="bold")
ax.text(52, 0.06, "consumo: cerca de +6%", ha="left", va="center", fontsize=20, color=APAGADO, weight="bold")
ax.set_xlim(0, 101); ax.set_ylim(-0.2, 1.65)
limpar(ax); ax.set_xticks([]); ax.set_yticks([])
salvar(fig, "2026-12-15-4")
