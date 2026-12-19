# Página do simulado (motor em JavaScript, dados em simulados.js). Executado dentro de build.py, depois de pos.py.
SIM_CSS = """<style>
.sbox{max-width:860px;margin:0 auto}
.shead{display:flex;align-items:center;gap:16px;background:var(--c);color:#fff;border-radius:20px;padding:20px 24px;margin:8px 0 18px}
.shead .disc{background:rgba(255,255,255,.18)!important}.shead b{font-size:24px;display:block}.shead small{opacity:.92}
.shead .rel{margin-left:auto;text-align:right;font-variant-numeric:tabular-nums}.shead .rel b{font-size:30px}
.prog{height:8px;background:#E6DED3;border-radius:99px;overflow:hidden;margin:0 0 16px}.prog i{display:block;height:100%;background:var(--c);transition:width .3s}
.qcard{background:#fff;border:1px solid var(--borda);border-radius:20px;padding:26px 28px}
.qcard .qt{display:flex;gap:10px;align-items:center;font-size:13px;font-weight:700;letter-spacing:.14em;color:var(--c);text-transform:uppercase}
.qcard .qt .num{background:var(--c);color:#fff;border-radius:999px;padding:2px 12px;letter-spacing:.06em}
.qcard .enun{font-size:20px;line-height:1.45;margin:12px 0 6px;font-weight:600}
.qcard .dica{font-size:14px;color:var(--fraco);margin-bottom:12px}
.alt{display:flex;gap:14px;align-items:flex-start;border:2px solid var(--borda);border-radius:14px;padding:14px 16px;margin:10px 0;cursor:pointer;background:#fff;transition:border-color .15s,background .15s;font-size:17px}
.alt:hover{border-color:var(--c)}.alt input{display:none}
.alt .lt{flex:none;width:32px;height:32px;border-radius:50%;display:grid;place-items:center;font-weight:700;background:#F3EDE5;color:var(--tinta)}
.alt.on{border-color:var(--c);background:#FBF7F2}.alt.on .lt{background:var(--c);color:#fff}
.alt.certa{border-color:#5E7D52;background:#F1F6EE}.alt.certa .lt{background:#5E7D52;color:#fff}
.alt.errada{border-color:#B04A1C;background:#FBEFEA}.alt.errada .lt{background:#B04A1C;color:#fff}
.nav{display:flex;gap:10px;flex-wrap:wrap;align-items:center;margin-top:18px}.nav .esp{flex:1}
.btn.cl{background:#fff;color:var(--tinta);border:1px solid var(--borda)}.btn.mk.on{background:#B5781E}
.grade{display:flex;flex-wrap:wrap;gap:6px;margin:16px 0}.grade button{width:38px;height:38px;border-radius:10px;border:1px solid var(--borda);background:#fff;font:inherit;font-weight:700;cursor:pointer}
.grade button.r{background:#EDE4D8}.grade button.m{box-shadow:inset 0 -4px 0 #B5781E}.grade button.at{outline:2px solid var(--c)}
.grade button.ok{background:#5E7D52;color:#fff;border-color:#5E7D52}.grade button.no{background:#B04A1C;color:#fff;border-color:#B04A1C}
.ini{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin:16px 0}.ini div{background:#fff;border:1px solid var(--borda);border-radius:16px;padding:16px;text-align:center}
.ini b{display:block;font-size:30px;color:var(--c)}.ini span{font-size:14px;color:var(--fraco)}
.resu{display:grid;grid-template-columns:240px 1fr;gap:24px;align-items:center;background:#fff;border:1px solid var(--borda);border-radius:20px;padding:24px}
.anel{position:relative;width:220px;height:220px}.anel svg{width:100%;height:100%;transform:rotate(-90deg)}
.anel .v{position:absolute;inset:0;display:grid;place-items:center;text-align:center}.anel .v b{font-size:48px;line-height:1}.anel .v span{font-size:14px;color:var(--fraco)}
.selo{display:inline-block;border-radius:999px;padding:5px 16px;font-weight:700;color:#fff}
.tema{display:grid;grid-template-columns:170px 1fr 64px;gap:10px;align-items:center;font-size:15px;margin:6px 0}
.tema .tr{height:12px;background:#EDE4D8;border-radius:99px;overflow:hidden}.tema .tr i{display:block;height:100%;border-radius:99px}
.rev .qcard{margin:14px 0}.rev .exp{background:#FBF4EC;border-radius:12px;padding:12px 16px;margin-top:10px;font-size:16px}
.tempo-baixo{animation:pisca 1s infinite}@keyframes pisca{50%{opacity:.55}}
@media(max-width:760px){.resu,.ini{grid-template-columns:1fr}.anel{margin:0 auto}.tema{grid-template-columns:1fr 1fr 54px}}
</style>"""

SIM_JS = r"""<script src="simulados.js"></script><script>
(function(){
const K=new URLSearchParams(location.search).get("s")||"psm",S=window.SIMS[K],R=document.getElementById("sim");
if(!S){R.innerHTML='<p>Simulado não encontrado. <a href="simulados.html">Voltar aos simulados</a>.</p>';return}
document.documentElement.style.setProperty("--c","#"+S.cor);document.title="Simulado "+S.nome+" · Scrum Master e Product Owner 2026";
const L="ABCDEFGH",esc=s=>s.replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
let Q=[],resp=[],marc=[],at=0,fim=0,tim=null;
function emb(a){a=a.slice();for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a}
function head(extra){return `<div class="shead"><span class="disc" style="background:#${S.cor}"><span class="i" style="--i:url(ic/${S.icn||'timer'}.svg)"></span></span><div><b>Simulado ${S.nome}</b><small>${esc(S.titulo)}</small></div>${extra||""}</div>`}
function inicio(){
 let m=null;try{m=JSON.parse(localStorage.getItem("smpo2026:sim:"+K)||"null")}catch(x){}
 R.innerHTML=head()+`<div class="ini"><div><b>${S.qs.length}</b><span>questões</span></div><div><b>${S.min} min</b><span>no ritmo da prova</span></div><div><b>85%</b><span>nota mínima</span></div></div>
 <div class="qcard"><p style="margin-top:0"><b>Como funciona.</b> Uma questão por tela. Quando a questão pede mais de uma resposta, o enunciado diz quantas. Você pode marcar questões para revisar e voltar a elas antes de entregar. Ao fim do tempo, o simulado é entregue sozinho.</p>
 ${m?`<p class="salvo">Seu melhor resultado: <b>${m.p}%</b> em ${m.d}.</p>`:""}
 <div class="nav"><button class="btn l" id="go"><span class="i" style="--i:url(ic/play.svg)"></span> Começar agora</button><a class="btn cl" href="simulados.html">Voltar aos simulados</a></div></div>`;
 document.getElementById("go").onclick=comecar;}
function comecar(){Q=emb(S.qs).map(q=>{const ord=emb(q.o.map((_,i)=>i));return{...q,ord}});resp=Q.map(()=>[]);marc=Q.map(()=>false);at=0;fim=Date.now()+S.min*60000;tim=setInterval(rel,1000);tela()}
function rel(){const r=Math.max(0,fim-Date.now()),el=document.getElementById("rel");if(el){const mm=Math.floor(r/60000),ss=Math.floor(r%60000/1000);el.textContent=mm+":"+String(ss).padStart(2,"0");el.parentElement.classList.toggle("tempo-baixo",r<60000)}if(r<=0)entregar(true)}
function tela(){
 const q=Q[at],multi=q.c.length>1,feitas=resp.filter(r=>r.length).length;
 R.innerHTML=head(`<div class="rel"><small>TEMPO</small><br><b id="rel">--:--</b></div>`)+`<div class="prog"><i style="width:${feitas/Q.length*100}%"></i></div>
 <div class="qcard"><div class="qt"><span class="num">${at+1} de ${Q.length}</span>${esc(q.t)}</div><div class="enun">${esc(q.q)}</div>${multi?`<div class="dica">Escolha ${q.c.length} alternativas.</div>`:""}
 ${q.ord.map((oi,k)=>`<label class="alt${resp[at].includes(oi)?" on":""}"><input type="${multi?"checkbox":"radio"}" name="a" value="${oi}"${resp[at].includes(oi)?" checked":""}><span class="lt">${L[k]}</span><span>${esc(q.o[oi])}</span></label>`).join("")}
 <div class="nav"><button class="btn cl" id="ant"${at?"":" disabled"}>Anterior</button><button class="btn mk${marc[at]?" on":""}" id="mk">${marc[at]?"Marcada para revisar":"Marcar para revisar"}</button><span class="esp"></span>
 ${at<Q.length-1?'<button class="btn l" id="prx">Próxima</button>':'<button class="btn l" id="ent">Entregar o simulado</button>'}</div></div>
 <div class="grade">${Q.map((_,i)=>`<button class="${resp[i].length?"r":""}${marc[i]?" m":""}${i===at?" at":""}" data-i="${i}">${i+1}</button>`).join("")}</div>
 <div class="nav"><span class="esp"></span><button class="btn cl" id="ent2">Entregar agora</button></div>`;
 rel();
 R.querySelectorAll(".alt input").forEach(inp=>inp.onchange=()=>{const v=+inp.value;if(multi){resp[at]=[...R.querySelectorAll(".alt input:checked")].map(x=>+x.value)}else resp[at]=[v];R.querySelectorAll(".alt").forEach(l=>l.classList.toggle("on",l.querySelector("input").checked));R.querySelector(".prog i").style.width=resp.filter(r=>r.length).length/Q.length*100+"%";R.querySelector(`.grade [data-i="${at}"]`).classList.toggle("r",resp[at].length>0)});
 const g=(id,f)=>{const b=document.getElementById(id);if(b)b.onclick=f};
 g("ant",()=>{at--;tela()});g("prx",()=>{at++;tela()});g("mk",()=>{marc[at]=!marc[at];tela()});
 g("ent",()=>confirmar());g("ent2",()=>confirmar());
 R.querySelectorAll(".grade button").forEach(b=>b.onclick=()=>{at=+b.dataset.i;tela()});window.scrollTo({top:0,behavior:"smooth"})}
function confirmar(){const sem=resp.filter(r=>!r.length).length;const box=document.createElement("div");box.className="qcard";box.style.marginTop="14px";
 box.innerHTML=`<p style="margin-top:0"><b>Entregar o simulado?</b> ${sem?`Há ${sem} ${sem>1?"questões":"questão"} sem resposta.`:"Todas as questões foram respondidas."}</p><div class="nav"><button class="btn l" id="sim1">Entregar</button><button class="btn cl" id="nao1">Continuar respondendo</button></div>`;
 const old=R.querySelector("#confbox");if(old)old.remove();box.id="confbox";R.appendChild(box);box.scrollIntoView({behavior:"smooth"});
 document.getElementById("sim1").onclick=()=>entregar(false);document.getElementById("nao1").onclick=()=>box.remove()}
function certa(i){const a=resp[i].slice().sort(),c=Q[i].c.slice().sort();return a.length===c.length&&a.every((v,k)=>v===c[k])}
function entregar(tempo){clearInterval(tim);const ok=Q.map((_,i)=>certa(i)),n=ok.filter(Boolean).length,p=Math.round(n/Q.length*100),pass=p>=85;
 try{const m=JSON.parse(localStorage.getItem("smpo2026:sim:"+K)||"null");if(!m||p>m.p)localStorage.setItem("smpo2026:sim:"+K,JSON.stringify({p,d:new Date().toLocaleDateString("pt-BR")}))}catch(x){}
 const temas={};Q.forEach((q,i)=>{temas[q.t]=temas[q.t]||[0,0];temas[q.t][1]++;if(ok[i])temas[q.t][0]++});
 const cor=pass?"#5E7D52":(p>=70?"#B5781E":"#B04A1C"),C=2*Math.PI*96;
 R.innerHTML=head()+`${tempo?'<div class="exemplo"><b>O tempo acabou.</b> O simulado foi entregue automaticamente.</div>':""}
 <div class="resu"><div class="anel"><svg viewBox="0 0 220 220"><circle cx="110" cy="110" r="96" fill="none" stroke="#EDE4D8" stroke-width="18"/><circle cx="110" cy="110" r="96" fill="none" stroke="${cor}" stroke-width="18" stroke-linecap="round" stroke-dasharray="${C*p/100} ${C}"/></svg><div class="v"><div><b>${p}%</b><br><span>${n} de ${Q.length} certas</span></div></div></div>
 <div><span class="selo" style="background:${cor}">${pass?"Aprovado no simulado":"Abaixo da nota mínima de 85%"}</span>
 <p>${pass?"Bom resultado. Repita o simulado em outro dia e faça também os simulados abertos da Scrum.org antes de agendar a prova.":"Revise as explicações abaixo, volte ao Guia do Scrum nos temas com menor acerto e faça o simulado de novo amanhã."}</p>
 <div><b style="font-size:14px;letter-spacing:.14em;color:var(--fraco)">ACERTO POR TEMA</b>${Object.entries(temas).sort((a,b)=>a[1][0]/a[1][1]-b[1][0]/b[1][1]).map(([t,[a,b]])=>{const pc=Math.round(a/b*100);return `<div class="tema"><span>${esc(t)}</span><span class="tr"><i style="width:${pc}%;background:${pc>=85?"#5E7D52":pc>=60?"#C9A24D":"#B04A1C"}"></i></span><b>${a}/${b}</b></div>`}).join("")}</div>
 <div class="nav"><button class="btn l" id="denovo">Fazer de novo, em outra ordem</button><a class="btn cl" href="simulados.html">Outros simulados</a></div></div></div>
 <div class="grade">${Q.map((_,i)=>`<button class="${ok[i]?"ok":"no"}" data-i="${i}">${i+1}</button>`).join("")}</div>
 <div class="rev"><h2 style="margin-top:24px">Revisão <em>comentada</em></h2>${Q.map((q,i)=>`<div class="qcard" id="r${i}"><div class="qt"><span class="num">${i+1}</span>${esc(q.t)} · ${ok[i]?'<span class="ok">certa</span>':'<span class="nao">errada</span>'}</div><div class="enun">${esc(q.q)}</div>
 ${q.ord.map((oi,k)=>`<div class="alt ${q.c.includes(oi)?"certa":(resp[i].includes(oi)?"errada":"")}"><span class="lt">${L[k]}</span><span>${esc(q.o[oi])}${resp[i].includes(oi)?" <b>(sua resposta)</b>":""}</span></div>`).join("")}
 <div class="exp"><b>Por quê:</b> ${esc(q.x)}</div></div>`).join("")}</div>`;
 document.getElementById("denovo").onclick=inicio;R.querySelectorAll(".grade button").forEach(b=>b.onclick=()=>document.getElementById("r"+b.dataset.i).scrollIntoView({behavior:"smooth"}));window.scrollTo({top:0,behavior:"smooth"})}
inicio();})();
</script>"""

simp = f'<main><div class="sbox" id="sim"></div><p class="ex-nota" style="text-align:center">Questões originais, conferidas no Guia do Scrum 2020. Elas não reproduzem as provas da Scrum.org.</p></main>'
(DOCS / "simulado.html").write_text(pagina("Simulado · Scrum Master e Product Owner 2026", POS_CSS + SIM_CSS + simp + SIM_JS, "simulado", "simulados"), encoding="utf-8")
