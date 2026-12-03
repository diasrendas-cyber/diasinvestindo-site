"""Gráficos da edição de 03/12/2026. Rodar da raiz: python3 graficos/2026-12-03.py
Todos os números vêm das notícias da edição (conferidas em verificacao/2026-12-03.md)."""
import sys, os, datetime as dt
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from grafico import *

# 1) PIB — barras ordenadas por setor (3º tri x 2º tri, com ajuste sazonal); destaque nos serviços
fig, ax = quadro("PIB · 3º trimestre de 2026",
                 "Serviços caem e levam o PIB ao negativo",
                 "Variação ante o 2º trimestre, com ajuste sazonal, em %.", "",
                 area=(0.22, 0.14, 0.48, 0.54))
limpar(ax)
SET = [("Indústria", 1.0, CINZA, APAGADO), ("Agropecuária", 0.6, CINZA, APAGADO),
       ("Serviços", -0.4, VERMELHO, VERMELHO), ("PIB", -0.4, TINTA, TINTA)]
for i, (nome, v, cor, ct) in enumerate(SET):
    y = len(SET) - 1 - i
    ax.barh(y, v, height=0.55, color=cor)
    lab = br(v, 1, sufixo="%") if v < 0 else "+" + br(v, 1, sufixo="%")
    ax.text(v + (0.04 if v >= 0 else -0.04), y, lab, ha="left" if v >= 0 else "right", va="center",
            fontsize=17, color=ct, weight="bold")
ax.axvline(0, color=APAGADO, lw=1.2)
ax.set_yticks([3, 2, 1, 0]); ax.set_yticklabels([s[0] for s in SET], fontsize=16)
ax.set_xlim(-1.05, 1.3); ax.set_ylim(-0.6, 3.6); ax.set_xticks([])
fig.text(0.74, 0.52, "Serviços: 1ª queda\ndesde 2020", fontsize=15, color=VERMELHO, weight="bold", va="center")
fig.text(0.74, 0.33, "PIB: 1ª queda\ndesde 2021", fontsize=15, color=TINTA, va="center")
salvar(fig, "2026-12-03-1")

# 2) IBOVESPA — linha com eventos (eixo de datas real)
PTS = [(dt.date(2026, 11, 26), 176800), (dt.date(2026, 11, 27), 176573), (dt.date(2026, 11, 30), 178348),
       (dt.date(2026, 12, 1), 174631), (dt.date(2026, 12, 2), 172625)]
fig, ax = quadro("Ibovespa · fechamento por pregão",
                 "Bolsa perde 5,7 mil pontos em 2 pregões",
                 "Pontos no fechamento, de 26/11 a 02/12/2026.", "",
                 area=(0.07, 0.14, 0.80, 0.54))
limpar(ax)
xs = [d for d, _ in PTS]; ys = [v for _, v in PTS]
ax.plot(xs[:3], ys[:3], color=CINZA, lw=3)
ax.scatter(xs[:3], ys[:3], s=45, color=CINZA, zorder=3)
ax.plot(xs[2:], ys[2:], color=VERMELHO, lw=4)
ax.scatter(xs[3:], ys[3:], s=[90, 170], color=VERMELHO, zorder=5)
ax.text(xs[0], ys[0] + 500, "176.800", ha="center", va="bottom", fontsize=13, color=APAGADO)
ax.text(xs[2], ys[2] + 500, "178.348", ha="center", va="bottom", fontsize=15, color=TINTA, weight="bold")
ax.text(xs[3] + dt.timedelta(hours=6), ys[3] + 300, "174.631\n−2,08%", ha="left", va="bottom", fontsize=13, color=VERMELHO)
ax.text(xs[4], ys[4] - 700, "172.625\n−1,15%", ha="center", va="top", fontsize=16, color=VERMELHO, weight="bold")
ax.text(dt.date(2026, 11, 27) + dt.timedelta(hours=12), 173600, "02/dez: PIB cai 0,4%,\npior que o esperado",
        ha="center", va="center", fontsize=14, color=VERMELHO, weight="bold")
ax.set_xlim(dt.date(2026, 11, 25), dt.date(2026, 12, 3)); ax.set_ylim(169000, 180500)
ax.set_xticks(xs); ax.set_xticklabels([d.strftime("%d/%m") for d in xs], fontsize=12)
ax.set_yticks([])
fig.text(0.855, 0.40, "−5.723\npontos\n(−3,21%)", fontsize=15, color=VERMELHO, weight="bold", va="center")
salvar(fig, "2026-12-03-2")

# 4) ADP — ponto e alvo: anunciado/esperado (vazado) x realizado (cheio)
fig, ax = quadro("EUA · emprego privado (ADP)",
                 "EUA criam 76 mil vagas, abaixo do esperado",
                 "Vagas no setor privado, em milhares. Outubro revisado e novembro de 2026.", "",
                 area=(0.20, 0.16, 0.66, 0.50))
limpar(ax)
LIN = [("Outubro", 86, 67, "divulgado", "revisado", CINZA, APAGADO),
       ("Novembro", 80, 76, "esperado", "realizado", AZUL, AZUL)]
for y, (nome, alvo, real, ra, rr, cor, ct) in zip([1, 0], LIN):
    ax.plot([real, alvo], [y, y], color=CLARO, lw=6, zorder=1)
    ax.scatter([alvo], [y], s=260, facecolor="white", edgecolor=APAGADO, lw=2.5, zorder=3)
    ax.scatter([real], [y], s=300, color=cor, zorder=4)
    ax.text(alvo, y + 0.22, f"{alvo} mil\n{ra}", ha="center", va="bottom", fontsize=13, color=APAGADO)
    ax.text(real, y - 0.22, f"{real} mil\n{rr}", ha="center", va="top", fontsize=16 if y == 0 else 13,
            color=ct, weight="bold" if y == 0 else "normal")
ax.set_yticks([1, 0]); ax.set_yticklabels(["Outubro", "Novembro"], fontsize=16)
ax.set_xlim(55, 95); ax.set_ylim(-0.8, 1.8); ax.set_xticks([])
salvar(fig, "2026-12-03-4")
