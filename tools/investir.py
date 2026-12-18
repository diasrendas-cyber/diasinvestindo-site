"""Página de vendas do guia "Como Começar a Investir" (/comecar-a-investir/), gerada por tools/gerar.py
a partir de conteudo/investir.html. Reaproveita o CSS, o rastreio e a política de segurança do Dívida Zero (dividazero.py).
Produto na Hotmart: ID 6305112, código K102055416N, oferta op55akvs (R$ 9,99)."""
import json, re
import dividazero as DZ

esc = DZ.esc
CONFIG = {"checkout": "https://pay.hotmart.com/K102055416N?off=op55akvs", "preco": "R$ 9,99", "preco_numero": 9.99,
          "preco_obs": "Pagamento único. Acesso imediato ao PDF e à revista interativa.",
          "garantia": "Garantia de 7 dias: se não servir para você, devolvemos o valor integral."}
TITULO = "Como começar a investir: guia em 10 passos | DiasInvestindo"
DESCRICAO = ("Guia em PDF e revista interativa para sair do zero e começar a investir com segurança: reserva no Tesouro e em CDB, "
             "teste de perfil, metas, imposto, primeiros passos na bolsa e um plano de 30 dias. R$ 9,99.")
URL = "/comecar-a-investir/"


def faq():
    return [
        ("Preciso ter muito dinheiro para começar?", "Não. O Tesouro Reserva aceita aplicações a partir de R$ 1 e a maioria dos outros títulos do Tesouro, a partir de R$ 30. O guia mostra por onde começar com pouco."),
        ("O guia diz em que ação ou fundo investir?", "Não. Ele não recomenda ativos específicos. Ensina a montar a reserva, descobrir o seu perfil, definir metas e escolher o tipo de investimento adequado a cada uma."),
        ("Tenho dívidas. Devo começar a investir?", "Primeiro quite ou negocie as dívidas caras, como cartão e cheque especial: nenhum investimento seguro rende o que elas cobram. O guia explica por quê e como começar a reserva enquanto paga."),
        ("As informações estão atualizadas?", "Sim, com as regras de dezembro de 2026: Selic, Tesouro Reserva, taxa de custódia, tabela do imposto de renda e limite do FGC, conferidos nas fontes oficiais."),
        ("Como recebo?", "Logo depois do pagamento, pelo e-mail da Hotmart. O PDF tem o link da revista interativa, que funciona no celular."),
        ("Como funciona a garantia?", "Você tem 7 dias a partir da compra. Se o guia não servir para você, pede o reembolso e recebe o valor integral."),
    ]


def _faq_html():
    return "\n".join(f'<details class="dz-faq"><summary><h3>{esc(p)}</h3></summary><p>{esc(r)}</p></details>' for p, r in faq())


def _jsonld(site):
    c = CONFIG
    org = {"@type": "Organization", "@id": f"{site}/#organizacao", "name": "DiasInvestindo", "url": f"{site}/"}
    prod = {"@type": "Product", "@id": f"{site}{URL}#produto", "name": "Como começar a investir", "description": DESCRICAO,
            "brand": {"@id": f"{site}/#organizacao"}, "url": f"{site}{URL}",
            "offers": {"@type": "Offer", "price": f'{c["preco_numero"]:.2f}', "priceCurrency": "BRL", "url": f"{site}{URL}#oferta",
                       "availability": "https://schema.org/InStock"}}
    faqpage = {"@type": "FAQPage", "@id": f"{site}{URL}#faq", "mainEntity": [
        {"@type": "Question", "name": p, "acceptedAnswer": {"@type": "Answer", "text": r}} for p, r in faq()]}
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": [org, prod, faqpage]}, ensure_ascii=False).replace("</", "<\\/") + "</script>\n"


def _pixel():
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


def pagina_investir(pagina, site, dados, arquivo_modelo):
    c = CONFIG
    corpo = open(arquivo_modelo, encoding="utf-8").read()
    trocas = {"faq": _faq_html(), "preco": esc(c["preco"]), "preco_obs": esc(c["preco_obs"]), "garantia": esc(c["garantia"]), "cta": esc(c["checkout"])}
    corpo = re.sub(r"\{\{(\w+)\}\}", lambda m: trocas[m.group(1)], corpo)
    extra = ('<link rel="stylesheet" href="/assets/dividazero.css">\n<meta name="theme-color" content="#123A63">\n'
             + _jsonld(site) + DZ._SRC_JS + DZ._hotmart_launcher() + _pixel())
    args = dict(extra_head=extra, cheia=True, aviso="Conteúdo educativo. Não constitui recomendação de investimento.")
    rascunho = pagina(TITULO, DESCRICAO, f"{site}{URL}", corpo, dados, **args)
    return pagina(TITULO, DESCRICAO, f"{site}{URL}", corpo, dados, csp=DZ._csp(rascunho), **args)
