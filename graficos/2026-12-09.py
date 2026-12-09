"""Gráficos da edição de 09/12/2026. Rodar da raiz: python3 graficos/2026-12-09.py
Todos os números vêm das notícias da edição (conferidas em verificacao/2026-12-09.md)."""
import sys, os, datetime as dt
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from grafico import *

# 1) PACOTE FISCAL — inclinação: limite de alta real do gasto, arcabouço atual x gatilho do pacote
fig, ax = quadro("Pacote fiscal · regra de gastos",
                 "Teto de alta do gasto cai de 2,5% para 1,8%",
                 "Crescimento real máximo da despesa por ano (acima da inflação), enquanto a dívida subir.", "",
                 area=(0.10, 0.13, 0.42, 0.58))
limpar(ax)
antes, agora = 2.5, 1.8
ax.plot([0, 1], [antes, agora], color=AZUL, lw=5)
ax.scatter([0], [antes], s=220, color=CINZA, zorder=3)
ax.scatter([1], [agora], s=280, color=AZUL, zorder=4)
ax.text(-0.09, antes, "2,5%", ha="right", va="center", fontsize=20, color=APAGADO, weight="bold")
ax.text(1.09, agora, "1,8%", ha="left", va="center", fontsize=22, color=AZUL, weight="bold")
ax.set_xlim(-0.6, 1.6); ax.set_ylim(1.4, 2.8)
ax.set_xticks([0, 1]); ax.set_xticklabels(["Arcabouço\natual", "Com o\npacote"], fontsize=13)
ax.set_yticks([])
fig.text(0.58, 0.62, "Impacto em 2027:", fontsize=13, color=TINTA, weight="bold")
fig.text(0.58, 0.54, "R$ 100,4 bilhões", fontsize=19, color=AZUL, weight="bold")
fig.text(0.58, 0.44, "R$ 78 bi em despesas", fontsize=12, color=APAGADO)
fig.text(0.58, 0.385, "R$ 22 bi em receitas", fontsize=12, color=APAGADO)
fig.text(0.58, 0.28, "Gatilho: corte de 30% em\nemendas e custeio", fontsize=12, color=TINTA)
salvar(fig, "2026-12-09-1")

# 2) IBOVESPA — linha com fases (eixo de datas real; 28-29/11 e 05-06/12 fins de semana)
PTS = [(dt.date(2026, 11, 26), 176800), (dt.date(2026, 11, 27), 176573), (dt.date(2026, 11, 30), 178348),
       (dt.date(2026, 12, 1), 174631), (dt.date(2026, 12, 2), 172625), (dt.date(2026, 12, 3), 170703),
       (dt.date(2026, 12, 4), 170284), (dt.date(2026, 12, 7), 168867), (dt.date(2026, 12, 8), 167726)]
fig, ax = quadro("Ibovespa · fechamento por pregão",
                 "Bolsa cai 6 pregões seguidos e perde 6%",
                 "Pontos no fechamento, de 26/11 a 08/12/2026.", "",
                 area=(0.07, 0.14, 0.76, 0.54))
limpar(ax)
xs = [d for d, _ in PTS]; ys = [v for _, v in PTS]
ax.plot(xs[:3], ys[:3], color=CINZA, lw=3)
ax.scatter(xs[:3], ys[:3], s=45, color=CINZA, zorder=3)
ax.plot(xs[2:], ys[2:], color=VERMELHO, lw=4)
ax.scatter(xs[3:], ys[3:], s=[80] * 5 + [200], color=VERMELHO, zorder=5)
ax.text(xs[2], ys[2] + 500, "178.348", ha="center", va="bottom", fontsize=16, color=TINTA, weight="bold")
ax.text(xs[-1], ys[-1] - 700, "167.726\n−0,68%", ha="center", va="top", fontsize=16, color=VERMELHO, weight="bold")
ax.text(dt.date(2026, 11, 28), 169500, "Dezembro: 6 quedas\ncom dúvida fiscal", ha="center", va="center",
        fontsize=15, color=VERMELHO, weight="bold")
ax.annotate("07/12: pacote\nfiscal", xy=(xs[7], ys[7]), xytext=(dt.date(2026, 12, 6), 175500),
            fontsize=12, color=TINTA, ha="center", arrowprops=dict(arrowstyle="-", color=APAGADO, lw=1))
ax.set_xlim(dt.date(2026, 11, 25), dt.date(2026, 12, 9)); ax.set_ylim(162500, 180500)
ax.set_xticks(xs); ax.set_xticklabels([d.strftime("%d/%m") for d in xs], fontsize=11)
ax.set_yticks([])
fig.text(0.855, 0.40, "−10.622\npontos\n(−5,96%)", fontsize=15, color=VERMELHO, weight="bold", va="center")
salvar(fig, "2026-12-09-2")

# 4) VAREJO — barras ordenadas: só supermercados sobem em outubro (variação ante setembro)
CAT = [("Hiper e supermercados", 1.1), ("Combustíveis", -1.1), ("Móveis e eletrodomésticos", -1.4),
       ("Vestuário e calçados", -1.5), ("Livros e papelaria", -2.2), ("Informática e comunicação", -6.1)]
fig, ax = quadro("Varejo · vendas de outubro",
                 "Só o supermercado cresce em outubro",
                 "Variação do volume de vendas ante setembro de 2026, com ajuste sazonal. Total do varejo: +0,1%.", "",
                 area=(0.36, 0.10, 0.56, 0.62))
limpar(ax)
y = list(range(len(CAT)))[::-1]
vals = [v for _, v in CAT]
cores = [AZUL] + [CINZA] * (len(CAT) - 1)
ax.barh(y, vals, color=cores, height=0.62)
ax.axvline(0, color=APAGADO, lw=1.2)
for yi, (nome, v) in zip(y, CAT):
    rot = br(v, 1, sufixo="%")
    rot = ("+" + rot) if v > 0 else rot.replace("-", "−")
    if v > 0:
        ax.text(v + 0.12, yi, rot, va="center", ha="left", fontsize=16, color=AZUL, weight="bold")
    else:
        ax.text(v - 0.12, yi, rot, va="center", ha="right", fontsize=14, color=APAGADO, weight="bold")
ax.set_yticks(y); ax.set_yticklabels([n for n, _ in CAT], fontsize=13)
for t, (n, _) in zip(ax.get_yticklabels(), CAT):
    t.set_color(AZUL if n.startswith("Hiper") else TINTA); t.set_weight("bold" if n.startswith("Hiper") else "normal")
ax.set_xlim(-8.0, 2.4); ax.set_xticks([])
salvar(fig, "2026-12-09-4")
