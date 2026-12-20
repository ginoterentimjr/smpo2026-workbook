# Página do Encontro 2 (executada dentro de build.py)
def c2(k, rot, dica, linhas=3):
    return f'<div><label class="c" for="e2_{k}">{rot}</label><textarea id="e2_{k}" data-campo="e2.{k}" rows="{linhas}" placeholder="{e(dica)}"></textarea></div>'


def letra(k):
    return '<div class="opcoes">' + "".join(f'<label><input type="radio" name="e2_{k}" value="{v}" data-campo="e2.{k}">{v} · {n}</label>' for v, n in (("C", "Certeza"), ("S", "Suposição"), ("D", "Dúvida"))) + '</div>'


DOMS = ["Claro", "Complicado", "Complexo", "Caótico", "Confuso"]


def dominio(k):
    return '<div class="opcoes">' + "".join(f'<label><input type="radio" name="e2_{k}" value="{d}" data-campo="e2.{k}">{d}</label>' for d in DOMS) + '</div>'


VANTREL = """<div class="exemplo" style="border-left-color:#2F6B6F"><b>O caso · Academias Vantrel, empresa fictícia</b>
<p style="margin:6px 0 0">A Vantrel tem 12 unidades. Quatro em cada dez novos alunos cancelam o plano antes do terceiro mês, quase sempre entre a 4ª e a 10ª semana. A receita recorrente está abaixo da meta, e o custo de trazer cada aluno não se paga.</p>
<p style="margin:6px 0 0">O que a equipe já sabe ou comenta: o aplicativo não permite agendar aulas coletivas, e o registro das catracas mostra que 30% dos alunos voltam da porta nas turmas das 19h, porque estão lotadas. Alguns gerentes acham que o plano mensal está mais caro que o dos concorrentes do bairro; ninguém conferiu. Há reclamações sobre o check-in pelo aplicativo, sem levantamento. Os professores dizem que quem treina sozinho nas primeiras semanas desiste mais, e que quem não vê resultado no primeiro mês perde a motivação.</p>
<p style="margin:6px 0 0">A meta de receita de 2027 depende de reter os novos alunos: a direção quer chegar a 20% de cancelamento.</p></div>"""

CAS2 = [("A", "Definir se um cartão com cashback atrai clientes de 18 a 24 anos.", "Complexo", "Ninguém sabe se atrai antes de testar com clientes reais: a resposta só aparece testando."),
        ("B", "Emitir a nota fiscal de um cliente novo, pelo procedimento que a empresa usa há anos.", "Claro", "Já existe a resposta reconhecida como a melhor: aplicar."),
        ("C", "O site saiu do ar na Black Friday, com milhares de pedidos em curso.", "Caótico", "O dano está ocorrendo agora: agir para estabilizar e só depois entender."),
        ("D", "Decidir o trabalho híbrido: o RH vê uma norma, a TI vê um projeto técnico, as lideranças veem um experimento, e ninguém concorda.", "Confuso", "Traços de vários domínios, sem acordo: separar as partes e classificar cada uma."),
        ("E", "Escolher, entre três propostas, o provedor de nuvem que atende à LGPD para os dados de clientes.", "Complicado", "A resposta existe, mas pede análise de especialistas.")]


def cachoeira2():
    it = ""
    for l, txt, certo, expl in CAS2:
        ops = "".join(f'<label><input type="radio" name="e2_cas{l}" value="{d}" data-campo="e2.cas{l}">{i} · {d}</label>' for i, d in enumerate(DOMS, 1))
        it += f'<div class="caso" data-certo="{certo}" data-rot="{certo}" data-expl="{e(expl)}"><p><b>Decisão {l}.</b> {e(txt)}</p><div class="opcoes">{ops}</div><p class="res" style="margin-top:8px"></p></div>'
    return it


slides2 = (f'<a class="mat" href="materiais/{SLIDES[2]}" download>{disc("download", "4E6E8E")}<div><small>SLIDES DO ENCONTRO 2 · PDF</small><b>Baixar os slides e o relatório</b><br><span class="salvo">Os slides apresentados, o relatório da turma e o gabarito comentado do simulado</span></div></a>'
           if SLIDES[2] else
           f'<div class="mat tr">{disc("presentation", "A2988C")}<div><small>SLIDES DO ENCONTRO 2 · PDF</small><b>Disponíveis ao fim do encontro</b><br><span class="salvo">O arquivo entra aqui depois das 22h de 16/12</span></div></div>')

BLOCOS2 = [
    ("01", "O problema", "search", "2F6B6F", "Antes de resolver, escolher o problema", [
        ("85% dos executivos", "dizem que as organizações deles diagnosticam mal os problemas (Wedell-Wedellsborg, HBR, 2017; 106 executivos, 91 empresas, 17 países)."),
        ("O elevador lento", "Os especialistas propõem um motor mais potente; o reenquadramento, “a espera é irritante”, chega aos espelhos ao lado do elevador."),
        ("Uma frase, sem solução", "O problema diz o que acontece, quanto e contra qual referência. “Falta um sistema” já é uma solução disfarçada.")],
     "Fonte: Thomas Wedell-Wedellsborg, What's Your Problem? (Harvard Business Review Press, 2020). Matriz CSD: Tennyson Pinheiro, Luis Alt e a equipe da Livework São Paulo (Design Thinking Brasil, 2011)."),
    ("02", "As decisões", "git-fork", "B5781E", "Entre o problema e a solução, as decisões", [
        ("Cada causa, uma decisão", "A decisão é a pergunta que alguém precisa responder para agir sobre aquela causa."),
        ("Três regras", "Escrita como pergunta; uma causa por decisão; sem a resposta dentro dela."),
        ("Metade das decisões fracassa", "Paul Nutt estudou mais de 400 decisões de altos executivos (Why Decisions Fail, 2002). A pressa de julgar é um dos erros mais comuns.")],
     "Mantenha a letra da causa (C, S ou D) ao lado da decisão: ela ajuda a encontrar o domínio."),
    ("03", "O framework Cynefin", "grid-2x2", "4E6E8E", "Cinco domínios, cinco jeitos de agir", [
        ("Claro e Complicado", "Claro: entender, categorizar, responder; melhor prática. Complicado: entender, analisar, responder; boas práticas, com especialistas."),
        ("Complexo e Caótico", "Complexo: sondar, entender, responder; prática emergente. Caótico: agir, entender, responder; ação imediata, para estabilizar."),
        ("Confuso e as perguntas-guia", "O dano está ocorrendo agora? Já existe a melhor resposta? Pede especialistas? Só aparece testando? Há traços de vários domínios, sem acordo? A primeira resposta “sim” indica o domínio.")],
     "Dave Snowden criou o framework em 1999, na IBM. Fontes: Snowden e Boone, A Leader's Framework for Decision Making, HBR (2007); Snowden, Greenberg e Bertsch (orgs.), Cynefin (2020). Certeza aponta para Claro ou Complicado; dúvida, para Complicado; suposição, para Complexo."),
    ("04", "O que cada decisão requer", "signpost", "7A4E6D", "A solução, o caminho ou a hipótese", [
        ("Claro: a solução", "O quê, quem e até quando."),
        ("Complicado: o caminho", "Quem analisa, com que dados, até quando e com que critério."),
        ("Complexo: a hipótese", "Hipótese, experimento, medida e sinal, com o número decidido antes do teste (problem-solution fit; Maurya, Running Lean).")],
     "No Scrum, as decisões complexas entram no Product Backlog como hipóteses; cada Sprint pode ser considerada um projeto curto, e a Sprint Review é a hora de olhar o sinal (Scrum Guide 2020)."),
]


def blocos2():
    out = ""
    for num, nome, icn, cor, tit, cards, nota in BLOCOS2:
        cs = "".join(f'<div class="k conc" style="--c:#{cor}"><b>{e(a)}</b><p style="margin:6px 0 0">{e(b)}</p></div>' for a, b in cards)
        out += f'''<div class="sob" style="color:#{cor}">{num} · {e(nome.upper())}</div>
<div style="display:flex;gap:14px;align-items:center">{disc(icn, cor)}<h2 style="margin:0">{e(tit)}</h2></div>
<div class="grid g3" style="margin-top:14px">{cs}</div><p style="color:#5A5045">{e(nota)}</p>'''
    return out


def causas_reg():
    out = ""
    for i in range(1, 6):
        out += f'<div class="k" style="padding:10px 14px">{c2(f"causa{i}", f"Causa {i}", "Uma causa; se for certeza, a evidência", 2)}{letra(f"causa{i}_l")}</div>'
    return out


def decisoes_reg():
    return "".join(c2(f"dec{i}", f"Decisão {i}", f"A pergunta que age sobre a causa {i}", 2) for i in range(1, 6))


def requer_reg():
    out = ""
    for i in range(1, 6):
        out += f'<div class="k" style="padding:10px 14px"><label class="c">Domínio da Decisão {i}</label>{dominio(f"dom{i}")}{c2(f"req{i}", f"O Que a Decisão {i} Requer", "Claro: o quê, quem, até quando. Complicado: quem analisa, com que dados, até quando, com que critério. Complexo: o cartão abaixo.", 2)}</div>'
    return out


e2 = f'''<section class="capa" style="background-image:url(img/e2_capa.jpg)"><div class="in"><span class="tarja">ENCONTRO 2 · 16/12 · 19H ÀS 22H</span>
<h1>O que cada <em>decisão requer</em></h1><p>Do problema às decisões com o framework Cynefin; depois, o Scrum: empirismo, responsabilidades e eventos, com o que cai na prova.</p></div></section>
<main>
{video_bloco(2, "4E6E8E")}<div class="sob" style="color:#4E6E8E">Materiais do encontro</div>
<div class="grid g2">{slides2}
<div class="k" style="display:flex;gap:16px;align-items:center">{disc("award", "5E7D52")}<div><small style="font-size:12.5px;font-weight:700;letter-spacing:.14em;color:#8D8377">SIMULADO AO VIVO · FIM DA NOITE</small><br><b>link.ginoterentim.com/scrum-quiz</b><br><span class="salvo">O mesmo endereço de ontem abre o simulado de hoje</span></div></div></div>

<div class="sob" style="color:#4A3F37">Objetivos</div><h2>Ao término deste encontro, <em>você será capaz de:</em></h2>
<div class="k obj"><ol>
<li><b>Decompor</b> um problema em decisões menores, com as causas em certeza, suposição ou dúvida.</li>
<li><b>Classificar</b> cada decisão no framework Cynefin e definir o que ela requer: a solução, o caminho ou a hipótese.</li>
<li><b>Explicar</b> o empirismo e as responsabilidades do Product Owner, do Scrum Master e dos Developers.</li>
<li><b>Descrever</b> os cinco eventos do Scrum: quem participa, duração máxima e objetivo.</li></ol></div>

<div class="sob" style="color:#4A3F37">Onde estamos no caminho</div>{mapa(2)}

<div class="barra"><button class="btn" id="exportar">{ic("download")} Exportar as minhas respostas</button><button class="btn l" id="imprimir">{ic("printer")} Imprimir ou salvar em PDF</button><span class="salvo"></span></div>

<div class="sob" style="color:#4E6E8E">Os conceitos da noite</div><h2>Do problema <em>às respostas</em></h2>
{blocos2()}

<div class="ativ"><div class="cab">{disc("grid-2x2", "4E6E8E")}<h3 style="margin:0">Cinco Decisões em Cachoeira</h3><span class="relog">5 min</span></div>
<p>Qual é o domínio de cada decisão? No chat, digite os cinco números na ordem de A a E e envie no sinal “já”. Depois, registre e confira aqui.</p>
<div class="reg" id="g-cas2"><h4>O SEU REGISTRO</h4>{cachoeira2()}<div class="barra"><button class="btn" data-conferir="g-cas2">{ic("check")} Conferir as respostas</button></div></div></div>

<div class="sob" style="color:#5E7D52">05 · O SCRUM</div>
<div style="display:flex;gap:14px;align-items:center">{disc("users-round", "5E7D52")}<h2 style="margin:0">Empirismo, responsabilidades e eventos</h2></div>
<div class="grid g3" style="margin-top:14px">
<div class="k conc" style="--c:#5E7D52"><b>Empirismo e pensamento enxuto</b><p style="margin:6px 0 0">Três pilares: transparência, inspeção e adaptação. Cinco valores: compromisso, foco, abertura, respeito e coragem.</p></div>
<div class="k conc" style="--c:#5E7D52"><b>O Scrum Team</b><p style="margin:6px 0 0">Um Product Owner, um Scrum Master e Developers; normalmente 10 pessoas ou menos; sem subtimes nem hierarquias; multifuncional e autogerenciado.</p></div>
<div class="k conc" style="--c:#5E7D52"><b>A prova</b><p style="margin:6px 0 0">PSM I e PSPO I: 80 questões, 60 minutos, 85% para aprovação (Scrum.org).</p></div>
<div class="k conc" style="--c:#7A4E6D"><b>Product Owner</b><p style="margin:6px 0 0">Maximiza o valor do produto; desenvolve e comunica o Product Goal; cria, comunica e ordena os itens do Product Backlog. Uma pessoa, e não um comitê.</p></div>
<div class="k conc" style="--c:#4E6E8E"><b>Scrum Master</b><p style="margin:6px 0 0">Estabelece o Scrum como definido no Guia e responde pela eficácia do Scrum Team. Serve ao time, ao Product Owner e à organização.</p></div>
<div class="k conc" style="--c:#5E7D52"><b>Developers</b><p style="margin:6px 0 0">Criam o Sprint Backlog, garantem a qualidade pela Definition of Done, adaptam o plano a cada dia e se responsabilizam uns pelos outros.</p></div></div>
<div class="k" style="margin-top:14px;overflow-x:auto"><table style="width:100%;border-collapse:collapse;font-size:15px">
<tr style="text-align:left;color:#8D8377;font-size:12.5px;letter-spacing:.12em"><th style="padding:8px">EVENTO</th><th style="padding:8px">QUEM PARTICIPA</th><th style="padding:8px">DURAÇÃO MÁXIMA</th><th style="padding:8px">OBJETIVO</th></tr>
<tr style="border-top:1px solid #E2D9CD"><td style="padding:8px"><b>The Sprint</b></td><td style="padding:8px">Scrum Team</td><td style="padding:8px">1 mês ou menos, fixa</td><td style="padding:8px">Contém todos os eventos; gera o Incremento. Não se estende; só o Product Owner cancela.</td></tr>
<tr style="border-top:1px solid #E2D9CD"><td style="padding:8px"><b>Sprint Planning</b></td><td style="padding:8px">Scrum Team</td><td style="padding:8px">8 h</td><td style="padding:8px">Por quê, o quê e como; resulta no Sprint Backlog, com o Sprint Goal.</td></tr>
<tr style="border-top:1px solid #E2D9CD"><td style="padding:8px"><b>Daily Scrum</b></td><td style="padding:8px">Developers</td><td style="padding:8px">15 min</td><td style="padding:8px">Inspecionar o progresso rumo ao Sprint Goal e adaptar o Sprint Backlog.</td></tr>
<tr style="border-top:1px solid #E2D9CD"><td style="padding:8px"><b>Sprint Review</b></td><td style="padding:8px">Scrum Team e stakeholders-chave</td><td style="padding:8px">4 h</td><td style="padding:8px">Inspecionar o resultado e definir as adaptações; não é portão de entrega.</td></tr>
<tr style="border-top:1px solid #E2D9CD"><td style="padding:8px"><b>Sprint Retrospective</b></td><td style="padding:8px">Scrum Team</td><td style="padding:8px">3 h</td><td style="padding:8px">Planejar formas de aumentar a qualidade e a eficácia; encerra o Sprint.</td></tr></table>
<p style="color:#5A5045;padding:0 8px">Tempos máximos para um Sprint de um mês. O refinamento do Product Backlog é atividade contínua, e não evento. Artefatos e compromissos: Product Backlog e Product Goal; Sprint Backlog e Sprint Goal; Increment e Definition of Done. Fonte: Schwaber e Sutherland, The Scrum Guide (2020).</p></div>
<div class="ativ"><div class="cab">{disc("pencil", "5E7D52")}<h3 style="margin:0">Para Fazer com Calma · O Seu Problema</h3></div>
<p>Repita o caminho com um problema do seu trabalho. Sigiloso? Use um nome genérico e valores aproximados.</p>
<div class="reg"><h4>O SEU REGISTRO</h4>
{c2("meu_problema", "O Meu Problema", "Em uma frase, sem solução", 2)}
{c2("minhas_causas", "As Causas, com C, S ou D", "Uma por linha", 4)}
{c2("minhas_decisoes", "As Decisões e os Domínios", "Uma decisão por linha, com o domínio", 4)}
{c2("meu_experimento", "Um Experimento", "Hipótese, experimento, medida e sinal", 3)}</div></div>

<div class="ativ"><div class="cab">{disc("calendar", "5E7D52")}<h3 style="margin:0">Até o Próximo Encontro</h3></div>
<p>Amanhã, 17/12, das 19h às 22h, temos o Encontro 3. Até lá, observe: que decisão do seu trabalho está sendo tratada como clara quando é complexa?</p>
<div class="reg"><h4>O SEU REGISTRO</h4>
{c2("decisao_semana", "Uma Decisão desta Semana", "Que decisão está sendo tratada como clara quando é complexa?", 2)}
{c2("pergunta", "A Minha Pergunta para o Encontro 3", "Uma dúvida que ficou desta noite", 2)}</div></div>
<div class="barra"><button class="btn" onclick="document.getElementById('exportar').click()">{ic("download")} Exportar as minhas respostas</button><button class="btn l" onclick="window.print()">{ic("printer")} Imprimir ou salvar em PDF</button></div>
</main>'''
(DOCS / "e2.html").write_text(pagina("Encontro 2 · O que cada decisão requer · Scrum Master e Product Owner 2026", e2, "encontro2", "e2"), encoding="utf-8")
