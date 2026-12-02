"""Gráficos da edição de 02/12/2026. Rodar da raiz: python3 graficos/2026-12-02.py
Todos os números vêm das notícias da edição (conferidas em verificacao/2026-12-02.md)."""
import sys, os, datetime as dt
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from grafico import *

# 1) IBOVESPA — linha com eventos (eixo de datas real: 20/11 feriado; fins de semana fora)
PTS = [(dt.date(2026, 11, 19), 166376), (dt.date(2026, 11, 23), 164796), (dt.date(2026, 11, 24), 164090),
       (dt.date(2026, 11, 25), 166685), (dt.date(2026, 11, 26), 176800), (dt.date(2026, 11, 27), 176573),
       (dt.date(2026, 11, 30), 178348), (dt.date(2026, 12, 1), 174631)]
fig, ax = quadro("Ibovespa · fechamento por pregão",
                 "Bolsa devolve 2,08% após alta de novembro",
                 "Pontos no fechamento, de 19/11 a 01/12/2026.", "",
                 area=(0.07, 0.14, 0.80, 0.54))
limpar(ax)
xs = [d for d, _ in PTS]; ys = [v for _, v in PTS]
ax.plot(xs[:-1], ys[:-1], color=CINZA, lw=3)
ax.scatter(xs[:-1], ys[:-1], s=45, color=CINZA, zorder=3)
ax.plot(xs[-2:], ys[-2:], color=VERMELHO, lw=4)
ax.scatter([xs[-1]], [ys[-1]], s=170, color=VERMELHO, zorder=5)
ax.text(xs[0], ys[0] + 900, "166.376", ha="center", va="bottom", fontsize=12, color=APAGADO)
ax.text(xs[-2], ys[-2] + 900, "178.348", ha="center", va="bottom", fontsize=13, color=APAGADO)
ax.text(xs[-1] + dt.timedelta(hours=10), ys[-1] - 1300, "174.631\n−2,08%", ha="center", va="top",
        fontsize=16, color=VERMELHO, weight="bold")
ax.text(dt.date(2026, 11, 23) + dt.timedelta(hours=18), 173500, "26/nov: Trabuco\ncotado, +6,07%",
        ha="center", va="center", fontsize=12, color=APAGADO)
ax.text(dt.date(2026, 11, 28), 168000, "01/dez: juro dos EUA\nacima de 5% e discurso\nsem medidas",
        ha="center", va="center", fontsize=12, color=VERMELHO, weight="bold")
ax.set_xlim(dt.date(2026, 11, 18), dt.date(2026, 12, 2)); ax.set_ylim(159500, 182500)
ax.set_xticks(xs); ax.set_xticklabels([d.strftime("%d/%m") for d in xs], fontsize=11)
ax.set_yticks([])
salvar(fig, "2026-12-02-1")

# 2) ISM — inclinação outubro -> novembro; destaque no índice de preços
fig, ax = quadro("EUA · PMI industrial do ISM",
                 "Preços da indústria dos EUA perdem força",
                 "Componentes do índice, em pontos (acima de 50 = expansão). Outubro x novembro de 2026.", "",
                 area=(0.31, 0.12, 0.38, 0.60))
limpar(ax)
SER = [("Preços pagos", 75.2, 70.2, True), ("Produção", 59.0, 54.8, False),
       ("Novas encomendas", 55.5, 56.9, False), ("Emprego", 52.4, 54.2, False)]
off = {"Produção": (0.6, 0.0), "Novas encomendas": (-0.6, 0.6), "Emprego": (0.0, -0.9)}
for nome, a, b, dest in SER:
    cor = AZUL if dest else CINZA
    ax.plot([0, 1], [a, b], color=cor, lw=4 if dest else 2.5)
    ax.scatter([0, 1], [a, b], s=120 if dest else 60, color=cor, zorder=3)
    oa, ob = off.get(nome, (0, 0))
    ax.text(-0.05, a + oa, f"{nome}  {br(a, 1)}", ha="right", va="center",
            fontsize=14 if dest else 12, color=AZUL if dest else APAGADO, weight="bold" if dest else "normal")
    ax.text(1.05, b + (ob if nome != "Produção" else 0.4), br(b, 1), ha="left", va="center",
            fontsize=16 if dest else 12, color=AZUL if dest else APAGADO, weight="bold" if dest else "normal")
ax.axhline(50, color=CLARO, lw=1.5, ls="--")
ax.text(1.05, 50, "50", ha="left", va="center", fontsize=10, color=APAGADO)
ax.set_xlim(-0.05, 1.05); ax.set_ylim(48, 78)
ax.set_xticks([0, 1]); ax.set_xticklabels(["out/2026", "nov/2026"], fontsize=12)
ax.set_yticks([])
fig.text(0.77, 0.60, "Preços: −5,0", fontsize=14, color=AZUL, weight="bold")
fig.text(0.77, 0.53, "Ainda acima de 70", fontsize=12, color=APAGADO)
fig.text(0.77, 0.40, "PMI geral: 55,4", fontsize=13, color=TINTA, weight="bold")
fig.text(0.77, 0.34, "11º mês de expansão", fontsize=12, color=APAGADO)
salvar(fig, "2026-12-02-2")

# 3) VALE — faixas de produção de minério (milhões de toneladas)
fig, ax = quadro("Vale · projeções de minério de ferro",
                 "Vale mantém minério estável em 2027",
                 "Produção de minério de ferro, em milhões de toneladas por ano (projeções da empresa).", "",
                 area=(0.17, 0.14, 0.74, 0.54))
limpar(ax)
ax.plot([335, 335], [2 - 0.18, 2 + 0.18], color=CINZA, lw=6)
ax.text(337, 2, "cerca de 335", va="center", fontsize=14, color=APAGADO)
ax.barh(1, 340 - 325, left=325, height=0.42, color=AZUL)
ax.text(323.5, 1, "325", ha="right", va="center", fontsize=15, color=AZUL, weight="bold")
ax.text(341.5, 1, "340", ha="left", va="center", fontsize=15, color=AZUL, weight="bold")
ax.barh(0, 360 - 340, left=340, height=0.42, color=CINZA)
ax.text(338.5, 0, "340", ha="right", va="center", fontsize=13, color=APAGADO)
ax.text(361.5, 0, "360", ha="left", va="center", fontsize=13, color=APAGADO)
ax.axvline(335, color=CLARO, lw=1.2, ls="--", zorder=0)
ax.set_yticks([2, 1, 0]); ax.set_yticklabels(["2026", "2027", "A partir\nde 2030"], fontsize=14)
ax.set_xlim(310, 375); ax.set_ylim(-0.6, 2.6); ax.set_xticks([])
salvar(fig, "2026-12-02-3")

# 4) OPENAI — número grande
fig, ax = quadro("IA · OpenAI e AWS no re:Invent",
                 "OpenAI banca até US$ 25 milhões em créditos",
                 "Créditos da AWS para clientes elegíveis de serviços essenciais.", "",
                 area=(0.07, 0.14, 0.86, 0.54))
ax.axis("off")
ax.text(0.0, 0.62, "US$ 25 milhões", fontsize=58, color=AZUL, weight="bold", va="center", transform=ax.transAxes)
ax.text(0.0, 0.24, "US$ 50 mil por empresa  ·  até 500 empresas", fontsize=22, color=TINTA,
        va="center", transform=ax.transAxes)
ax.text(0.0, 0.04, "Válidos até 31/03/2027 · uso no Amazon Bedrock", fontsize=16, color=APAGADO,
        va="center", transform=ax.transAxes)
salvar(fig, "2026-12-02-4")
