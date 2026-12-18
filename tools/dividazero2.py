"""Página de vendas do Dívida Zero · Nível 2 (/dividazero/nivel-2/), gerada por tools/gerar.py
a partir de conteudo/dividazero2.html. Reaproveita o CSS, o rastreio e a política de segurança do Nível 1 (dividazero.py).

PARA TROCAR PREÇO OU CHECKOUT, MUDE O DICIONÁRIO CONFIG ABAIXO e rode: python3 tools/gerar.py
"""
import json, re
import dividazero as DZ

esc = DZ.esc

CONFIG = {
    # Checkout do produto "Dívida Zero · Nível 2 — Guia Completo" (Hotmart, ID 9309987, oferta 2jn7rwc4).
    # Enquanto estiver vazio, os botões abrem um e-mail para contato@diasinvestindo.com.br.
    "checkout": "https://pay.hotmart.com/M109033070S?off=2jn7rwc4",
    "preco": "R$ 37",
    "preco_numero": 37.00,
    "preco_obs": "Pagamento único, sem mensalidade. Em até 12x no cartão.",
    "garantia": "Garantia de 7 dias: se não servir para você, devolvemos o valor integral.",
}

TITULO = "Dívida Zero Nível 2: plano de quitação, negociação e 90 dias | DiasInvestindo"
DESCRICAO = ("Guia Completo, Planilha Completa e revista interativa: avalanche ou bola de neve, cronograma até a última parcela, "
             "mensagens e carta prontas para negociar, seus direitos e a reserva. R$ 37, pagamento único.")
URL = "/dividazero/nivel-2/"


def faq():
    return [
        ("Preciso ter comprado o Nível 1?",
         "Não. O Guia Completo começa do diagnóstico (lista das dívidas, orçamento e perfil) e vai até o plano de pagamento, a negociação e a reserva. "
         "Quem já tem o Nível 1 continua de onde parou, com a mesma família do exemplo e os mesmos números."),
        ("Qual a diferença para o Nível 1?",
         "O Nível 1 diz em qual situação você está e o que pagar primeiro. O Nível 2 monta o plano inteiro: em quanto tempo você sai, quanto paga de juros "
         "em cada estratégia, como negociar cada dívida e o que fazer nos próximos 90 dias."),
        ("O Dívida Zero negocia as dívidas por mim?",
         "Não. Ele entrega o roteiro da ligação, seis mensagens e uma carta prontas e os critérios para aceitar ou recusar uma proposta. "
         "A conversa com o credor é sua, sempre pelo canal oficial dele."),
        ("A planilha funciona no celular?",
         "A Planilha Completa tem mais abas e é mais confortável no computador. A revista interativa e os PDFs funcionam bem no celular."),
        ("E se a minha situação for de superendividamento?",
         "O guia explica o que a lei garante (CDC, art. 54-A), como funciona a repactuação com todos os credores e onde pedir ajuda gratuita: "
         "Procon, Defensoria Pública, Tribunal de Justiça e núcleos de prática jurídica, com a lista do que levar ao atendimento."),
        ("As regras estão atualizadas?",
         "O guia cita as regras em vigor em dezembro de 2026: teto de juros do rotativo (Lei 14.690/2023), limite do cheque especial, Súmulas 323 e 548 do STJ "
         "e o mínimo existencial de R$ 600. Regras podem mudar; o guia indica as fontes oficiais para você conferir."),
        ("Como funciona a garantia?",
         "Você tem 7 dias a partir da compra. Se achar que o Nível 2 não serve para você, pede o reembolso e recebe o valor integral."),
    ]


def _cta_href():
    c = CONFIG["checkout"].strip()
    return esc(c) if c else esc(f"mailto:{DZ.EMAIL}?subject=Quero o Dívida Zero Nível 2")


def _jsonld(site):
    c = CONFIG
    org = {"@type": "Organization", "@id": f"{site}/#organizacao", "name": "DiasInvestindo", "url": f"{site}/",
           "email": DZ.EMAIL, "sameAs": ["https://www.instagram.com/diasinvestindo/"]}
    prod = {"@type": "Product", "@id": f"{site}{URL}#produto", "name": "Dívida Zero · Nível 2 — Guia Completo",
            "description": DESCRICAO, "brand": {"@id": f"{site}/#organizacao"}, "url": f"{site}{URL}",
            "offers": {"@type": "Offer", "price": f'{c["preco_numero"]:.2f}', "priceCurrency": "BRL",
                       "url": f"{site}{URL}#oferta", "availability": "https://schema.org/InStock"}}
    faqpage = {"@type": "FAQPage", "@id": f"{site}{URL}#faq", "mainEntity": [
        {"@type": "Question", "name": p, "acceptedAnswer": {"@type": "Answer", "text": r}} for p, r in faq()]}
    trilha = {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Início", "item": f"{site}/"},
        {"@type": "ListItem", "position": 2, "name": "Dívida Zero", "item": f"{site}/dividazero/"},
        {"@type": "ListItem", "position": 3, "name": "Nível 2", "item": f"{site}{URL}"}]}
    dados = {"@context": "https://schema.org", "@graph": [org, prod, faqpage, trilha]}
    return '<script type="application/ld+json">' + json.dumps(dados, ensure_ascii=False).replace("</", "<\\/") + "</script>\n"


def _meta_pixel():
    pid = DZ.CONFIG.get("meta_pixel", "").strip()
    if not pid:
        return ""
    return ('<script>\n'
            "!function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};"
            "if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;"
            "s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');\n"
            f"fbq('init','{esc(pid)}');fbq('track','PageView');\n"
            'document.addEventListener("click",function(ev){var a=ev.target.closest&&ev.target.closest(\'a[href^="https://pay.hotmart.com/"]\');'
            f'if(a){{fbq("track","InitiateCheckout",{{value:{CONFIG["preco_numero"]},currency:"BRL"}});if(window.gtag)gtag("event","begin_checkout",{{value:{CONFIG["preco_numero"]},currency:"BRL"}})}}}});\n'
            "</script>\n")


def pagina_nivel2(pagina, site, dados, arquivo_modelo):
    c = CONFIG
    corpo = open(arquivo_modelo, encoding="utf-8").read()
    trocas = {"faq": DZ_faq_html(), "preco": esc(c["preco"]), "preco_obs": esc(c["preco_obs"]),
              "garantia": esc(c["garantia"]), "cta": _cta_href()}
    corpo = re.sub(r"\{\{(\w+)\}\}", lambda m: trocas[m.group(1)], corpo)
    extra = ('<link rel="stylesheet" href="/assets/dividazero.css">\n<meta name="theme-color" content="#123A63">\n'
             + _jsonld(site) + DZ._SRC_JS + DZ._hotmart_launcher() + _meta_pixel())
    aviso = "Ferramenta educativa. Não constitui aconselhamento financeiro ou jurídico individual."
    args = dict(extra_head=extra, cheia=True, aviso=aviso)
    rascunho = pagina(TITULO, DESCRICAO, f"{site}{URL}", corpo, dados, **args)
    return pagina(TITULO, DESCRICAO, f"{site}{URL}", corpo, dados, csp=DZ._csp(rascunho), **args)


def DZ_faq_html():
    return "\n".join(f'<details class="dz-faq"><summary><h3>{esc(p)}</h3></summary><p>{esc(r)}</p></details>' for p, r in faq())


# ---------- página de oferta logo depois da compra do Nível 1 (funil da Hotmart "Dívida Zero N1 para N2", ID 311763) ----------
URL_OFERTA = "/dividazero/nivel-2/oferta/"
_WIDGET = ('<!-- HOTMART - Sales Funnel Widget -->\n<div id="hotmart-sales-funnel"></div>\n'
           '<script src="https://checkout.hotmart.com/lib/hotmart-checkout-elements.js"></script>\n'
           "<script>checkoutElements.init('salesFunnel').mount('#hotmart-sales-funnel')</script>\n")


def pagina_oferta(pagina, site, dados, arquivo_modelo):
    corpo = open(arquivo_modelo, encoding="utf-8").read().replace("{{widget}}", _WIDGET)
    extra = '<link rel="stylesheet" href="/assets/dividazero.css">\n<meta name="theme-color" content="#123A63">\n'
    titulo = "Sua compra foi confirmada: conheça o Nível 2 | DiasInvestindo"
    desc = "Oferta para quem acabou de comprar o Dívida Zero Nível 1."
    args = dict(extra_head=extra, cheia=True, indexar=False,
                aviso="Ferramenta educativa. Não constitui aconselhamento financeiro ou jurídico individual.")
    rascunho = pagina(titulo, desc, f"{site}{URL_OFERTA}", corpo, dados, **args)
    return pagina(titulo, desc, f"{site}{URL_OFERTA}", corpo, dados, csp=DZ._csp(rascunho), **args)


# ---------- páginas de obrigado do funil ----------
OBRIGADO = {
    "dividazero/obrigado": ("Nível 1", "O acesso ao Dívida Zero Nível 1 chega no seu e-mail, enviado pela Hotmart. Abra o arquivo 1 - Comece aqui e, em seguida, a Planilha Essencial.",
                            '<p>Quando o seu resultado mandar avançar, o Nível 2 está em <a href="/dividazero/nivel-2/">diasinvestindo.com.br/dividazero/nivel-2</a>.</p>'),
    "dividazero/obrigado-nivel-2": ("Níveis 1 e 2", "O acesso aos Níveis 1 e 2 do Dívida Zero chega no seu e-mail, enviado pela Hotmart, em duas mensagens. Comece pelo arquivo 1 - Comece aqui; o Guia Completo e a Planilha Completa entram quando você for montar o plano.", ""),
}


def paginas_obrigado(pagina, site, dados):
    saida = {}
    for caminho_, (nivel, texto, extra_txt) in OBRIGADO.items():
        corpo = (f'<div class="dz dz-up" id="dividazero"><section class="dz-up-topo">'
                 f'<p class="dz-up-ok">✓ Compra confirmada: Dívida Zero · {esc(nivel)}</p>'
                 f'<h1>Obrigado! Seu plano começa agora</h1><p class="dz-sub">{esc(texto)}</p>'
                 '<p>Não chegou em alguns minutos? Confira a caixa de spam e as promoções, ou acesse <a href="https://consumer.hotmart.com/">consumer.hotmart.com</a> com o e-mail da compra.</p>'
                 f'{extra_txt}<p>Dúvidas: <a href="mailto:{DZ.EMAIL}">{DZ.EMAIL}</a>.</p></section></div>')
        extra = '<link rel="stylesheet" href="/assets/dividazero.css">\n<meta name="theme-color" content="#123A63">\n'
        saida[caminho_] = pagina("Compra confirmada | DiasInvestindo", "Compra do Dívida Zero confirmada.", f"{site}/{caminho_}/",
                                 corpo, dados, extra_head=extra, cheia=True, indexar=False)
    return saida
