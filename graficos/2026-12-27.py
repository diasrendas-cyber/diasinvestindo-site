"""Gráficos da edição de 27/12/2026. Rodar da raiz: python3 graficos/2026-12-27.py
Todos os números vêm das notícias da edição (conferidos em verificacao/2026-12-27.md)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from grafico import *


def moldura(chapeu, titulo, sub):
    fig, ax = quadro(chapeu, titulo, sub, "")
    ax.remove()
    return fig


# 1) RANKING DO PIB — barras ordenadas, só o Brasil em destaque
dados = [("8º Rússia", 2.130), ("9º Itália", 1.989), ("10º Brasil", 1.977), ("11º Canadá", 1.842)]
gap = round((1.989 - 1.977) * 1000)
assert gap == 12
fig = moldura("PIB · maiores economias do mundo",
              "Brasil fica a US$ 12 bi da 9ª posição",
              "PIB nominal somado de janeiro a setembro de 2026, em US$ trilhões.")
ax = fig.add_axes([0.17, 0.12, 0.72, 0.6])
limpar(ax)
ax.set_xlim(0, 2.6); ax.set_ylim(-0.6, 3.6)
for i, (rot, v) in enumerate(dados):
    y = 3 - i
    cor = AZUL if "Brasil" in rot else CINZA
    ax.barh(y, v, height=0.62, color=cor)
    ax.text(v + 0.03, y, br(v, 3), va="center", fontsize=12 if cor == AZUL else 10.5,
            color=AZUL if cor == AZUL else APAGADO, weight="bold" if cor == AZUL else "normal")
ax.set_yticks([3, 2, 1, 0]); ax.set_yticklabels([r for r, _ in dados], fontsize=11)
for lab in ax.get_yticklabels():
    lab.set_color(TINTA if "Brasil" in lab.get_text() else APAGADO)
    if "Brasil" in lab.get_text(): lab.set_weight("bold")
ax.set_xticks([])
# chave entre Itália e Brasil
ax.annotate("", xy=(2.36, 2.0), xytext=(2.36, 1.0), arrowprops=dict(arrowstyle="<->", color=AZUL, lw=1.4))
ax.text(2.40, 1.5, f"US$ {gap} bi", va="center", fontsize=12, color=AZUL, weight="bold")
salvar(fig, "2026-12-27-1")

# 2) CHINA — inclinação: acumulado até outubro x até novembro
fig = moldura("China · lucro da indústria",
              "Lucro da indústria chinesa perde fôlego",
              "Alta do lucro das grandes indústrias ante o mesmo período de 2025, em %.")
ax = fig.add_axes([0.12, 0.1, 0.55, 0.62])
limpar(ax)
ax.set_xlim(-0.5, 1.5); ax.set_ylim(12.5, 17.2)
ax.plot([0, 1], [16.0, 14.8], color=AZUL, lw=2.4)
ax.scatter([0], [16.0], s=110, color=CINZA, zorder=3)
ax.scatter([1], [14.8], s=150, color=AZUL, zorder=4)
ax.text(-0.08, 16.0, "+16,0%", ha="right", va="center", fontsize=14, color=APAGADO)
ax.text(1.08, 14.8, "+14,8%", ha="left", va="center", fontsize=18, color=AZUL, weight="bold")
ax.set_xticks([0, 1]); ax.set_xticklabels(["jan. a out.", "jan. a nov."], fontsize=11)
ax.get_xticklabels()[1].set_color(TINTA); ax.get_xticklabels()[1].set_weight("bold")
ax.set_yticks([])
assert round(16.0 - 14.8, 1) == 1.2
fig.text(0.72, 0.52, "Só em novembro:", fontsize=12, color=TINTA)
fig.text(0.72, 0.40, "+4,9%", fontsize=30, color=AZUL, weight="bold")
fig.text(0.72, 0.32, "ante novembro de 2025", fontsize=10, color=APAGADO)
salvar(fig, "2026-12-27-2")

# 3) PETRÓLEO — linha do tempo da semana com eventos
fig = moldura("Petróleo · Brent na semana do Natal",
              "Brent sobe 0,9% na semana, a US$ 90,80",
              "Último pregão em 24/12; não houve negociação no Natal.")
ax = fig.add_axes([0.05, 0.1, 0.9, 0.62])
limpar(ax)
ax.set_xlim(-0.3, 3.3); ax.set_ylim(-1.2, 1.4)
ax.plot([0, 3], [0, 0], color=CINZA, lw=2)
evs = [(0, "22/12", "Trump diz não ter\nplano imediato de nova ação\ncontra o Irã", CINZA, TINTA),
       (1, "23/12", "Brent e WTI caem\nmais de 3% no dia", CINZA, TINTA),
       (2, "24/12", "Novos ataques a navios\nno Golfo de Omã", AZUL, AZUL)]
for x, dia, txt, cor, ct in evs:
    ax.scatter([x], [0], s=120, color=cor, zorder=3)
    ax.text(x, 0.22, dia, ha="center", fontsize=12, color=ct, weight="bold")
    ax.text(x, -0.25, txt, ha="center", va="top", fontsize=10, color=TINTA)
ax.text(3.0, 0.55, "US$ 90,80", ha="center", fontsize=24, color=AZUL, weight="bold")
ax.text(3.0, 0.3, "fechamento de 24/12", ha="center", fontsize=10, color=APAGADO)
ax.text(3.0, -0.25, "+0,9%\nna semana", ha="center", va="top", fontsize=14, color=AZUL, weight="bold")
ax.set_xticks([]); ax.set_yticks([])
salvar(fig, "2026-12-27-3")
