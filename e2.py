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


slides2 = (f'<a class="mat" href="materiais/{SLIDES[2]}" download>{disc("download", "4E6E8E")}<div><small>SLIDES DO ENCONTRO 2 · PDF</small><b>Baixar os slides</b><br><span class="salvo">O arquivo completo do encontro, para consulta e estudo</span></div></a>'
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
<h1>O que cada <em>decisão requer</em></h1><p>Do problema em uma frase à árvore de decisões, e de cada decisão à resposta que a sua natureza pede, com o framework Cynefin.</p></div></section>
<main>
<div class="sob" style="color:#4E6E8E">Materiais do encontro</div>
<div class="grid g2">{slides2}
<div class="k" style="display:flex;gap:16px;align-items:center">{disc("award", "5E7D52")}<div><small style="font-size:12.5px;font-weight:700;letter-spacing:.14em;color:#8D8377">QUIZ AO VIVO · FIM DA NOITE</small><br><b>link.ginoterentim.com/scrum-quiz</b><br><span class="salvo">O mesmo endereço de ontem abre o quiz de hoje</span></div></div></div>

<div class="sob" style="color:#4A3F37">Objetivos</div><h2>Ao término deste encontro, <em>você será capaz de:</em></h2>
<div class="k obj"><ol>
<li><b>Decompor</b> um problema em causas e classificar cada uma como certeza, suposição ou dúvida.</li>
<li><b>Transformar</b> cada causa numa decisão menor, na árvore de decisões.</li>
<li><b>Classificar</b> cada decisão no framework Cynefin e definir o que ela requer: a solução, o caminho até a solução ou a hipótese a testar.</li></ol></div>

<div class="sob" style="color:#4A3F37">Onde estamos no caminho</div>{mapa(2)}

<div class="barra"><button class="btn" id="exportar">{ic("download")} Exportar as minhas respostas</button><button class="btn l" id="imprimir">{ic("printer")} Imprimir ou salvar em PDF</button><span class="salvo"></span></div>

<div class="sob" style="color:#4E6E8E">Os conceitos da noite</div><h2>Do problema <em>às respostas</em></h2>
{blocos2()}

<div class="sob" style="color:#2F6B6F">As atividades da noite</div><h2>O caso <em>da Vantrel</em></h2>
<p>As três atividades usam o mesmo caso. Se preferir, faça também com um problema seu, ao fim da página.</p>
{VANTREL}

<div class="ativ"><div class="cab">{disc("search", "2F6B6F")}<h3 style="margin:0">Atividade 1 · O Mapa do Problema</h3><span class="relog">14 min</span></div>
<div class="exemplo"><b>Exemplo, apenas ilustrativo · Farmácias Quintalva, empresa fictícia</b>
<p style="margin:6px 0 0"><b>Problema:</b> só 6% das vendas da Quintalva passam pelo aplicativo, contra a meta de 20% para 2027. <b>Contexto:</b> 38 lojas em três cidades; aplicativo no ar desde 2024. <b>Consequências:</b> custo alto de cada pedido no balcão; filas nos horários de pico.</p>
<p style="margin:6px 0 0"><b>Causas:</b> C · estoque errado, 1 em 5 pedidos cancelado por falta de produto; D · o preço no aplicativo é maior que na loja?; D · a integração com os convênios funciona?; S · clientes acima de 60 anos preferem falar com o farmacêutico; S · entrega em 1 hora mudaria as compras.</p>
<p style="margin:6px 0 0"><b>Pessoas:</b> clientes, farmacêuticos, equipe de e-commerce e área comercial. <b>Importância:</b> o plano de 2027 depende do canal digital. <b>Realidade × ideal:</b> hoje 6%, ideal 20%, medido mês a mês.</p></div>
<p><b>O que o seu mapa precisa ter:</b> o problema numa frase só, sem solução; pelo menos quatro causas; cada causa com C, S ou D, e a certeza com a evidência ao lado; pelo menos uma causa de cada letra. Nenhum campo fala de solução.</p>
{passos(["<i>3 min</i> · Leiam o caso da Vantrel, acima.", "<i>3 min</i> · Escrevam o <b>Contexto do Problema</b> e as <b>Consequências e Efeitos</b>: onde, quando e como aparece; efeitos que alguém observa.", "<i>5 min</i> · Escrevam as <b>Causas Identificadas</b>, pelo menos quatro, cada uma com C, S ou D.", "<i>2 min</i> · Completem <b>Pessoas Impactadas</b>, <b>Importância</b> e <b>Realidade × Ideal</b>.", "<i>1 min</i> · Mandem no chat uma causa com a letra. Exemplo, apenas ilustrativo: “S · quem treina sozinho desiste mais”."])}
{ficha("Individualmente", "Este workbook", "<b>Mapa do Problema</b> da Vantrel e uma causa no chat", "14 min")}
<div class="reg"><h4>O SEU REGISTRO</h4>
{c2("problema", "Problema", "Em uma única frase, sem propor solução", 2)}
<div class="grid g2">{c2("contexto", "1 · Contexto do Problema", "Onde, quando e como aparece no dia a dia")}{c2("consequencias", "2 · Consequências e Efeitos", "Efeitos concretos e observáveis")}</div>
<label class="c">3 · Causas Identificadas</label><div class="grid g2">{causas_reg()}</div>
<div class="grid g2">{c2("pessoas", "4 · Pessoas Impactadas", "Quem sente e quem contribui, pela função")}{c2("importancia", "5 · Importância", "Por que resolver agora")}</div>
{c2("real", "6 · Realidade × Ideal", "Hoje, o cenário desejado e como medir a diferença", 2)}</div>
<details><summary>Uma possível resposta (abra depois da atividade)</summary><p><b>Problema:</b> quatro em cada dez novos alunos da Vantrel cancelam o plano antes do terceiro mês. <b>Causas:</b> C · o aplicativo não agenda aulas coletivas, e 30% voltam da porta às 19h; D · o preço do plano mensal está acima dos concorrentes do bairro?; D · o check-in pelo aplicativo falha?; S · quem treina sozinho nas primeiras semanas desiste mais; S · quem não vê resultado no primeiro mês perde a motivação. <b>Realidade × ideal:</b> hoje 40%, ideal 20%, medindo o cancelamento de cada turma mensal de novos alunos.</p></details></div>

<div class="ativ"><div class="cab">{disc("git-fork", "B5781E")}<h3 style="margin:0">Atividade 2 · A Árvore de Decisões</h3><span class="relog">14 min</span></div>
<div class="exemplo"><b>Exemplo, apenas ilustrativo · Farmácias Quintalva</b>
<p style="margin:6px 0 0">C · estoque errado → <b>Como sincronizar o estoque do aplicativo com o das lojas?</b><br>D · preço maior? → <b>Manter, igualar ou reduzir o preço no aplicativo?</b><br>D · convênios funcionam? → <b>O que corrigir na integração com os convênios?</b><br>S · clientes acima de 60 anos → <b>Que contato com o farmacêutico oferecer no aplicativo?</b><br>S · entrega em 1 hora → <b>Oferecer entrega em 1 hora, e onde?</b></p></div>
<p><b>Três regras:</b> a decisão é uma pergunta que alguém consegue responder; age sobre uma causa só; não traz a resposta dentro dela.</p>
{passos(["<i>2 min</i> · Releiam as causas do seu mapa, com as letras.", "<i>7 min</i> · Escrevam uma <b>Decisão</b> para cada causa, como pergunta.", "<i>3 min</i> · Releiam: alguma decisão já traz a resposta? Reescrevam como pergunta.", "<i>2 min</i> · Mandem no chat a decisão de que mais gostaram."])}
{ficha("Individualmente", "Este workbook", "<b>Árvore de Decisões</b> da Vantrel e uma decisão no chat", "14 min")}
<div class="reg"><h4>O SEU REGISTRO</h4><p class="salvo">A Decisão 1 age sobre a Causa 1, e assim por diante.</p>{decisoes_reg()}</div>
<details><summary>Uma possível resposta (abra depois da atividade)</summary><p>C · <b>Como liberar o agendamento de aulas coletivas no aplicativo?</b> D · <b>Manter, igualar ou reduzir o preço do plano mensal?</b> D · <b>O que corrigir no check-in pelo aplicativo?</b> S · <b>Que acompanhamento oferecer ao novo aluno nas primeiras semanas?</b> S · <b>Como mostrar a evolução ao novo aluno no primeiro mês?</b></p></details></div>

<div class="ativ"><div class="cab">{disc("grid-2x2", "4E6E8E")}<h3 style="margin:0">Cinco Decisões em Cachoeira</h3><span class="relog">5 min</span></div>
<p>Qual é o domínio de cada decisão? No chat, digite os cinco números na ordem de A a E e envie no sinal “já”. Depois, registre e confira aqui.</p>
<div class="reg" id="g-cas2"><h4>O SEU REGISTRO</h4>{cachoeira2()}<div class="barra"><button class="btn" data-conferir="g-cas2">{ic("check")} Conferir as respostas</button></div></div></div>

<div class="ativ"><div class="cab">{disc("signpost", "7A4E6D")}<h3 style="margin:0">Atividade 3 · O Que Cada Decisão Requer</h3><span class="relog">16 min</span></div>
<div class="exemplo"><b>Exemplo, apenas ilustrativo · Farmácias Quintalva</b>
<p style="margin:6px 0 0"><b>Estoque · Claro · A solução:</b> sincronizar a cada 15 minutos, com a função que o sistema já tem; responsável e data definidos.<br><b>Preço · Complicado · O caminho:</b> análise de preço e margem com a área comercial, em 2 semanas, pela margem mínima.<br><b>Convênios · Complicado · O caminho:</b> especialista em integração avalia as APIs dos 3 maiores convênios.<br><b>Farmacêutico · Complexo · A hipótese:</b> botão “falar com o farmacêutico” em 2 lojas por 2 semanas; funciona se 30% fizerem o pedido.<br><b>Entrega · Complexo · A hipótese:</b> um bairro por 2 semanas; funciona se os pedidos pelo aplicativo dobrarem.</p></div>
<p><b>O que a sua resposta precisa ter:</b> um domínio por decisão, confirmado pela pergunta-guia; para o Claro, o quê, quem e até quando; para o Complicado, quem analisa, com que dados, até quando e com que critério; para o Complexo, as quatro frases, com o número decidido antes; e qual decisão vem primeiro, e por quê.</p>
{passos(["<i>3 min</i> · Marquem o <b>Domínio</b> de cada decisão, com as cinco perguntas-guia.", "<i>4 min</i> · Escrevam <b>A Solução</b> das claras e <b>O Caminho</b> das complicadas.", "<i>6 min</i> · Escrevam o <b>Cartão do Experimento</b> de uma decisão complexa.", "<i>2 min</i> · Escrevam em <b>Por Onde Começar</b> qual decisão vem primeiro, e por quê.", "<i>1 min</i> · Mandem no chat o sinal do seu experimento."])}
{ficha("Individualmente", "Este workbook", "Domínio e resposta de cada decisão, e o sinal no chat", "16 min")}
<div class="reg"><h4>O SEU REGISTRO</h4><div class="grid g2">{requer_reg()}</div>
<label class="c">Cartão do Experimento</label>
<div class="grid g2">{c2("hipotese", "Hipótese", "Acreditamos que…", 2)}{c2("experimento", "Experimento", "Para verificar, vamos… (escopo pequeno, prazo curto)", 2)}{c2("medida", "Medida", "E vamos medir…", 2)}{c2("sinal", "Sinal", "Funciona se… (o número, decidido antes)", 2)}</div>
{c2("comecar", "Por Onde Começar", "Qual decisão vem primeiro, e por quê", 2)}</div>
<details><summary>Uma possível resposta (abra depois da atividade)</summary><p><b>Agendamento · Claro:</b> ativar o módulo que o fornecedor do aplicativo já oferece, nas 12 unidades, até 15/01; responsável, o gerente de produto. <b>Preço · Complicado:</b> controladoria e área comercial analisam preço, margem e concorrência com 12 meses de dados; decisão até 31/01. <b>Check-in · Complicado:</b> especialista em integração analisa 30 dias de registros de falha; laudo em 2 semanas. <b>Acompanhamento · Complexo:</b> acreditamos que um treino com professor na primeira semana reduz o cancelamento; testar em 2 unidades com os novos alunos de janeiro; funciona se o cancelamento dessa turma cair de 40% para menos de 30%. <b>Evolução · Complexo:</b> relatório semanal no aplicativo em 1 unidade; funciona se a frequência subir de 2 para 3 treinos por semana. <b>Por onde começar:</b> o agendamento, que é Claro, rápido e age sobre a única certeza do mapa.</p></details></div>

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
