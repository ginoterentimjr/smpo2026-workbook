# Certificado para imprimir (A4 paisagem) e página pública de verificação. Executado dentro de build.py.
API_CERT = open("/home/claude/pulso/servico/api.txt").read().strip()
URL_WB = "https://ginoterentimjr.github.io/smpo2026-workbook/"

CERT_HTML = f'''<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Certificado · Scrum Master e Product Owner 2026</title><link rel="icon" href="img/logo-gt-mark.png">
<style>
@font-face{{font-family:Poppins;font-weight:400;src:url(fonts/Poppins-Regular.ttf)}}@font-face{{font-family:Poppins;font-weight:500;src:url(fonts/Poppins-Medium.ttf)}}
@font-face{{font-family:Poppins;font-weight:700;src:url(fonts/Poppins-Bold.ttf)}}@font-face{{font-family:Lora;font-style:italic;src:url(fonts/Lora-Italic.ttf)}}
@page{{size:A4 landscape;margin:0}}
*{{box-sizing:border-box}}html,body{{margin:0;background:#2A211C;font-family:Poppins,sans-serif;color:#2A211C}}
.barra{{display:flex;gap:12px;justify-content:center;align-items:center;padding:16px;color:#E8DED4;font-size:15px;flex-wrap:wrap}}
.barra button{{font:700 15px Poppins,sans-serif;border:0;border-radius:999px;padding:12px 22px;background:linear-gradient(90deg,#C9A24D,#E7C972);color:#1B1512;cursor:pointer}}
.folha{{width:297mm;height:210mm;margin:0 auto 30px;background:#FBF8F2;position:relative;overflow:hidden;box-shadow:0 20px 50px rgba(0,0,0,.45)}}
.folha:before{{content:"";position:absolute;inset:9mm;border:1.2mm solid #C9A24D;border-radius:2mm}}
.folha:after{{content:"";position:absolute;inset:12mm;border:.35mm solid #C9A24D;border-radius:1mm}}
.hex{{position:absolute;right:-30mm;top:-30mm;width:150mm;opacity:.13}}
.hex2{{position:absolute;left:-40mm;bottom:-46mm;width:150mm;opacity:.09;transform:rotate(18deg)}}
.faixa{{position:absolute;left:0;top:0;bottom:0;width:7mm;background:linear-gradient(180deg,#E5662C,#B04A1C)}}
.cont{{position:absolute;inset:22mm 26mm 18mm;display:flex;flex-direction:column;align-items:center;text-align:center}}
.marca{{display:flex;align-items:center;gap:4mm}}.marca img{{height:15mm}}.marca div{{text-align:left;font-weight:700;letter-spacing:.14em;font-size:4mm;line-height:1.15}}.marca small{{display:block;color:#B04A1C;font-size:2.8mm;letter-spacing:.3em}}
.tit{{margin-top:9mm;font-size:4.6mm;font-weight:700;letter-spacing:.42em;color:#B04A1C}}
.cert{{font-size:3.6mm;color:#7A6E62;margin-top:6mm}}
.nome{{font-family:Lora,Georgia,serif;font-style:italic;font-size:15mm;line-height:1.15;margin:3mm 0 2mm;padding:0 10mm 2mm;border-bottom:.4mm solid #C9A24D;max-width:225mm}}
.texto{{font-size:4.3mm;line-height:1.6;max-width:215mm;color:#3D332C}}.texto b{{color:#2A211C}}
.rod{{margin-top:auto;width:100%;display:grid;grid-template-columns:1fr 1fr 1fr;align-items:end;gap:8mm}}
.ass{{display:flex;flex-direction:column;align-items:center}}.ass img{{height:24mm;filter:brightness(.32) contrast(1.6);margin-bottom:-3mm}}.ass span{{border-top:.35mm solid #2A211C;padding-top:1.5mm;font-size:3.6mm;font-weight:700;min-width:62mm}}.ass small{{font-size:2.9mm;color:#7A6E62;font-weight:500}}
.selo{{justify-self:center;width:32mm;height:32mm;border-radius:50%;background:radial-gradient(circle at 35% 30%,#F3DFA6,#C9A24D 55%,#8F6E25);display:grid;place-items:center;box-shadow:0 0 0 1.6mm #FBF8F2,0 0 0 2.2mm #C9A24D;color:#fff;font-weight:700;font-size:3.4mm;letter-spacing:.12em;line-height:1.25}}
.selo b{{display:block;font-size:8mm;letter-spacing:0}}
.ver{{text-align:left;font-size:2.9mm;color:#5A5045;line-height:1.5}}.ver b{{font-size:3.6mm;color:#2A211C;letter-spacing:.06em}}
.emp{{position:absolute;bottom:13.5mm;left:0;right:0;text-align:center;font-size:2.5mm;color:#A2988C}}
.aviso{{color:#E8DED4;text-align:center;padding:60px 20px;font-size:17px}}
@media print{{html,body{{background:#fff}}.barra{{display:none}}.folha{{margin:0;box-shadow:none}}}}
@media screen and (max-width:1150px){{.folha{{zoom:.6}}}}@media screen and (max-width:700px){{.folha{{zoom:.32}}}}
</style></head><body>
<div class="barra" id="barra"><span>Para salvar, escolha <b>Salvar como PDF</b> no destino da impressão, em <b>paisagem</b>.</span><button onclick="window.print()">Baixar em PDF</button></div>
<div id="area"><div class="aviso">Carregando o certificado...</div></div>
<script>
(async function(){{
const API="{API_CERT}",e=new URLSearchParams(location.search).get("e")||"",A=document.getElementById("area");
const esc=s=>String(s||"").replace(/[&<>"]/g,c=>({{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}}[c]));
let j=null;for(let t=0;t<4&&!(j&&j.ok);t++){{try{{j=await (await fetch(API,{{method:"POST",headers:{{"Content-Type":"text/plain;charset=utf-8"}},body:JSON.stringify({{acao:"cert_status",turma:"smpo2026",email:e}})}})).json()}}catch(x){{}}if(!(j&&j.ok))await new Promise(o=>setTimeout(o,900*(t+1)))}}
if(!j||!j.ok||j.status!=="Aprovado"){{document.getElementById("barra").style.display="none";A.innerHTML='<div class="aviso">O certificado ainda não está liberado para este e-mail.<br><a style="color:#E7C972" href="index.html#certificado">Voltar ao workbook</a></div>';return}}
const hex='<svg viewBox="0 0 100 100" fill="none" stroke="#C9A24D" stroke-width=".7">'+[0,1,2,3].map(i=>{{const r=46-i*10;const p=[...Array(6)].map((_,k)=>{{const a=Math.PI/3*k-Math.PI/6;return (50+r*Math.cos(a)).toFixed(1)+","+(50+r*Math.sin(a)).toFixed(1)}}).join(" ");return '<polygon points="'+p+'"/>'}}).join("")+'</svg>';
document.title="Certificado · "+j.nome;
A.innerHTML=`<div class="folha"><div class="faixa"></div><div class="hex">${{hex}}</div><div class="hex2">${{hex}}</div><div class="cont">
<div class="marca"><img src="img/logo-gt-mark.png" alt=""><div>GINO TERENTIM<small>RETHINKING LEARNING</small></div></div>
<div class="tit">CERTIFICADO DE PARTICIPAÇÃO</div><div class="cert">Certificamos que</div><div class="nome">${{esc(j.nome)}}</div>
<div class="texto">participou do curso <b>${{esc(j.curso)}}</b>, preparatório para as certificações Professional Scrum Master I e Professional Scrum Product Owner I da Scrum.org, realizado on-line, ao vivo, ${{esc(j.periodo)}}, com carga horária de <b>${{j.horas}} horas</b>.</div>
<div class="rod"><div class="ver">Código de verificação<br><b>${{esc(j.codigo)}}</b><br>Emitido em ${{esc(j.emitido)}}<br>Verifique em {URL_WB.replace("https://","")}verificar.html</div>
<div class="selo"><div><b>${{j.horas}}h</b>CURSO<br>CONCLUÍDO</div></div>
<div class="ass"><img src="img/assinatura-gt.png" alt=""><span>Gino Terentim</span><small>Instrutor do curso</small></div></div></div>
<div class="emp">Gino Terentim Academia de Desenvolvimento Empresarial · CNPJ 36.610.570/0001-40 · Brasília/DF</div></div>`;
}})();
</script></body></html>'''
(DOCS / "certificado.html").write_text(CERT_HTML, encoding="utf-8")

ver = f'''<section class="capa" style="background-image:url(img/capa.jpg)"><div class="in"><span class="tarja">VERIFICAÇÃO DE CERTIFICADO</span>
<h1>Confira a autenticidade <em>de um certificado</em></h1><p>Digite o código de verificação impresso no certificado, no formato XXXX-XXXX.</p></div></section>
<main><div class="k" style="max-width:640px;margin:10px auto">
<form id="vf" style="display:flex;gap:10px;flex-wrap:wrap"><input type="text" id="vc" placeholder="Ex.: ABCD-1234" maxlength="9" style="flex:1;min-width:200px;text-transform:uppercase;letter-spacing:.12em;font-weight:700">
<button class="btn l" type="submit">{ic("badge-check")} Verificar</button></form><div id="vr" style="margin-top:14px"></div></div></main>
<script>
(function(){{const API="{API_CERT}",f=document.getElementById("vf"),c=document.getElementById("vc"),r=document.getElementById("vr");
const esc=s=>String(s||"").replace(/[&<>"]/g,x=>({{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}}[x]));
async function ver(){{const cod=c.value.trim().toUpperCase();if(!cod)return;r.innerHTML='<p class="salvo">Verificando...</p>';
let j=null;try{{j=await (await fetch(API,{{method:"POST",headers:{{"Content-Type":"text/plain;charset=utf-8"}},body:JSON.stringify({{acao:"cert_verificar",codigo:cod}})}})).json()}}catch(x){{}}
if(j&&j.ok)r.innerHTML=`<div class="exemplo" style="border-left:6px solid #5E7D52"><b style="color:#5E7D52">Certificado válido.</b><br><b>${{esc(j.nome)}}</b> participou do curso <b>${{esc(j.curso)}}</b>, ${{esc(j.periodo)}}, com ${{j.horas}} horas. Emitido em ${{esc(j.emitido)}}.</div>`;
else r.innerHTML='<div class="exemplo" style="border-left:6px solid #B04A1C"><b style="color:#B04A1C">Código não encontrado.</b> Confira se o código foi digitado como está no certificado.</div>'}}
f.addEventListener("submit",ev=>{{ev.preventDefault();ver()}});const q=new URLSearchParams(location.search).get("c");if(q){{c.value=q;ver()}}}})();
</script>'''
(DOCS / "verificar.html").write_text(pagina("Verificação de certificado · Scrum Master e Product Owner 2026", ver, "verificar", ""), encoding="utf-8")
