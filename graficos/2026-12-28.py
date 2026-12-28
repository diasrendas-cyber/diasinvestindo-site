"""Gráficos da edição de 28/12/2026. Rodar da raiz: python3 graficos/2026-12-28.py
Todos os números vêm das notícias da edição (conferidos em verificacao/2026-12-28.md).
Notícia 1 (ataque a Cuba) fica sem gráfico: os números de mercado são da madrugada e mudam ao longo do dia."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from grafico import *


def moldura(chapeu, titulo, sub):
    fig, ax = quadro(chapeu, titulo, sub, "")
    ax.remove()
    return fig


# 2) PROCON-SP — inclinação novembro x dezembro por banco, só a Caixa em destaque
nov = {"Banco do Brasil": 6.29, "Bradesco": 9.84, "Caixa": 8.00, "Itaú": 9.49, "Safra": 7.25, "Santander": 9.99}
dez = {"Banco do Brasil": 6.25, "Bradesco": 9.84, "Caixa": 9.45, "Itaú": 9.49, "Safra": 7.25, "Santander": 9.99}
assert round(sum(nov.values()) / 6, 2) == 8.48 and round(sum(dez.values()) / 6, 2) == 8.71
fig = moldura("Juros · empréstimo pessoal nos grandes bancos",
              "Caixa puxa alta do juro do empréstimo",
              "Taxa máxima ao mês, novembro x dezembro de 2026 (pesquisa do Procon-SP).")
ax = fig.add_axes([0.08, 0.08, 0.58, 0.66])
limpar(ax)
ax.set_xlim(-0.9, 1.9); ax.set_ylim(5.8, 10.4)
for b in nov:
    destaque = b == "Caixa"
    cor = VERMELHO if destaque else CINZA
    ax.plot([0, 1], [nov[b], dez[b]], color=cor, lw=3 if destaque else 1.6, zorder=3 if destaque else 2)
    ax.scatter([0, 1], [nov[b], dez[b]], s=90 if destaque else 40, color=cor, zorder=4)
for b, y in (("Caixa", 8.00), ("Banco do Brasil", 6.29), ("Safra", 7.25)):
    ax.text(-0.08, y, f"{b} {br(y, 2, sufixo='%')}", ha="right", va="center",
            fontsize=13 if b == "Caixa" else 10.5, color=VERMELHO if b == "Caixa" else APAGADO,
            weight="bold" if b == "Caixa" else "normal")
ax.text(-0.08, 9.75, "Itaú, Bradesco\ne Santander 9,5% a 10%", ha="right", va="center", fontsize=10.5, color=APAGADO)
ax.text(1.08, 9.45, "Caixa 9,45%", ha="left", va="center", fontsize=15, color=VERMELHO, weight="bold")
ax.set_xticks([0, 1]); ax.set_xticklabels(["Novembro", "Dezembro"], fontsize=12)
ax.get_xticklabels()[1].set_weight("bold")
ax.set_yticks([])
fig.text(0.68, 0.56, "Média dos 6 bancos", fontsize=12, color=TINTA)
fig.text(0.68, 0.44, "8,71% ao mês", fontsize=22, color=VERMELHO, weight="bold")
fig.text(0.68, 0.37, "eram 8,48% em novembro", fontsize=11, color=APAGADO)
fig.text(0.68, 0.30, "= 172,47% ao ano", fontsize=14, color=TINTA, weight="bold")
salvar(fig, "2026-12-28-2")

# 3) LEI DE CHIPS — linha do tempo com o "hoje" marcado
fig = moldura("IA · lei de exportação de chips dos EUA",
              "Lei de chips passa sem a assinatura de Trump",
              "Do Congresso à entrada em vigor, em dezembro de 2026.")
ax = fig.add_axes([0.04, 0.1, 0.92, 0.62])
limpar(ax)
ax.set_xlim(-0.4, 4.4); ax.set_ylim(-1.3, 1.2)
ax.plot([0, 4], [0, 0], color=CINZA, lw=2)
evs = [(0, "20/12", "Senado aprova\npor unanimidade", CINZA, TINTA),
       (1, "21/12", "Câmara aprova\npor 331 a 0", CINZA, TINTA),
       (2, "24/12", "Trump diz que\nvai assinar", CINZA, TINTA),
       (3, "27/12", "Trump diz que não\nassina nem veta", AZUL, AZUL),
       (4, "Janeiro", "Vira lei ao fim\ndo prazo de 10 dias", CINZA, TINTA)]
for x, dia, txt, cor, ct in evs:
    ax.scatter([x], [0], s=150 if cor == AZUL else 110, color=cor, zorder=3)
    ax.text(x, 0.22, dia, ha="center", fontsize=14 if cor == AZUL else 12, color=ct, weight="bold")
    ax.text(x, -0.25, txt, ha="center", va="top", fontsize=11, color=ct)
ax.set_xticks([]); ax.set_yticks([])
salvar(fig, "2026-12-28-3")

# 4) SOFTBANK — barra 100%: parte do campus com acordo inicial e garantia
total, coberto = 8.0, 4.25
resto = total - coberto
assert resto == 3.75 and round(coberto / total * 100) == 53
fig = moldura("Negócios · campus de IA da SB Energy em Ohio",
              "Garantia cobre só 4,25 dos 8 GW do campus",
              "Capacidade planejada, em gigawatts; projeto estimado em US$ 500 bilhões.")
ax = fig.add_axes([0.07, 0.2, 0.86, 0.38])
limpar(ax)
ax.set_xlim(0, total); ax.set_ylim(-0.8, 1.0)
ax.barh(0, coberto, height=0.7, color=AZUL)
ax.barh(0, resto, left=coberto, height=0.7, color=CLARO)
ax.text(coberto / 2, 0, "4,25 GW", ha="center", va="center", fontsize=24, color="white", weight="bold")
ax.text(coberto + resto / 2, 0, "3,75 GW", ha="center", va="center", fontsize=20, color=APAGADO, weight="bold")
ax.text(0.05, 0.55, "Primeiro acordo: garantia da Nvidia de até US$ 105 bi", ha="left", fontsize=13, color=AZUL, weight="bold")
ax.text(coberto + 0.05, -0.55, "Restante: fora dessa garantia", ha="left", fontsize=12, color=APAGADO)
ax.set_xticks([]); ax.set_yticks([])
fig.text(0.07, 0.1, "Primeira fase prevista para 2028; aluguel de 20 anos para a OpenAI, de US$ 430 bilhões.", fontsize=12, color=TINTA)
salvar(fig, "2026-12-28-4")
