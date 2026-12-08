"""Página de vendas do Dívida Zero (/dividazero/), gerada por tools/gerar.py a partir de conteudo/dividazero.html.

TUDO O QUE VOCÊ PRECISA PREENCHER OU TROCAR ESTÁ NO DICIONÁRIO CONFIG ABAIXO.
Depois de editar, rode: python3 tools/gerar.py  (e faça o commit/push).
"""
import base64, hashlib, html, json, re

esc = lambda t: html.escape(str(t if t is not None else ""), quote=True)

CONFIG = {
    # Link do checkout (Hotmart, Kiwify...). Enquanto estiver vazio, os botões de compra
    # abrem um e-mail para contato@diasinvestindo.com.br, para nenhum clique se perder.
    "checkout": "https://pay.hotmart.com/M108815005A",
    # Preço de teste (dez/2026). Trocar aqui troca em toda a página e nos dados estruturados.
    "preco": "R$ 69,90",
    "preco_numero": 69.90,
    "preco_obs": "Preço de lançamento, válido até 31/12/2026. Pagamento único, sem mensalidade.",
    "garantia": "Garantia de 7 dias: se não servir para você, devolvemos o valor integral.",
    # Conta da Hotmart para o script do Launcher (vazio = sem o script).
    "hotmart_account": "bfbceefc-f214-3153-b635-a2342f290df9",
    # Google Analytics 4 (ex.: "G-XXXXXXX"). Vazio = sem GA.
    "ga4": "G-E6MXKJ1MRD",
}

TITULO = "Dívida Zero: diagnóstico e plano para sair das dívidas | DiasInvestindo"
DESCRICAO = "Dois guias e duas planilhas que mostram, em 15 minutos, quanto sobra no mês, qual é a sua situação e o que pagar primeiro. R$ 69,90, pagamento único."
URL = "/dividazero/"
EMAIL = "contato@diasinvestindo.com.br"


def faq():
    return [
        ("O Dívida Zero negocia as dívidas por mim?",
         "Não. Ele mostra o que pagar primeiro, quais dívidas precisam ser renegociadas e como negociar com segurança, com uma mensagem pronta para a contraproposta. A conversa com o credor é sua, sempre pelo canal oficial dele."),
        ("É empréstimo ou promessa de limpar o nome?",
         "Não. O Dívida Zero não empresta dinheiro, não cobra taxa para liberar acordo e não promete desconto. É um material de organização: você descobre a sua situação e segue um plano."),
        ("Preciso entender de planilha?",
         "Não. A Planilha Essencial tem três abas e faz as contas sozinha: você digita a renda, os gastos e as dívidas, e ela mostra o seu perfil e a lista do que pagar primeiro. Ela vem preenchida com um exemplo para você ver como fica antes de colocar os seus números."),
        ("Funciona no celular?",
         "A Planilha Essencial foi feita para funcionar no celular. Os guias são PDFs. A Planilha Completa, do nível 2, é mais confortável no computador."),
        ("E se nem o essencial cabe no mês?",
         "O guia trata disso. Nos perfis 4 e 5, a orientação é proteger primeiro casa, comida e saúde, renegociar o que não cabe e procurar ajuda gratuita no Procon ou na Defensoria Pública, com a lista do que levar ao atendimento."),
        ("Meus dados ficam com quem?",
         "Com você. A planilha é um arquivo seu: nada do que você digita é enviado para nós."),
        ("Como funciona a garantia?",
         "Você tem 7 dias a partir da compra. Se achar que o Dívida Zero não serve para você, pede o reembolso e recebe o valor integral."),
    ]


def _faq_html():
    return "\n".join(f'<details class="dz-faq"><summary><h3>{esc(p)}</h3></summary><p>{esc(r)}</p></details>' for p, r in faq())


def _cta_href():
    c = CONFIG["checkout"].strip()
    if c:
        return esc(c)
    return esc(f"mailto:{EMAIL}?subject=Quero o Dívida Zero")


def _jsonld(site):
    c = CONFIG
    org = {"@type": "Organization", "@id": f"{site}/#organizacao", "name": "DiasInvestindo", "url": f"{site}/",
           "email": EMAIL, "sameAs": ["https://www.instagram.com/diasinvestindo/"]}
    prod = {"@type": "Product", "@id": f"{site}{URL}#produto", "name": "Dívida Zero — Diagnóstico e plano para sair das dívidas",
            "description": DESCRICAO, "brand": {"@id": f"{site}/#organizacao"}, "url": f"{site}{URL}",
            "offers": {"@type": "Offer", "price": f'{c["preco_numero"]:.2f}', "priceCurrency": "BRL",
                       "url": f"{site}{URL}#oferta", "availability": "https://schema.org/InStock"}}
    faqpage = {"@type": "FAQPage", "@id": f"{site}{URL}#faq", "mainEntity": [
        {"@type": "Question", "name": p, "acceptedAnswer": {"@type": "Answer", "text": r}} for p, r in faq()]}
    trilha = {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Início", "item": f"{site}/"},
        {"@type": "ListItem", "position": 2, "name": "Dívida Zero", "item": f"{site}{URL}"}]}
    dados = {"@context": "https://schema.org", "@graph": [org, prod, faqpage, trilha]}
    return '<script type="application/ld+json">' + json.dumps(dados, ensure_ascii=False).replace("</", "<\\/") + "</script>\n"


def pagina_dividazero(pagina, site, dados, arquivo_modelo):
    c = CONFIG
    corpo = open(arquivo_modelo, encoding="utf-8").read()
    trocas = {"faq": _faq_html(), "preco": esc(c["preco"]), "preco_obs": esc(c["preco_obs"]),
              "garantia": esc(c["garantia"]), "cta": _cta_href()}
    corpo = re.sub(r"\{\{(\w+)\}\}", lambda m: trocas[m.group(1)], corpo)
    ga = ""  # o GA4 entra pela moldura comum (gerar.py: GA_HEAD); CONFIG["ga4"] só libera o GA na CSP
    extra = ('<link rel="stylesheet" href="/assets/dividazero.css">\n<meta name="theme-color" content="#123A63">\n'
             + _jsonld(site) + ga + _SRC_JS + _hotmart_launcher())
    aviso = "Ferramenta educativa. Não constitui aconselhamento financeiro ou jurídico individual."
    args = dict(extra_head=extra, cheia=True, aviso=aviso)
    rascunho = pagina(TITULO, DESCRICAO, f"{site}{URL}", corpo, dados, **args)
    return pagina(TITULO, DESCRICAO, f"{site}{URL}", corpo, dados, csp=_csp(rascunho), **args)


# Repassa o ?src= da página (ex.: ads-dz-a1) para o checkout da Hotmart, para a origem aparecer em cada venda.
_SRC_JS = ('<script>document.addEventListener("DOMContentLoaded",function(){var s=new URLSearchParams(location.search).get("src");'
           'if(!s)return;s=s.replace(/[^A-Za-z0-9_-]/g,"").slice(0,60);'
           'document.querySelectorAll(\'a[href^="https://pay.hotmart.com/"]\').forEach(function(a){var u=new URL(a.href);u.searchParams.set("src",s);a.href=u.toString();});});</script>\n')


def _hotmart_launcher():
    """Script do Hotmart Launcher, como a Hotmart fornece, antes do </head>."""
    conta = CONFIG.get("hotmart_account", "").strip()
    if not conta:
        return ""
    return ('<script id="hotmart_launcher_script">\n'
            "(function(l,a,u,n,c,h,e,r){l['HotmartLauncherObject']=c;l[c]=l[c]||function(){\n"
            "(l[c].q=l[c].q||[]).push(arguments)},l[c].l=1*new Date();h=a.createElement(u),\n"
            "e=a.getElementsByTagName(u)[0];h.async=1;h.src=n;e.parentNode.insertBefore(h,e)\n"
            "})(window,document,'script','//launcher.hotmart.com/launcher.js','hot');\n"
            f"hot('account','{esc(conta)}');\n"
            "</script>\n")


def _csp(html_):
    """Política rígida (página sem anúncios): só scripts do próprio site e os blocos embutidos conferidos por hash."""
    hashes = []
    for m in re.finditer(r"<script(?![^>]*\bsrc=)(?![^>]*application/ld\+json)[^>]*>(.*?)</script>", html_, re.S):
        dig = base64.b64encode(hashlib.sha256(m.group(1).encode("utf-8")).digest()).decode()
        hashes.append(f"'sha256-{dig}'")
    ga = CONFIG.get("ga4")
    hm = ["https://*.hotmart.com"] if CONFIG.get("hotmart_account") else []
    script = " ".join(["'self'"] + hashes + (["https://www.googletagmanager.com"] if ga else []) + hm)
    conecta = "'self' https://api.coingecko.com" + (" https://*.google-analytics.com https://*.analytics.google.com https://www.googletagmanager.com" if ga else "") + (" https://*.hotmart.com" if hm else "")
    return ("default-src 'self'; " f"script-src {script}; " "style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; "
            "font-src https://fonts.gstatic.com; " "img-src 'self' data:" + (" https://*.google-analytics.com https://www.googletagmanager.com" if ga else "") + (" https://*.hotmart.com" if hm else "") + "; "
            f"connect-src {conecta}; " "frame-src " + ("https://*.hotmart.com" if hm else "'none'") + "; object-src 'none'; base-uri 'self'; form-action 'self'; upgrade-insecure-requests")


# ---------------------------------------------------------------- teste de perfil (/dividazero/teste/)
TESTE_URL = "/dividazero/teste/"
TESTE_TITULO = "Teste grátis: qual é o seu perfil financeiro? | Dívida Zero"
TESTE_DESCRICAO = "Responda 5 perguntas sobre o mês da sua casa e descubra em qual dos 5 perfis você está e qual é o próximo passo. Grátis, em 2 minutos."
TESTE_API = "https://nkdyvbvbwdqkwvlwfcnr.supabase.co"


def pagina_teste(pagina, site, dados, arquivo_modelo):
    corpo = open(arquivo_modelo, encoding="utf-8").read()
    extra = ('<link rel="stylesheet" href="/assets/dividazero.css">\n<meta name="theme-color" content="#123A63">\n'
             '<script src="/assets/dividazero-teste.js" defer></script>\n')
    aviso = "Ferramenta educativa. Não constitui aconselhamento financeiro ou jurídico individual."
    args = dict(extra_head=extra, cheia=True, aviso=aviso)
    rascunho = pagina(TESTE_TITULO, TESTE_DESCRICAO, f"{site}{TESTE_URL}", corpo, dados, **args)
    csp = _csp(rascunho).replace("connect-src 'self'", f"connect-src 'self' {TESTE_API}", 1)
    return pagina(TESTE_TITULO, TESTE_DESCRICAO, f"{site}{TESTE_URL}", corpo, dados, csp=csp, **args)
