PAGINA = """<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 198 — Carreira em Tecnologia</title>
<style>
*{box-sizing:border-box}body{margin:0;font-family:system-ui,sans-serif;background:radial-gradient(1000px 600px at 85% -10%,#4d1225,#170a10 60%);color:#fff1f2;min-height:100vh}
.wrap{max-width:1120px;margin:0 auto;padding:28px 20px 48px}
nav{display:flex;gap:8px;flex-wrap:wrap}.pilula{border:1px solid #6d2438;background:rgba(255,255,255,.05);color:#fecdd3;border-radius:999px;padding:7px 14px;font-size:13px}
.pilula.ativa{background:#e11d48;color:#fff;border-color:#e11d48}
h1{font-size:clamp(30px,5vw,50px);margin:18px 0 4px}h1 span{color:#fb7185}
.sub{color:#d8a7b4;max-width:660px;line-height:1.55}
.grade{display:grid;grid-template-columns:1.15fr .85fr;gap:18px;margin-top:24px}@media(max-width:840px){.grade{grid-template-columns:1fr}}
.cartao{background:rgba(255,255,255,.045);border:1px solid rgba(251,113,133,.3);border-radius:22px;padding:22px;backdrop-filter:blur(8px)}
/* trilha herói: caminho com marcos-pílula */
.trilha{position:relative;height:330px;border-radius:16px;background:linear-gradient(180deg,#2a1019,#1c0a11);border:1px solid #5c1f31;overflow:hidden}
.trilha svg{width:100%;height:100%}
.marco{position:absolute;transform:translate(-50%,-50%);background:rgba(255,255,255,.07);border:1px solid #fb7185;color:#ffe4e6;border-radius:999px;padding:7px 14px;font-size:13px;white-space:nowrap;transition:.3s}
.marco.feito{background:#e11d48;color:#fff;box-shadow:0 0 16px rgba(225,29,72,.65)}
.numeros{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin-top:16px}
.num{background:rgba(255,255,255,.05);border-radius:16px;padding:14px;text-align:center}
.num b{font-size:30px;display:block;color:#fecdd3}.num span{color:#c9a3ad;font-size:12px;text-transform:uppercase;letter-spacing:.06em}
label{display:block;font-size:13px;color:#d8a7b4;margin:14px 0 6px}
select{width:100%;background:#2a1019;color:#fff1f2;border:1px solid #6d2438;border-radius:12px;padding:11px}
input[type=range]{width:100%;accent-color:#f43f5e}
label.check{display:flex;gap:10px;align-items:flex-start;margin:9px 0;color:#ffe4e6;line-height:1.45;cursor:pointer;font-size:14px}
label.check input{margin-top:3px;accent-color:#e11d48;width:17px;height:17px}
button{margin-top:16px;width:100%;background:linear-gradient(90deg,#be123c,#f43f5e);color:#fff;border:0;border-radius:999px;padding:14px;font-size:16px;cursor:pointer}
.fases{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:14px;margin-top:18px}
.fases h3{margin:0 0 6px;color:#fda4af;font-size:16px}.fases p{color:#d8a7b4;font-size:14px;line-height:1.55;margin:4px 0}
.lista{color:#ffe4e6;line-height:1.7;font-size:14px;padding-left:18px}
.alerta{background:rgba(251,113,133,.12);border:1px solid rgba(251,113,133,.45);border-radius:14px;padding:12px 14px;margin-top:12px;font-size:14px;line-height:1.55}
footer{color:#a87b88;font-size:13px;margin-top:28px;line-height:1.6}
</style></head><body><div class="wrap">
<nav><span class="pilula ativa">Trilhas</span><span class="pilula">Portfólio</span><span class="pilula">Primeiras vagas</span><span class="pilula">127.0.0.1:1980 · local</span></nav>
<h1>Carreira em <span>Tecnologia</span></h1>
<p class="sub">Trilhas, portfólio e primeiras vagas — um plano de 12 semanas do tamanho das suas horas reais. Escolha a trilha e caminhe marco a marco.</p>
<div class="grade">
<section class="cartao">
<div class="trilha" id="trilhaBox" aria-label="Trilha de carreira com marcos"></div>
<div class="numeros">
<div class="num"><b id="nHoras">–</b><span>horas em 12 sem</span></div>
<div class="num"><b id="nNota">–</b><span>prontidão</span></div>
<div class="num"><b id="nFase">4</b><span>fases do plano</span></div>
</div>
<div id="alertas"></div>
<p style="color:#d8a7b4;line-height:1.6" id="sinal"></p>
</section>
<section class="cartao">
<h2 style="margin-top:0">Monte seu plano</h2>
<label>Trilha</label>
<select id="trilha"></select>
<label>Horas por semana: <b id="vHoras">10 h</b></label>
<input type="range" id="horas" min="2" max="30" value="10" step="1">
<label>Portfólio e candidatura — o que já está pronto?</label>
<div id="checks"></div>
<button id="btn">Gerar plano de 12 semanas</button>
</section>
</div>
<h2 style="margin-top:30px">As 4 fases</h2>
<div class="fases" id="fases"></div>
<div class="grade">
<section class="cartao"><h2 style="margin-top:0">Fundamentos da trilha</h2><ul class="lista" id="fundamentos"></ul></section>
<section class="cartao"><h2 style="margin-top:0">Projetos de portfólio &amp; vagas-alvo</h2><ul class="lista" id="projetos"></ul><p style="color:#d8a7b4" id="vagas"></p></section>
</div>
<footer>ARA 198 · família 1xx Fundamentos &amp; Aprendizado · local e privado, zero dependências. Orientação educacional geral: mercado e requisitos variam por cidade e momento; nenhum plano garante vaga — ele organiza o esforço onde rende mais.</footer>
</div>
<script>
const $=id=>document.getElementById(id);
let D=null;
const MARCOS=[['fundamentos',14,78],['1º projeto',36,52],['portfólio',58,64],['candidaturas',79,36],['1ª vaga',91,18]];
function desenhaTrilha(progresso){
  let s='<svg viewBox="0 0 600 330" preserveAspectRatio="none"><path d="M40,265 C150,180 210,235 300,165 C390,95 470,140 565,55" fill="none" stroke="rgba(251,113,133,.3)" stroke-width="10" stroke-linecap="round"/></svg>';
  MARCOS.forEach((m,i)=>{
    s+='<span class="marco'+(i/4<=progresso?' feito':'')+'" style="left:'+m[1]+'%;top:'+m[2]+'%">'+m[0]+'</span>';
  });
  $('trilhaBox').innerHTML=s;
}
async function plano(){
  const marcados=D.checklist_portfolio.map((_,i)=>$('ck'+i).checked);
  const r=await fetch('/api/plano',{method:'POST',headers:{'Content-Type':'application/json'},
    body:JSON.stringify({trilha:$('trilha').value,horas_semana:+$('horas').value,nivel:1,marcados})});
  const p=await r.json();
  if(p.erro){$('alertas').innerHTML='<div class="alerta">'+p.erro+'</div>';return;}
  $('nHoras').textContent=p.total_horas_12_semanas+'h';
  $('nNota').textContent=p.prontidao.nota;
  $('sinal').innerHTML='<b>'+p.nome_trilha+'.</b> '+p.descricao+'<br><b>Sinal de pronto:</b> '+p.sinal_pronto+'<br><b>Ritmo:</b> '+p.ritmo+'. <b>Prontidão:</b> '+p.prontidao.faixa+'.';
  $('alertas').innerHTML=p.alertas.map(a=>'<div class="alerta">'+a+'</div>').join('');
  $('fases').innerHTML=p.fases.map(f=>'<article class="cartao"><h3>'+f.fase+'</h3><p>'+f.descricao+'</p><p><b>'+f.horas+' h</b> nesta fase</p></article>').join('');
  $('fundamentos').innerHTML=p.fundamentos.map(f=>'<li>'+f+'</li>').join('');
  $('projetos').innerHTML=p.projetos_portfolio.map(f=>'<li>'+f+'</li>').join('');
  $('vagas').innerHTML='<b>Vagas-alvo:</b> '+p.vagas_alvo.join(' · ');
  desenhaTrilha(p.prontidao.nota/100);
}
fetch('/api/demo').then(r=>r.json()).then(d=>{
  D=d;
  $('trilha').innerHTML=Object.entries(d.trilhas).map(([k,v])=>'<option value="'+k+'">'+v.nome+'</option>').join('');
  $('checks').innerHTML=d.checklist_portfolio.map((c,i)=>'<label class="check"><input type="checkbox" id="ck'+i+'"><span>'+c.item+'</span></label>').join('');
  plano();
});
$('horas').oninput=()=>{$('vHoras').textContent=$('horas').value+' h';plano();};
$('trilha').onchange=plano;$('btn').onclick=plano;
desenhaTrilha(0.2);
</script></body></html>
"""
