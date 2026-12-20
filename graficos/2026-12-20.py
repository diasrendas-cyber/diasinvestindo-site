"""Gráficos da edição de 20/12/2026. Rodar da raiz: python3 graficos/2026-12-20.py
Todos os números vêm das notícias da edição (conferidos em verificacao/2026-12-20.md)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from grafico import *
from matplotlib.patches import Rectangle

# 1) BC — barra 100%: quanto do dinheiro recebido no sábado fica para o dia útil
assert 10 - 7 == 3
fig, ax = quadro("Dinheiro recebido", "R$ 7 mil na hora; o resto, no dia útil",
                 "Exemplo de pessoa física que recebe R\\$ 10 mil no sábado. Regra obrigatória em 1º/3/2027.", "", area=(0.05, 0.12, 0.90, 0.60))
ax.barh([0], [7], color=CINZA, height=0.9); ax.barh([0], [2.95], left=[7.05], color=AZUL, height=0.9)
ax.text(3.5, 0, "R\\$ 7 mil", ha="center", va="center", fontsize=34, color=TINTA, weight="bold")
ax.text(8.52, 0, "R\\$ 3 mil", ha="center", va="center", fontsize=27, color="white", weight="bold")
ax.text(0, -0.62, "podem ser usados\nno fim de semana", ha="left", va="top", fontsize=20, color=APAGADO, linespacing=1.3)
ax.text(10, -0.62, "só a partir das 6h\nde segunda (dia útil)", ha="right", va="top", fontsize=20, color=AZUL, weight="bold", linespacing=1.3)
ax.set_xlim(0, 10); ax.set_ylim(-1.75, 0.75); limpar(ax); ax.set_xticks([]); ax.set_yticks([])
salvar(fig, "2026-12-20-1")

# 2) REFORMA — dois calendários no mesmo eixo de tempo
fig, ax = quadro("Reforma tributária", "Adiamento daria mais 2 meses de teste",
                 "Início da cobrança de CBS, IBS e Imposto Seletivo em 2027, em cada cenário.", "", area=(0.05, 0.11, 0.90, 0.62))
for y, t, ini, cor, c2 in [(1.0, "Em vigor hoje", 1, CINZA, APAGADO), (0, "Proposta, se o STF aprovar", 3, AZUL, AZUL)]:
    if ini > 1:
        ax.plot([1, ini], [y, y], color=AZUL_CLARO, lw=7, ls=(0, (1.2, 0.8)), zorder=1)
        ax.text(2, y - 0.14, "testes", ha="center", va="top", fontsize=18, color=c2)
    ax.plot([ini, 4.6], [y, y], color=cor, lw=14, zorder=2, solid_capstyle="butt")
    ax.scatter([ini], [y], s=420, color=cor, zorder=3)
    ax.text(0.93, y + 0.2, t, ha="left", va="bottom", fontsize=19, color=c2, weight="bold")
    ax.text(ini + (0.0 if ini > 1 else -0.07), y - 0.14, "1º de março" if ini > 1 else "1º de janeiro", ha="left", va="top", fontsize=26 if ini > 1 else 22, color=c2, weight="bold")
ax.set_xlim(0.88, 4.65); ax.set_ylim(-0.5, 1.5); limpar(ax); ax.set_xticks([]); ax.set_yticks([])
salvar(fig, "2026-12-20-2")

# 3) BRB — grade de quadrados: 1 quadrado = R$ 1 bilhão
fig, ax = quadro("BRB", "Entram R\\$ 3 bi; saem R\\$ 24 bi em obrigações",
                 "Cada quadrado vale R\\$ 1 bilhão. Valor das obrigações é aproximado.", "", area=(0.05, 0.10, 0.90, 0.63))
for i in range(3):
    ax.add_patch(Rectangle((0, i), 0.88, 0.88, color=AZUL, lw=0))
for i in range(24):
    ax.add_patch(Rectangle((5 + i // 3, i % 3), 0.88, 0.88, color=CINZA, lw=0))
ax.text(0, 3.15, "R\\$ 3 bi", ha="left", va="bottom", fontsize=30, color=AZUL, weight="bold")
ax.text(5, 3.15, "R\\$ 24 bi", ha="left", va="bottom", fontsize=30, color=APAGADO, weight="bold")
ax.text(0, -0.25, "empréstimo\nda Caixa", ha="left", va="top", fontsize=19, color=AZUL, weight="bold", linespacing=1.25)
ax.text(5, -0.25, "depósitos judiciais e outros, para\numa nova empresa pública do DF", ha="left", va="top", fontsize=18, color=APAGADO, linespacing=1.25)
ax.set_xlim(-0.1, 13.2); ax.set_ylim(-1.9, 4.3); ax.set_aspect("equal", anchor="W"); limpar(ax); ax.set_xticks([]); ax.set_yticks([])
salvar(fig, "2026-12-20-3")

# 4) NVIDIA — pico, fundo e reação, com fases anotadas
assert round((141.22 / 123.28 - 1) * 100, 1) == 14.6 and round((1 - 141.22 / 243.37) * 100) == 42
assert round((137.77 / 123.28 - 1) * 100, 2) == 11.75 and round((243.37 / 141.22 - 1) * 100) == 72
fig, ax = quadro("Nvidia", "Sobe 14,6%, mas segue 42% abaixo do pico",
                 "Preço da ação, em US\\$: pico de outubro e fechamentos de 16 e 18/12/2026.", "", area=(0.05, 0.14, 0.90, 0.58))
ax.plot([0, 2], [243.37, 123.28], color=CINZA, lw=6, ls=(0, (2, 1)), zorder=2)
ax.plot([2, 3], [123.28, 141.22], color=AZUL, lw=9, solid_capstyle="round", zorder=3)
ax.scatter([0, 2], [243.37, 123.28], s=240, color=CINZA, zorder=4); ax.scatter([3], [141.22], s=380, color=AZUL, zorder=5)
ax.text(0.17, 248, "243,37", ha="left", va="center", fontsize=28, color=APAGADO, weight="bold")
ax.text(1.9, 117, "123,28", ha="right", va="center", fontsize=26, color=APAGADO, weight="bold")
ax.text(3.14, 141.22, "141,22", ha="left", va="center", fontsize=36, color=AZUL, weight="bold")
ax.text(2.2, 160, "+14,6% em\ndois pregões", ha="left", va="bottom", fontsize=22, color=AZUL, weight="bold", linespacing=1.25)
ax.set_xlim(-0.42, 4.1); ax.set_ylim(100, 262); limpar(ax)
ax.set_xticks([0, 2, 3]); ax.set_xticklabels(["pico (out.)", "16/12", "18/12"], fontsize=18); ax.set_yticks([])
salvar(fig, "2026-12-20-4")
