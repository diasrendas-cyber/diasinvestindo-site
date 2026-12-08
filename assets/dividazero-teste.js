/* Dívida Zero: teste de perfil (/dividazero/teste/). As contas rodam no navegador; só perfil, nome e e-mail vão para o servidor. */
(function(){
"use strict";
var API="https://nkdyvbvbwdqkwvlwfcnr.supabase.co/functions/v1/teste-divida-zero";
var live=/(^|\.)diasinvestindo\.com\.br$/.test(location.hostname);
var MINEX=600;
var f=document.getElementById("dzt-form"),res=document.getElementById("dzt-res"),erro=document.getElementById("dzt-erro"),btn=document.getElementById("dzt-ok");
if(!f)return;
function num(id){var v=(document.getElementById(id).value||"").replace(/[^\d,.-]/g,"");
  if(v.indexOf(",")>=0)v=v.replace(/\./g,"").replace(",",".");else if(/\.\d{3}($|\.)/.test(v))v=v.replace(/\./g,"");
  var n=parseFloat(v);return isNaN(n)?null:n}
function brl(v){return "R$ "+Math.round(v).toLocaleString("pt-BR")}
var PERFIS={
 1:{nome:"Prevenção",diz:"Sobra dinheiro com folga e nenhuma dívida cobra juros altos.",passo:"Mantenha o controle todo mês e complete a reserva de emergência. O próximo passo é se preparar para investir.",ajuda:false},
 2:{nome:"Organização",diz:"As parcelas cabem com folga, mas ainda existe dívida cara.",passo:"Use a folga para quitar primeiro as dívidas mais caras, como cartão e cheque especial. Cada mês a menos nelas economiza juros.",ajuda:false},
 3:{nome:"Recuperação",diz:"As parcelas cabem, mas com pouca margem para imprevistos.",passo:"Negocie as dívidas caras para baixar as parcelas e siga uma ordem de pagamento. Antes de qualquer acordo, compare o custo total.",ajuda:false},
 4:{nome:"Crítico",diz:"Mesmo sem gastos extras, o que sobra não cobre as parcelas mínimas.",passo:"Proteja primeiro casa, comida, saúde e transporte. Decida quais parcelas manter e procure os credores das outras antes de atrasar mais, com uma proposta que caiba. O Procon pode ajudar na negociação.",ajuda:true},
 5:{nome:"Superendividamento potencial",diz:"Depois do essencial, a renda não paga as parcelas mínimas ou sobra menos que R$ 600 para viver.",passo:"Não feche novos acordos antes de buscar ajuda gratuita. O Procon pode reunir os credores numa conciliação, e a Defensoria Pública pode pedir a repactuação das dívidas, preservando o mínimo existencial.",ajuda:true}
};
function perfil(R,G,E,P,cara){var disp=R-G,folga=disp-P,rde=R-E;
  if(P<=0)return 1;
  if(rde<P||rde-P<MINEX)return 5;
  if(disp<P)return 4;
  if(P/R>0.30||folga<0.10*R)return 3;
  if(cara==="nao")return 1;
  return 2}
function mostrar(p,R,G,E,P){var x=PERFIS[p],disp=R-G,folga=disp-P;
  var src="teste-perfil-"+p;
  var h='<span class="dz-selo">Seu resultado</span><h2>Perfil '+p+': '+x.nome+'</h2><p class="dzt-lead">'+x.diz+'</p>'+
   '<div class="dzt-contas"><div><span>Sobra antes das dívidas</span><b>'+brl(disp)+'</b></div><div><span>Parcelas mínimas</span><b>'+brl(P)+'</b></div><div><span>Folga no mês</span><b class="'+(folga<0?"neg":"")+'">'+brl(folga)+'</b></div></div>'+
   '<div class="dzt-escada" aria-hidden="true">'+[1,2,3,4,5].map(function(n){return '<span class="'+(n===p?"on":"")+'">'+n+'</span>'}).join("")+'</div>'+
   '<h3>Seu próximo passo</h3><p>'+x.passo+'</p>';
  if(x.ajuda)h+='<p class="dzt-ajuda-box"><b>Ajuda gratuita:</b> <a href="https://sindecnacional.mj.gov.br/report/Mapa" target="_blank" rel="noopener">lista oficial de Procons</a> e <a href="https://www.cnj.jus.br/poder-judiciario/defensoria-publica/" target="_blank" rel="noopener">Defensorias Públicas</a>.</p>';
  h+='<div class="dzt-oferta"><h3>Monte o plano completo com os seus números</h3><p>O Dívida Zero traz 2 guias e 2 planilhas: a lista do que pagar primeiro, as estratégias de quitação e modelos prontos para negociar com segurança.</p>'+
   '<div class="dz-btns"><a class="dz-btn" href="/dividazero/?src='+src+'">Conhecer o Dívida Zero</a><button class="dz-btn2" type="button" id="dzt-refazer">Refazer o teste</button></div></div>';
  res.innerHTML=h;res.hidden=false;f.hidden=true;res.focus();window.scrollTo({top:res.getBoundingClientRect().top+window.scrollY-20,behavior:"smooth"});
  document.getElementById("dzt-refazer").addEventListener("click",function(){res.hidden=true;f.hidden=false;f.scrollIntoView({behavior:"smooth"})});
  if(typeof window.gtag==="function")window.gtag("event","teste_perfil_resultado",{perfil:p});
}
f.addEventListener("submit",function(ev){ev.preventDefault();erro.textContent="";
  var R=num("dzt-renda"),G=num("dzt-gastos"),E=num("dzt-essencial"),P=num("dzt-parcelas");
  var c=f.querySelector('input[name="cara"]:checked');
  if(R===null||R<=0){erro.textContent="Informe quanto entra por mês (pergunta 1).";return}
  if(G===null||G<0){erro.textContent="Informe os gastos da casa (pergunta 2).";return}
  if(E===null||E<0){erro.textContent="Informe a parte essencial dos gastos (pergunta 3).";return}
  if(E>G){erro.textContent="A parte essencial (pergunta 3) não pode ser maior que o total de gastos (pergunta 2).";return}
  if(P===null||P<0){erro.textContent="Informe a soma das parcelas, ou 0 (pergunta 4).";return}
  if(!c){erro.textContent="Responda a pergunta 5.";return}
  var email=(document.getElementById("dzt-mail").value||"").trim(),nome=(document.getElementById("dzt-nome").value||"").trim();
  if(!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email)){erro.textContent="Confira o e-mail para receber o resultado.";document.getElementById("dzt-mail").focus();return}
  var p=perfil(R,G,E,P,c.value);
  if(!live){mostrar(p,R,G,E,P);return}
  btn.disabled=true;btn.textContent="Calculando…";
  fetch(API,{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({email:email,nome:nome,perfil:p,site:document.getElementById("dzt-site").value})})
   .catch(function(){}).then(function(){btn.disabled=false;btn.textContent="Ver o meu perfil";mostrar(p,R,G,E,P)});
});
})();
