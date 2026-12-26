# Depois do curso: central de materiais, glossário, exercícios de burn-down e burn-up e simulados.
# Executado dentro de build.py, depois de ia.py (usa e, ic, disc, pagina, cards, secao).
import random, json as _json
exec(open(RAIZ / "graficos.py", encoding="utf-8").read())
exec(open(RAIZ / "glos.py", encoding="utf-8").read())
exec(open(RAIZ / "sim_psm.py", encoding="utf-8").read())
exec(open(RAIZ / "sim_pspo.py", encoding="utf-8").read())
exec(open(RAIZ / "sim_ia.py", encoding="utf-8").read())


def capa(foto, tarja, t1, t2, txt):
    return f'''<section class="capa" style="background-image:url(img/{foto})"><div class="in"><span class="tarja">{tarja}</span>
<h1>{e(t1)} <em>{e(t2)}</em></h1><p>{txt}</p></div></section>'''


def link_card(icn, cor, rot, tit, txt, href, ext=True):
    alvo = ' target="_blank" rel="noopener"' if ext else ""
    return f'''<a class="lk" href="{href}"{alvo} style="--c:#{cor}">{disc(icn, cor)}<span><small>{rot}</small><b>{e(tit)}</b><span>{txt}</span></span>{ic("external-link" if ext else "chevron-right")}</a>'''


POS_CSS = """
<style>
.lk{display:flex;gap:16px;align-items:center;text-decoration:none;color:inherit;background:#fff;border:1px solid var(--borda);border-left:6px solid var(--c);border-radius:16px;padding:16px 18px;transition:transform .15s,box-shadow .15s}
.lk:hover{transform:translateY(-2px);box-shadow:0 10px 24px rgba(42,33,28,.10)}
.lk .disc{flex:none}.lk>span:not(.disc){flex:1;display:flex;flex-direction:column;gap:2px}.lk small{font-size:12px;font-weight:700;letter-spacing:.16em;color:var(--c)}
.lk b{font-size:17.5px;line-height:1.25}.lk span span{font-size:14.5px;color:var(--fraco)}.lk>.i{width:20px;height:20px;color:var(--fraco)}
.rota5{display:grid;grid-template-columns:repeat(5,1fr);gap:12px;position:relative;margin:18px 0 8px}
.rota5:before{content:"";position:absolute;left:9%;right:9%;top:34px;border-top:4px dotted var(--ouro)}
.rota5 div{position:relative;text-align:center;display:flex;flex-direction:column;align-items:center;gap:6px}
.rota5 .disc{width:68px;height:68px;box-shadow:0 0 0 6px var(--creme)}.rota5 .disc .i{width:32px;height:32px}
.rota5 b{font-size:16px;line-height:1.2}.rota5 span{font-size:13.5px;color:var(--fraco)}.rota5 em{font-style:normal;font-size:12px;font-weight:700;letter-spacing:.16em;color:var(--terra)}
.hub{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;margin:16px 0}
.hub a{position:relative;display:flex;flex-direction:column;justify-content:flex-end;min-height:210px;border-radius:20px;overflow:hidden;color:#FBEEE5;text-decoration:none;background:#1B1512 center/cover;padding:22px;box-shadow:0 10px 26px rgba(42,33,28,.16);transition:transform .15s}
.hub a:hover{transform:translateY(-3px)}
.hub a:before{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(27,21,18,.15),rgba(27,21,18,.9))}
.hub a>*{position:relative}.hub small{font-size:12px;font-weight:700;letter-spacing:.18em;color:#E7C972}.hub b{font-size:22px;line-height:1.2;margin:4px 0}.hub span{font-size:14.5px;color:#E8DED4}
.hub .disc{position:absolute;top:18px;left:18px;width:50px;height:50px}
.busca{display:flex;gap:10px;align-items:center;background:#fff;border:1px solid var(--borda);border-radius:999px;padding:8px 18px;margin:8px 0 12px}
.busca input{border:0;outline:0;font:inherit;font-size:17px;flex:1;background:transparent}.busca .i{color:var(--fraco)}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:16px}.chips button{font:inherit;font-size:14px;border:1px solid var(--borda);background:#fff;border-radius:999px;padding:5px 14px;cursor:pointer}
.chips button.on{background:var(--tinta);color:#fff;border-color:var(--tinta)}
.gl{display:grid;grid-template-columns:repeat(2,1fr);gap:14px}
.gl .k{border-left:6px solid var(--c);padding:16px 20px}.gl h3{margin:0;font-size:19px}.gl h3 small{font-weight:500;color:var(--fraco);font-size:14px;margin-left:6px}
.gl .cat{font-size:11.5px;font-weight:700;letter-spacing:.16em;color:var(--c)}.gl p{margin:6px 0 0}.gl .np{margin-top:8px;font-size:14.5px;background:#FBF4EC;border-radius:10px;padding:8px 12px}
.gl .np b{color:var(--terra)}
.graf{background:#fff;border:1px solid var(--borda);border-radius:16px;padding:14px 16px;margin:12px 0}
.qn{display:grid;grid-template-columns:1fr 150px;gap:10px 16px;align-items:center;margin:10px 0}
.qn input{width:100%;font:inherit;font-size:17px;border:1px solid var(--borda);border-radius:10px;padding:8px 12px;text-align:center}
.qn .res{grid-column:1/-1;font-size:15px}
.ex-nota{font-size:14.5px;color:var(--fraco)}
.sims{display:grid;grid-template-columns:repeat(2,1fr);gap:18px;margin:16px 0}
.sim{background:#fff;border:1px solid var(--borda);border-radius:20px;overflow:hidden;display:flex;flex-direction:column}
.sim .top2{background:var(--c);color:#fff;padding:20px 22px;display:flex;gap:14px;align-items:center}
.sim .top2 .disc{background:rgba(255,255,255,.18)!important;width:54px;height:54px}.sim .top2 b{font-size:22px;display:block}.sim .top2 small{opacity:.9;font-size:14px}
.sim .cp{padding:18px 22px;display:flex;flex-direction:column;gap:10px;flex:1}
.sim .met{display:flex;gap:18px;flex-wrap:wrap;font-size:14.5px;color:var(--fraco)}.sim .met b{color:var(--tinta)}
.sim .melhor{font-size:14px;color:var(--fraco)}
.sim .btn{align-self:flex-start;margin-top:auto}
@media(max-width:820px){.rota5,.hub,.gl,.sims{grid-template-columns:1fr}.rota5:before{display:none}.qn{grid-template-columns:1fr}}
</style>"""

# ---------------------------------------------------------------- central de materiais
GUIAS = [
    ("book-marked", "B04A1C", "GUIA OFICIAL · 2020", "O Guia do Scrum", "Base das provas PSM I e PSPO I. Leia mais de uma vez, em português e em inglês.", "https://scrumguides.org/"),
    ("chart-column", "7A4E6D", "GUIA OFICIAL · SCRUM.ORG", "Guia do Evidence-Based Management", "As quatro áreas-chave de valor e como medir o valor do produto.", "https://www.scrum.org/resources/evidence-based-management-guide"),
    ("layers", "4E6E8E", "GUIA OFICIAL · SCRUM.ORG", "Guia do Nexus", "Scrum em escala: de três a nove Scrum Teams num só produto.", "https://www.scrum.org/resources/nexus-guide"),
    ("users-round", "B5781E", "LEITURA RECOMENDADA", "As oito posturas do Scrum Master", "Barry Overeem: as posturas preferidas e as que a prova evita.", "https://www.scrum.org/resources/8-stances-scrum-master"),
    ("message-square-text", "4E6E8E", "SCRUM.ORG · BLOG E FÓRUM", "Artigos e discussões da Scrum.org", "Leia sobre o Scrum Master e as partes interessadas: tema que a prova de Scrum Master cobra mais do que se imagina.", "https://www.scrum.org/resources/blog"),
    ("graduation-cap", "5E7D52", "PIONIRA · GRATUITO", "Trilhas da Pionira e aulas do MBA", "Trilha do Cheetah, aulas gravadas do MBA Gestão Estratégica de Valor e o Oráculo, para quem quer ir além.", "https://pionira.tec.br"),
]
ABERTOS = [
    ("circle-check", "5E7D52", "SCRUM.ORG · GRATUITO", "Scrum Open", "30 questões, para quem vai fazer a PSM I.", "https://www.scrum.org/scrum-open"),
    ("circle-check", "7A4E6D", "SCRUM.ORG · GRATUITO", "Product Owner Open", "Para quem vai fazer a PSPO I.", "https://www.scrum.org/open-assessments/product-owner-open"),
    ("bot", "4E6E8E", "SCRUM.ORG · GRATUITO", "Scrum Master AI Open", "Ponto de partida para a PSM-AI Essentials.", "https://www.scrum.org/node/103234"),
    ("bot", "B04A1C", "SCRUM.ORG · GRATUITO", "Product Owner AI Open", "Ponto de partida para a PSPO-AI Essentials.", "https://www.scrum.org/product-owner-ai-open"),
    ("medal", "B5781E", "THESCRUMMASTER.CO.UK", "Simulados de Simon Kneafsey", "Simulado gratuito e versão completa paga, com acesso vitalício. Um dos melhores para treinar.", "https://www.thescrummaster.co.uk/"),
]


def slides_cards():
    out = ""
    for n, iso, dt, nome, sub, foto, cor, href in ENCONTROS:
        pdf = SLIDES.get(n)
        if pdf:
            out += link_card("presentation", cor, f"ENCONTRO {n} · {dt} · PDF", nome, "Slides completos do encontro, para consulta e estudo.", f"materiais/{pdf}", ext=False).replace('href="materiais/', 'download href="materiais/')
    return out


PLANO = [
    ("Semana 1", "Guia do Scrum", "Leia o Guia inteiro duas vezes. Na segunda, use o glossário e marque o que ainda gera dúvida.", "book-marked", "B04A1C"),
    ("Semana 2", "Prática guiada", "Faça os exercícios de burn-down e burn-up e o simulado da sua certificação neste workbook, revisando cada explicação.", "pencil", "B5781E"),
    ("Semana 3", "Simulados abertos", "Faça os simulados gratuitos da Scrum.org até acertar 100% três vezes seguidas, e o do TheScrumMaster.co.uk.", "timer", "4E6E8E"),
    ("Semana 4", "Ajuste fino", "Releia as pegadinhas e os temas que você errou. Agende a prova quando passar de 90% com folga.", "target", "5E7D52"),
]

mat = capa("pos_materiais.jpg", "DEPOIS DO CURSO · MATERIAL COMPLEMENTAR", "Tudo para a sua", "certificação",
           "Guias oficiais, slides dos quatro encontros, simulados, glossário, exercícios e o caminho de estudo até a prova.")
mat += f'''<main>
<div class="sob" style="color:#B04A1C">O caminho até a prova</div><h2>Cinco etapas, <em>do Guia ao dia da prova</em></h2>
<div class="rota5">
<div>{disc("book-marked","B04A1C")}<em>ETAPA 1</em><b>Ler o Guia</b><span>A base de tudo</span></div>
<div>{disc("book-a","7A4E6D")}<em>ETAPA 2</em><b>Dominar os termos</b><span>O glossário</span></div>
<div>{disc("calculator","B5781E")}<em>ETAPA 3</em><b>Fazer as contas</b><span>Burn-down e burn-up</span></div>
<div>{disc("timer","4E6E8E")}<em>ETAPA 4</em><b>Simular</b><span>Aqui e na Scrum.org</span></div>
<div>{disc("graduation-cap","5E7D52")}<em>ETAPA 5</em><b>Fazer a prova</b><span>Com 90% de folga</span></div></div>

<div class="hub">
<a href="simulados.html" style="background-image:url(img/pos_simulados.jpg)">{disc("timer","4E6E8E")}<small>PRATIQUE</small><b>Simulados por certificação</b><span>PSM I, PSPO I, PSM-AI e PSPO-AI, com cronômetro e correção comentada</span></a>
<a href="exercicios.html" style="background-image:url(img/pos_exercicios.jpg)">{disc("trending-down","5E7D52")}<small>FAÇA AS CONTAS</small><b>Burn-down e burn-up</b><span>Quatro exercícios com gráficos e gabarito</span></a>
<a href="glossario.html" style="background-image:url(img/pos_glossario.jpg)">{disc("book-a","7A4E6D")}<small>CONSULTE</small><b>Glossário da prova</b><span>{len(GLOS)} termos, com o que a prova costuma cobrar</span></a></div>

{secao("01", "Guias e leituras", "library", "B04A1C", "As fontes que a prova usa")}
<div class="grid g2" style="margin-top:14px">{"".join(link_card(*g) for g in GUIAS)}</div>

{secao("02", "Slides e gravações", "presentation", "4E6E8E", "Os quatro encontros, para rever")}
<div class="grid g2" style="margin-top:14px">{slides_cards()}</div>
<div style="margin-top:14px">{link_card("circle-play","E5662C","AULAS GRAVADAS · YOUTUBE","As gravações dos quatro encontros","Cada noite completa, para rever e estudar. Elas não contam para o certificado, que vale apenas para a presença ao vivo.","gravacoes.html",ext=False) if any(ytid(GRAVACAO.get(n)) for n in GRAVACAO) else ""}</div>

{secao("03", "A IA no Scrum", "bot", "7A4E6D", "Para quem vai fazer PSM-AI ou PSPO-AI")}
<div style="margin-top:14px">{link_card("sparkles","7A4E6D","MATERIAL COMPLEMENTAR","A IA no trabalho do Scrum Master e do Product Owner","Fundamentos, segurança e ética, pedidos eficazes e a IA em cada responsabilidade, com exercícios.","ia.html",ext=False)}</div>
<p style="color:#5A5045">As certificações PSM-AI Essentials e PSPO-AI Essentials exigem o treinamento oficial da Scrum.org, que inclui a tentativa de prova. Com o PSM I e o PSPO I bem estudados, o material complementar cobre o essencial.</p>

{secao("04", "Simulados externos", "medal", "5E7D52", "Treine também fora do workbook")}
<div class="grid g2" style="margin-top:14px">{"".join(link_card(*a) for a in ABERTOS)}</div>
<p style="color:#5A5045">As avaliações abertas da Scrum.org são gratuitas e não dão certificação. Segundo a própria Scrum.org, elas são mais fáceis que as provas de certificação, mas servem bem de treino.</p>

{secao("05", "Errata e confirmações", "badge-check", "8E2C3A", "O que corrigimos depois da aula")}
<div class="grid g3" style="margin-top:14px">
<div class="k conc" style="--c:#8E2C3A"><b>Output e outcome</b><p style="margin:6px 0 0">Na aula, os termos saíram trocados por um instante. O certo: <b>output</b> é a entrega (o que se produz); <b>outcome</b> é o resultado, a mudança que a entrega provoca. O Product Owner trabalha orientado a outcome.</p></div>
<div class="k conc" style="--c:#8E2C3A"><b>"Scrum: a arte de fazer o dobro do trabalho na metade do tempo"</b><p style="margin:6px 0 0">O livro é de <b>Jeff Sutherland</b>, escrito com o filho, J.J. Sutherland (2014), e não de Ken Schwaber.</p></div>
<div class="k conc" style="--c:#8E2C3A"><b>O livro de Schwaber e Sutherland</b><p style="margin:6px 0 0">Confirmado: <b>Software in 30 Days</b> (Wiley, 2012) é de Ken Schwaber e Jeff Sutherland. Ken Schwaber fundou a Scrum.org.</p></div></div>

{secao("06", "Horas para o PMI", "award", "4E6E8E", "Use o curso na renovação da sua certificação")}
<div class="k" style="margin-top:14px"><p style="margin-top:0">Quem tem certificação do PMI pode registrar as 12 horas do curso como PDUs de educação: no sistema de certificação do PMI (CCRS), escolha <b>Report PDUs</b>, depois <b>Education</b> e <b>Course or Training</b>, e informe o provedor (Gino Terentim · Rethinking Learning), o nome do curso, as datas e as horas. Guarde o certificado deste workbook como comprovante. Fontes: PMI, página do CCRS; Scrum.org, orientação sobre PDUs de cursos de terceiros.</p></div>

{secao("07", "Plano de estudo", "route", "B5781E", "Quatro semanas até a prova")}
<div class="grid g4" style="margin-top:14px">{"".join(f'<div class="k conc" style="--c:#{c}">{disc(i,c)}<small style="display:block;margin-top:10px;font-weight:700;letter-spacing:.14em;color:#{c}">{s.upper()}</small><b style="font-size:18px">{e(t)}</b><p style="margin:6px 0 0">{e(x)}</p></div>' for s,t,x,i,c in PLANO)}</div>
<div class="exemplo"><b>A regra de bolso:</b> passe com folga. A nota mínima das provas é 85%; agende quando estiver acertando 90% ou mais nos simulados, por mais de uma vez.</div>
</main>'''
(DOCS / "materiais.html").write_text(pagina("Material complementar · Scrum Master e Product Owner 2026", POS_CSS + mat, "materiais", "materiais"), encoding="utf-8")

# ---------------------------------------------------------------- glossário
CORCAT = {"Fundamentos": "B04A1C", "Pilares": "B04A1C", "Valores": "B5781E", "Responsabilidades": "4E6E8E", "Eventos": "5E7D52", "Artefatos": "7A4E6D",
          "Compromissos": "7A4E6D", "Práticas": "A2988C", "Valor": "B04A1C", "Fluxo": "4E6E8E", "Qualidade": "5E7D52", "Previsão": "B5781E",
          "Entrega": "5E7D52", "Escala": "4E6E8E", "Armadilhas": "8E2C3A", "IA": "7A4E6D"}
cats = list(dict.fromkeys(g[2] for g in GLOS))
gl = capa("pos_glossario.jpg", "DEPOIS DO CURSO · GLOSSÁRIO", "As palavras", "que a prova cobra",
          "Cada termo com a definição e a dica do que costuma cair. Busque pelo nome em português ou em inglês.")
gl += f'''<main>
<div class="busca">{ic("search")}<input id="gbusca" type="search" placeholder="Buscar: lead time, Sprint Goal, outcome..." aria-label="Buscar termo"></div>
<div class="chips" id="gchips"><button class="on" data-c="">Todos</button>{"".join(f'<button data-c="{e(c)}">{e(c)}</button>' for c in cats)}</div>
<div class="gl" id="glista">{"".join(f'<div class="k" style="--c:#{CORCAT.get(c,"4A3F37")}" data-c="{e(c)}" data-t="{e((t+" "+en+" "+d).lower())}"><span class="cat">{e(c.upper())}</span><h3>{e(t)}{f"<small>{e(en)}</small>" if en.lower()!=t.lower() else ""}</h3><p>{e(d)}</p><div class="np"><b>Na prova:</b> {e(np)}</div></div>' for t,en,c,d,np in GLOS)}</div>
<p class="ex-nota" id="gvazio" style="display:none">Nenhum termo encontrado. Tente outra palavra.</p>
<p class="ex-nota">Fontes: Guia do Scrum 2020, Guia do Evidence-Based Management e Guia do Nexus (Scrum.org).</p>
</main>
<script>
(function(){{const b=document.getElementById("gbusca"),ch=document.querySelectorAll("#gchips button"),it=document.querySelectorAll("#glista>.k");let cat="";
function f(){{const q=b.value.trim().toLowerCase();let n=0;it.forEach(k=>{{const ok=(!cat||k.dataset.c===cat)&&(!q||k.dataset.t.includes(q));k.style.display=ok?"":"none";n+=ok}});document.getElementById("gvazio").style.display=n?"none":"block"}}
b.addEventListener("input",f);ch.forEach(x=>x.addEventListener("click",()=>{{ch.forEach(y=>y.classList.remove("on"));x.classList.add("on");cat=x.dataset.c;f()}}));}})();
</script>'''
(DOCS / "glossario.html").write_text(pagina("Glossário · Scrum Master e Product Owner 2026", POS_CSS + gl, "glossario", "glossario"), encoding="utf-8")

# ---------------------------------------------------------------- exercícios
def qn(eid, rot, certo, tol, expl, un=""):
    return f'<div class="qn" data-n="{certo}" data-tol="{tol}" data-expl="{e(expl)}"><label for="{eid}">{rot}</label><input id="{eid}" type="text" inputmode="decimal" data-campo="ex.{eid}" placeholder="{e(un)}"><div class="res"></div></div>'


def bloco_ex(num, cor, icn, titulo, enun, graf, perguntas, fecha):
    return f'''<div class="ativ" id="ex{num}"><div class="cab">{disc(icn, cor)}<h3 style="margin:0">Exercício {num} · {e(titulo)}</h3></div>
<p>{enun}</p><div class="graf">{graf}</div>{perguntas}
<div class="barra"><button class="btn l" data-conf="ex{num}">{ic("check")} Conferir as respostas</button></div>
<details><summary>Ver a leitura completa</summary><p style="margin:8px 0 0">{fecha}</p></details></div>'''


EX1 = bloco_ex(1, "B04A1C", "trending-down", "Onde estamos no Sprint",
    "Sprint de 10 dias, com 80 pontos no Sprint Backlog. Ao fim de cada dia, os Developers marcam o trabalho restante. Estamos no fim do dia 5.",
    burndown(80, 10, [(0, 80), (1, 76), (2, 70), (3, 66), (4, 60), (5, 56)], "Burn-down do exercício 1"),
    qn("e1a", "Quantos pontos a linha ideal indica no dia 5?", 40, 0, "A linha ideal desce 8 pontos por dia (80 ÷ 10): no dia 5, 80 − 40 = 40.", "pontos") +
    qn("e1b", "Qual é o desvio, em pontos, no dia 5?", 16, 0, "Restam 56 pontos, e a linha ideal indica 40: o time está 16 pontos acima do ideal.", "pontos") +
    qn("e1c", "Qual é o ritmo médio real, em pontos por dia?", 4.8, 0.05, "Foram concluídos 80 − 56 = 24 pontos em 5 dias: 24 ÷ 5 = 4,8 pontos por dia.", "pontos/dia") +
    qn("e1d", "Mantido esse ritmo, em quantos dias, contados do início, o trabalho zera?", 16.7, 0.2, "80 ÷ 4,8 ≈ 16,7 dias: cerca de 6,7 dias além do fim do Sprint.", "dias"),
    "O gráfico mostra duas distâncias: no eixo vertical, o desvio em pontos (16); no eixo horizontal, o desvio em tempo (o trabalho restante de 56 pontos corresponde ao dia 3 da linha ideal, dois dias atrás). A leitura é do time: pode ser que os itens mais difíceis tenham vindo primeiro. Se o Sprint Goal estiver em risco, os Developers renegociam o escopo com o Product Owner. Hora extra ou queda de qualidade não são respostas do Scrum.")

EX2 = bloco_ex(2, "B5781E", "trending-down", "O que o burn-down esconde",
    "Sprint de 10 dias, com 60 pontos. O time conclui 6 pontos por dia, mas no dia 4 o trabalho restante sobe. O ritmo de conclusão continua o mesmo.",
    burndown(60, 10, [(0, 60), (1, 54), (2, 48), (3, 42), (4, 52), (5, 46), (6, 40)], "Burn-down do exercício 2"),
    qn("e2a", "Quantos pontos deveriam restar no dia 4, mantido o ritmo de 6 por dia?", 36, 0, "42 − 6 = 36 pontos.", "pontos") +
    qn("e2b", "Quantos pontos de escopo entraram no dia 4?", 16, 0, "Restam 52 em vez de 36: entraram 52 − 36 = 16 pontos de trabalho descoberto.", "pontos"),
    "No burn-down, só se vê o trabalho restante: uma subida pode ser escopo novo, item mais difícil do que parecia ou estimativa refeita. O gráfico não separa o ritmo da mudança de escopo. Por isso, quando o escopo muda com frequência, o burn-up costuma comunicar melhor.")

EX3 = bloco_ex(3, "5E7D52", "trending-up", "O escopo cresceu, o ritmo não",
    "Sprint de 10 dias. O escopo começou com 100 pontos e, no dia 6, passou para 120. O trabalho concluído cresce de forma constante. Estamos no fim do dia 7.",
    burnup([(0, 100), (5, 100), (6, 120), (10, 120)], [(0, 0), (1, 10), (2, 20), (3, 30), (4, 40), (5, 50), (6, 60), (7, 70)], 10, "Burn-up do exercício 3"),
    qn("e3a", "Quantos pontos de escopo entraram no Sprint?", 20, 0, "O escopo passou de 100 para 120 pontos.", "pontos") +
    qn("e3b", "Qual é o ritmo de conclusão, em pontos por dia?", 10, 0, "70 pontos em 7 dias: 10 por dia, constante.", "pontos/dia") +
    qn("e3c", "Quantos pontos faltam no fim do dia 7?", 50, 0, "120 − 70 = 50 pontos.", "pontos") +
    qn("e3d", "Quantos pontos ficarão fora do Sprint, mantido o ritmo?", 20, 0, "Restam 3 dias × 10 pontos = 30 pontos; faltam 50: ficarão 20 pontos de fora.", "pontos"),
    "O burn-up separa as duas histórias: a linha do escopo mostra o que mudou, e a linha do concluído mostra o ritmo. A leitura correta, como no exercício do Encontro 4: o escopo cresceu e o ritmo se manteve. A conversa é sobre escopo, com o Product Owner, preservando o Sprint Goal.")

EX4 = bloco_ex(4, "4E6E8E", "trending-up", "Previsão de lançamento",
    "Burn-up de lançamento, por Sprint. O Product Backlog do lançamento tinha 300 pontos e, no Sprint 4, passou para 330. Ao fim do Sprint 6, foram concluídos 182 pontos. Nos últimos Sprints, o time concluiu entre 28 e 32 pontos por Sprint.",
    burnup([(0, 300), (3, 300), (4, 330), (10, 330)], [(0, 0), (1, 28), (2, 60), (3, 90), (4, 120), (5, 150), (6, 182)], 10, "Burn-up de lançamento do exercício 4", rotx="Sprints", xlab=lambda v: f"S{v}"),
    qn("e4a", "Quantos pontos faltam para o lançamento?", 148, 0, "330 − 182 = 148 pontos.", "pontos") +
    qn("e4b", "No ritmo mais lento (28 por Sprint), quantos Sprints ainda faltam? (Arredonde para cima.)", 6, 0, "148 ÷ 28 ≈ 5,3: 6 Sprints.", "Sprints") +
    qn("e4c", "No ritmo mais rápido (32 por Sprint), quantos Sprints ainda faltam? (Arredonde para cima.)", 5, 0, "148 ÷ 32 ≈ 4,6: 5 Sprints.", "Sprints"),
    "A previsão empírica é uma faixa: entre 5 e 6 Sprints, e não uma data única. Ela se baseia no que já aconteceu e é revista a cada Sprint, com os novos dados. Se o escopo voltar a crescer, a linha do escopo sobe e a previsão se afasta, como no exercício anterior.")

CONC = [("c1", "Quem atualiza o burn-down do Sprint?", "Os Developers", [("Os Developers", "Os Developers"), ("O Product Owner", "O Product Owner"), ("O gerente do projeto", "O gerente do projeto")],
         "O burn-down do Sprint acompanha o Sprint Backlog, que é dos Developers. Qualquer pessoa do time pode marcar o ponto do dia."),
        ("c2", "Em que momento o Scrum Team decide se vai usar burn-down ou burn-up?", "Na Sprint Retrospective", [("Na Sprint Retrospective", "Na Sprint Retrospective"), ("No Sprint 0", "No Sprint 0"), ("Quando o gestor pedir", "Quando o gestor pedir")],
         "É na Sprint Retrospective que o time decide como trabalhar. Sprint 0 não existe no Scrum."),
        ("c3", "O burn-down é obrigatório no Scrum?", "Não", [("Sim", "Sim"), ("Não", "Não")],
         "Não. O Guia cita burn-downs e burn-ups como práticas úteis, que não substituem o empirismo."),
        ("c4", "O time deve apresentar o burn-down aos gestores toda semana?", "Não", [("Sim", "Sim"), ("Não", "Não")],
         "O gráfico fica num lugar visível, como um irradiador de informação: quem quiser, consulta. Interromper o time para relatórios fere o foco.")]
conc_html = "".join(f'''<div class="caso" data-certo="{e(c)}" data-rot="{e(c)}" data-expl="{e(x)}"><p><b>{e(p)}</b></p><div class="opcoes">{"".join(f'<label><input type="radio" name="ex_{k}" value="{e(v)}" data-campo="ex.{k}">{e(r)}</label>' for v,r in ops)}</div><div class="res"></div></div>''' for k,p,c,ops,x in CONC)

ex = capa("pos_exercicios.jpg", "DEPOIS DO CURSO · EXERCÍCIOS", "Burn-down e burn-up,", "com as contas da prova",
          "Quatro exercícios com gráficos e uma rodada de conceitos. Escreva a resposta, confira e leia a explicação.")
ex += f'''<main>
<div class="sob" style="color:#4A3F37">Objetivos</div><h2>Ao término destes exercícios, <em>você será capaz de:</em></h2>
<div class="k obj"><ol><li><b>Calcular</b> a linha ideal, o desvio e o ritmo médio num burn-down.</li>
<li><b>Distinguir</b> mudança de escopo de mudança de ritmo, com o burn-up.</li>
<li><b>Prever</b> um lançamento como faixa, com base no desempenho já observado.</li>
<li><b>Responder</b> às perguntas conceituais que a prova faz sobre esses gráficos.</li></ol></div>
<div class="exemplo"><b>Como usar:</b> use vírgula ou ponto nos decimais. As respostas ficam salvas neste navegador.</div>
{EX1}{EX2}{EX3}{EX4}
<div class="ativ" id="exc"><div class="cab">{disc("list-checks","7A4E6D")}<h3 style="margin:0">Rodada de conceitos</h3></div>
<div id="conc">{conc_html}</div><div class="barra"><button class="btn l" data-conferir="conc">{ic("check")} Conferir</button></div></div>
<p class="ex-nota">Fonte: Guia do Scrum 2020, seção sobre o Sprint, que cita burn-downs e burn-ups como práticas de previsão. Números dos exercícios: apenas ilustrativos.</p>
</main>
<script>
document.querySelectorAll("[data-conf]").forEach(bt=>bt.addEventListener("click",()=>{{
document.querySelectorAll("#"+bt.dataset.conf+" .qn").forEach(q=>{{const v=parseFloat((q.querySelector("input").value||"").replace(",","."));const c=parseFloat(q.dataset.n),t=parseFloat(q.dataset.tol);const r=q.querySelector(".res");
if(isNaN(v)){{r.innerHTML='<span class="nao">Sem resposta.</span> '+q.dataset.expl;return}}
r.innerHTML=(Math.abs(v-c)<=t+1e-9?'<span class="ok">Certo.</span> ':'<span class="nao">Resposta: '+String(c).replace(".",",")+'.</span> ')+q.dataset.expl;}});}}));
</script>'''
(DOCS / "exercicios.html").write_text(pagina("Exercícios de burn-down e burn-up · Scrum Master e Product Owner 2026", POS_CSS + ex, "exercicios", "materiais"), encoding="utf-8")

# ---------------------------------------------------------------- simulados
def preparar(lst, semente):
    rnd = random.Random(semente)
    out = []
    for tema, txt, ops, cor, expl in lst:
        idx = list(range(len(ops)))
        vf = sorted(ops) == ["Falso.", "Verdadeiro."]
        if not vf:
            rnd.shuffle(idx)
        novas = [ops[i] for i in idx]
        cs = cor if isinstance(cor, list) else [cor]
        out.append({"t": tema, "q": txt, "o": novas, "c": sorted(idx.index(c) for c in cs), "x": expl})
    return out


SIMS = {
    "psm": {"nome": "PSM I", "titulo": "Professional Scrum Master I", "cor": "B04A1C", "icn": "users-round", "min": 23, "qs": preparar(PSM, 11),
            "txt": "Responsabilidades, eventos, artefatos, compromissos, valores e as pegadinhas mais comuns da prova de Scrum Master."},
    "pspo": {"nome": "PSPO I", "titulo": "Professional Scrum Product Owner I", "cor": "7A4E6D", "icn": "target", "min": 23, "qs": preparar(PSPO, 12),
             "txt": "Valor, Product Backlog, Product Goal, EBM, partes interessadas, previsão e lançamento."},
    "psmai": {"nome": "PSM-AI", "titulo": "Scrum Master · AI Essentials", "cor": "4E6E8E", "icn": "bot", "min": 30, "qs": preparar(PSMAI, 13),
              "txt": "Fundamentos de IA, segurança e ética, IA para o Scrum Master e pedidos eficazes."},
    "pspoai": {"nome": "PSPO-AI", "titulo": "Product Owner · AI Essentials", "cor": "5E7D52", "icn": "sparkles", "min": 30, "qs": preparar(PSPOAI, 14),
               "txt": "IA na descoberta, no entendimento do cliente, na experimentação e em cada postura do Product Owner."},
}
(DOCS / "simulados.js").write_text("window.SIMS=" + _json.dumps(SIMS, ensure_ascii=False) + ";", encoding="utf-8")

cards_sim = "".join(f'''<div class="sim" style="--c:#{s["cor"]}"><div class="top2">{disc(s["icn"], s["cor"])}<div><b>{s["nome"]}</b><small>{e(s["titulo"])}</small></div></div>
<div class="cp"><p style="margin:0">{e(s["txt"])}</p><div class="met"><span><b>{len(s["qs"])}</b> questões</span><span><b>{s["min"]}</b> minutos</span><span>Nota mínima <b>85%</b></span></div>
<div class="melhor" data-melhor="{k}"></div><a class="btn l" href="simulado.html?s={k}">{ic("play")} Começar o simulado</a></div></div>''' for k, s in SIMS.items())

sh = capa("pos_simulados.jpg", "DEPOIS DO CURSO · SIMULADOS", "Simulados", "por certificação",
          "Questões originais, mais exigentes que o quiz das aulas, com cronômetro no ritmo da prova real e explicação de cada resposta.")
sh += f'''<main>
<div class="sob" style="color:#4E6E8E">Escolha a certificação</div><h2>Quatro simulados, <em>no ritmo da prova</em></h2>
<div class="sims">{cards_sim}</div>
<div class="grid g3">
<div class="k conc" style="--c:#B04A1C">{disc("timer","B04A1C")}<b style="display:block;margin-top:10px">No ritmo da prova</b><p style="margin:6px 0 0">PSM I e PSPO I: 80 questões em 60 minutos na prova real. Aqui, o mesmo ritmo: 45 segundos por questão.</p></div>
<div class="k conc" style="--c:#4E6E8E">{disc("refresh-cw","4E6E8E")}<b style="display:block;margin-top:10px">Ordem nova a cada vez</b><p style="margin:6px 0 0">Questões e alternativas mudam de ordem a cada tentativa, para treinar o raciocínio e não a memória.</p></div>
<div class="k conc" style="--c:#5E7D52">{disc("lock","5E7D52")}<b style="display:block;margin-top:10px">Só no seu navegador</b><p style="margin:6px 0 0">O seu melhor resultado fica salvo neste navegador. Nada é enviado.</p></div></div>
<p class="ex-nota">Questões originais de Gino Terentim · Rethinking Learning, conferidas no Guia do Scrum 2020. Elas não reproduzem as provas da Scrum.org. Formato das provas: consulte a página oficial de cada certificação antes de agendar.</p>
</main>
<script>document.querySelectorAll("[data-melhor]").forEach(el=>{{try{{const m=JSON.parse(localStorage.getItem("smpo2026:sim:"+el.dataset.melhor)||"null");if(m)el.innerHTML="Seu melhor resultado: <b>"+m.p+"%</b> em "+m.d}}catch(x){{}}}});</script>'''
(DOCS / "simulados.html").write_text(pagina("Simulados · Scrum Master e Product Owner 2026", POS_CSS + sh, "simulados", "simulados"), encoding="utf-8")
