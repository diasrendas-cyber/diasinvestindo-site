"""Revistas interativas do Dívida Zero.

Fontes (escritas à mão): conteudo/revistas/nivel-1.html e conteudo/revistas/nivel-2.html.
Rode: python3 tools/revistas.py  (e faça o commit/push). Gera:

- /dividazero/revista/                 amostra grátis da revista do Nível 1 (isca), liberada após o e-mail
- /dividazero/<ACESSO>/nivel-1/        revista completa do Nível 1, para quem comprou (fora do Google)
- /dividazero/<ACESSO>/nivel-2/        revista completa do Nível 2, para quem comprou (fora do Google)

O link de acesso vai para o comprador pela Hotmart. Para trocar o link, mude ACESSO e gere de novo.
"""
import os, re

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ACESSO = "acesso-ea02f457"
CHECKOUT = "https://pay.hotmart.com/M108815005A?off=zwb5hns8"
PRECO = "R$ 27"
GA4 = "G-E6MXKJ1MRD"
PIXEL = "2633042717161802"
API = "https://nkdyvbvbwdqkwvlwfcnr.supabase.co/functions/v1/inscrever-site"


def ler(n):
    return open(os.path.join(RAIZ, "conteudo", "revistas", n), encoding="utf-8").read()


def gravar(caminho, html):
    p = os.path.join(RAIZ, *caminho.strip("/").split("/"), "index.html")
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(html)
    print("gerado", "/" + caminho.strip("/") + "/")


def sub(s, a, b):
    assert a in s, a[:80]
    return s.replace(a, b)


def rastreio(lead=False):
    return (f'<script async src="https://www.googletagmanager.com/gtag/js?id={GA4}"></script>\n'
            f"<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag('js',new Date());gtag('config','{GA4}');</script>\n"
            "<script>!function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};"
            "if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;"
            "s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');"
            f"fbq('init','{PIXEL}');fbq('track','PageView');"
            'document.addEventListener("click",function(ev){var a=ev.target.closest&&ev.target.closest(\'a[href^="https://pay.hotmart.com/"]\');'
            'if(a){fbq("track","InitiateCheckout",{value:27,currency:"BRL"});gtag("event","begin_checkout",{value:27,currency:"BRL"})}});</script>\n')


def completa(fonte, titulo):
    h = ler(fonte)
    h = h.replace('<meta name="viewport"', '<meta name="robots" content="noindex,nofollow">\n<meta name="viewport"', 1)
    return h


def amostra():
    h = ler("nivel-1.html")
    h = sub(h, "<title>Revista Dívida Zero</title>", "<title>Revista Dívida Zero grátis | DiasInvestindo</title>")
    h = re.sub(r'<meta name="claude:search" content="[^"]*">',
               '<meta name="description" content="Revista interativa Dívida Zero, grátis: descubra em minutos quanto sobra no mês, se a parcela cobre os juros e em qual dos 5 perfis você está.">\n'
               '<meta property="og:title" content="Revista Dívida Zero grátis">\n'
               '<meta property="og:description" content="Descubra em minutos em qual dos 5 perfis de endividamento você está. Grátis.">\n'
               '<link rel="canonical" href="https://diasinvestindo.com.br/dividazero/revista/">', h)
    h = sub(h, "</head>", rastreio() + "</head>")
    h = sub(h, "<small>A revista do Guia Essencial · Nível 1</small>", "<small>Revista grátis · Nível 1</small>")
    # A revista do Nível 1 inteira (10 páginas) e mais duas: a oferta e a contracapa da marca
    h = sub(h, "const NP=10;", "const NP=12;")
    h = sub(h, '${n<10?"0"+n:n} / 10', '${n<10?"0"+n:n} / 12')
    h = sub(h, '[10,"Quem pode ajudar de graça"]];', '[10,"Quem pode ajudar de graça"],[11,"Faça com os seus números"]];')
    h = sub(h, '${fo(10,"Contracapa")}`', '${fo(10,"Ajuda gratuita")}`,\n__P11__')
    oferta = f'''11:()=>`<p class="kick">O próximo passo</p><h2 class="hd">Agora, com os seus números.</h2>
 <p class="lede">A revista mostrou o caminho com a família do exemplo. A Planilha Essencial faz as mesmas contas com a sua renda, os seus gastos e as suas dívidas.</p>
 <ul class="rules" style="grid-template-columns:1fr">{"".join(f'<li><b>{t}</b>{d}</li>' for t, d in [
    ("Planilha Essencial", "Três abas: Meu mês, Minhas dívidas e Meu resultado. Faz as contas sozinha e funciona no celular."),
    ("Guia Essencial", "Os cinco passos em PDF, com a mensagem pronta para negociar e o caminho de ajuda gratuita."),
    ("Seu perfil e o que pagar primeiro", "A lista das suas dívidas na ordem certa, marcada como manter em dia ou renegociar.")])}</ul>
 <div class="box" style="background:var(--navy);color:#fff;max-width:70cqi"><h3>Dívida Zero · Nível 1</h3>
  <span>Pagamento único, acesso imediato e garantia de 7 dias.</span>
  <b style="font-size:7cqi;font-weight:500;letter-spacing:-.05em">{PRECO}</b>
  <a class="btn or" href="{CHECKOUT}" target="_blank" rel="noopener" style="text-decoration:none;text-align:center;font-size:2.8cqi;padding:2cqi">Quero a planilha e o guia</a></div>
 <p class="sm">Se o seu perfil mandar avançar, o Nível 2 traz o Guia Completo, a Planilha Completa e o plano de 90 dias.</p>
 ${{fo(11,"Oferta")}}`,
12:()=>`<h2 class="signoff">Viva os dias investindo em você.</h2>
 <div class="colo"><p><b>Dívida Zero, Nível 1.</b> Revista do Guia Essencial, por Dias Investindo. Mais artigos e calculadoras em diasinvestindo.com.br.</p><p>Ferramenta educativa. Não constitui aconselhamento financeiro ou jurídico individual. Regras citadas valem em dezembro de 2026; o mínimo existencial está fixado em R$ 600 e pode ser revisto.</p></div>
 <div class="mark">Dias Investindo<small>@diasinvestindo</small></div>
 ${{fo(12,"Contracapa")}}`'''
    h = sub(h, "__P11__", oferta)
    h = sub(h, "${fo(10,\"Ajuda gratuita\")}`,", "${fo(10,\"Ajuda gratuita\")}`,")
    h = h.replace('<div class="colo"><p><b>Dívida Zero, Nível 1.</b> Revista do Guia Essencial. Continua no nível 2, com o Guia Completo e a Planilha Completa.</p>', '<div class="colo" style="display:none"><p>', 1)
    h = h.replace('<div class="mark">Dias Investindo<small>@diasinvestindo</small></div>\n ${fo(10', '${fo(10', 1)
    h = sub(h, ".p10{justify-content", ".p11{background:radial-gradient(circle closest-side,var(--sage) 98.5%,transparent 100%) right -24cqi bottom -26cqi/56cqi 56cqi no-repeat,var(--paper)}\n.p12{justify-content:space-between;background:radial-gradient(circle closest-side,var(--or) 98.5%,transparent 100%) right -12cqi bottom -4cqi/54cqi 54cqi no-repeat,var(--paper)}\n.p12 .colo{margin-top:auto}\n.p10{justify-content")
    # portão: o leitor deixa o e-mail e a revista abre
    portao = f'''<style>
.gate{{position:fixed;inset:0;z-index:100;background:rgba(12,12,11,.86);display:grid;place-items:center;padding:16px;overflow:auto}}
.gate[hidden]{{display:none}}
.gc{{background:var(--paper);color:var(--ink);max-width:440px;width:100%;border-radius:10px;padding:28px 26px;display:flex;flex-direction:column;gap:14px}}
.gc p{{margin:0}}.gc .k{{color:var(--or);font-weight:600;font-size:.85rem}}
.gc h2{{margin:0;font-size:1.9rem;line-height:1.05;letter-spacing:-.035em;font-weight:500}}
.gc input{{font:inherit;font-size:16px;padding:12px 14px;border:1px solid #BDB8AC;border-radius:6px;background:#fff;color:var(--ink);width:100%}}
.gc button{{font:inherit;font-weight:700;font-size:1rem;border:0;border-radius:6px;padding:14px;background:var(--or);color:#fff;cursor:pointer}}
.gc button:disabled{{opacity:.6}}
.gc small{{color:#5E6270;font-size:.8rem;line-height:1.4}}.gc small a{{color:inherit}}
.gc .gmsg{{font-size:.88rem;min-height:1.2em;margin:0}}.gc .gmsg.err{{color:var(--red)}}
.gc .hp{{position:absolute;left:-9999px}}
</style>
<div class="gate" id="gate" role="dialog" aria-modal="true" aria-labelledby="gate-t"><form class="gc" id="gate-f" novalidate>
<p class="k">Revista Dívida Zero · grátis</p>
<h2 id="gate-t">Descubra em 5 minutos em qual perfil de dívida você está.</h2>
<p>A revista interativa completa do Nível 1: você coloca os seus números e vê quanto sobra no mês, se a parcela cobre os juros, qual é o seu perfil e o que pagar primeiro. Deixe o e-mail para abrir.</p>
<label class="hp" for="g-site">Não preencha</label><input class="hp" id="g-site" name="site" tabindex="-1" autocomplete="off">
<input id="g-nome" name="nome" placeholder="Seu nome" autocomplete="given-name" aria-label="Seu nome">
<input id="g-email" name="email" type="email" placeholder="Seu melhor e-mail" autocomplete="email" required aria-label="Seu e-mail">
<button type="submit" id="g-btn">Abrir a revista grátis</button>
<p class="gmsg" id="g-msg" role="status"></p>
<small>Você também recebe os artigos do Dias Investindo por e-mail e pode sair quando quiser. Veja a <a href="/privacidade/">Política de Privacidade</a>.</small>
</form></div>
<script>
{{const g=document.getElementById("gate"),f=document.getElementById("gate-f"),m=document.getElementById("g-msg"),b=document.getElementById("g-btn");
let ok=false;try{{ok=localStorage.getItem("dz-revista")==="1"}}catch(e){{}}
if(ok)g.hidden=true;
const abrir=()=>{{try{{localStorage.setItem("dz-revista","1")}}catch(e){{}}g.hidden=true}};
f.addEventListener("submit",async ev=>{{ev.preventDefault();m.className="gmsg";
 const email=f.email.value.trim(),nome=f.nome.value.trim();
 if(!/^[^\\s@]+@[^\\s@]+\\.[^\\s@]{{2,}}$/.test(email)){{m.className="gmsg err";m.textContent="Confira o e-mail digitado.";f.email.focus();return}}
 if(!/(^|\\.)diasinvestindo\\.com\\.br$/.test(location.hostname)){{abrir();return}}
 b.disabled=true;b.textContent="Abrindo…";
 try{{const r=await fetch("{API}",{{method:"POST",headers:{{"Content-Type":"application/json"}},body:JSON.stringify({{email,nome,site:f.site.value,origem:"revista-dividazero"}})}});
  const j=await r.json().catch(()=>({{}}));
  if(r.ok&&j.ok){{try{{fbq("track","Lead");gtag("event","generate_lead",{{method:"revista"}})}}catch(e){{}}abrir()}}
  else{{m.className="gmsg err";m.textContent=j.erro||"Não foi possível concluir agora. Tente de novo em instantes."}}
 }}catch(e){{m.className="gmsg err";m.textContent="Sem conexão com o servidor. Tente de novo em instantes."}}
 b.disabled=false;b.textContent="Abrir a revista grátis"}});}}
</script>
'''
    h = sub(h, '<p id="live"', portao + '<p id="live"')
    return h


if __name__ == "__main__":
    gravar("dividazero/revista", amostra())
    gravar(f"dividazero/{ACESSO}/nivel-1", completa("nivel-1.html", "Nível 1"))
    gravar(f"dividazero/{ACESSO}/nivel-2", completa("nivel-2.html", "Nível 2"))
    # revista do guia "Como Começar a Investir" (link vai dentro do PDF do produto da Hotmart)
    gravar("comecar-a-investir/acesso-8e5cce15/revista", completa("investir.html", "Investir"))
