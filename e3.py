# Página do Encontro 3 (executada dentro de build.py)
def c3(k, rot, dica, linhas=3):
    return f'<div><label class="c" for="e3_{k}">{rot}</label><textarea id="e3_{k}" data-campo="e3.{k}" rows="{linhas}" placeholder="{e(dica)}"></textarea></div>'

VALS = ["Compromisso", "Foco", "Abertura", "Respeito", "Coragem"]
CAS3 = [("A", "Um diretor pede uma tarefa fora do Sprint Goal; os Developers encaminham ao Product Owner e seguem no Sprint.", "Foco", "Foco no trabalho do Sprint."),
        ("B", "Na Daily, um Developer conta que está há dois dias sem avançar e pede ajuda.", "Abertura", "Abertura sobre o trabalho e os desafios."),
        ("C", "O gerente quer liberar sem os testes da Definition of Done; a Developer explica o risco e não libera.", "Coragem", "Coragem de fazer a coisa certa."),
        ("D", "O Product Owner apresenta o problema do cliente e deixa os Developers decidirem como resolvê-lo.", "Respeito", "Respeito por pessoas capazes e independentes."),
        ("E", "Um item atrasou; os Developers redistribuem o trabalho entre si para alcançar o Sprint Goal.", "Compromisso", "Compromisso com o objetivo e com o time.")]

def cachoeira3():
    it = ""
    for l, txt, certo, expl in CAS3:
        ops = "".join(f'<label><input type="radio" name="e3_cas{l}" value="{v}" data-campo="e3.cas{l}">{v}</label>' for v in VALS)
        it += f'<div class="caso" data-certo="{certo}" data-rot="{certo}" data-expl="{e(expl)}"><p><b>Cena {l}.</b> {e(txt)}</p><div class="opcoes">{ops}</div><p class="res" style="margin-top:8px"></p></div>'
    return it

slides3 = (f'<a class="mat" href="materiais/{SLIDES[3]}" download>{disc("download", "7A4E6D")}<div><small>SLIDES DO ENCONTRO 3 · PDF</small><b>Baixar os slides</b><br><span class="salvo">O arquivo completo do encontro, para consulta e estudo</span></div></a>'
           if SLIDES[3] else
           f'<div class="mat tr">{disc("presentation", "A2988C")}<div><small>SLIDES DO ENCONTRO 3 · PDF</small><b>Disponíveis ao fim do encontro</b><br><span class="salvo">O arquivo entra aqui depois das 22h de 17/12</span></div></div>')

def cards(lst, cor):
    return "".join(f'<div class="k conc" style="--c:#{c or cor}"><b>{e(a)}</b><p style="margin:6px 0 0">{e(b)}</p></div>' for a, b, c in lst)

def secao(num, nome, icn, cor, tit):
    return f'<div class="sob" style="color:#{cor}">{num} · {e(nome.upper())}</div><div style="display:flex;gap:14px;align-items:center">{disc(icn, cor)}<h2 style="margin:0">{e(tit)}</h2></div>'

EV = [("The Sprint", "Scrum Team", "1 mês ou menos", "Contém todos os eventos; não se estende; só o Product Owner cancela, quando o Sprint Goal se torna obsoleto.", "5E7D52"),
      ("Sprint Planning", "Scrum Team", "8 h", "Por que este Sprint é valioso, o que pode ser feito e como; resulta no Sprint Backlog.", "4E6E8E"),
      ("Daily Scrum", "Developers", "15 min", "Inspecionar o progresso rumo ao Sprint Goal e adaptar o Sprint Backlog; os Developers escolhem a estrutura.", "B5781E"),
      ("Sprint Review", "Scrum Team e stakeholders-chave", "4 h", "Inspecionar o resultado e definir as adaptações; sessão de trabalho, e não portão de entrega.", "7A4E6D"),
      ("Sprint Retrospective", "Scrum Team", "3 h", "Planejar formas de aumentar a qualidade e a eficácia.", "B04A1C")]
tab = "".join(f'<tr style="border-top:1px solid #E2D9CD"><td style="padding:8px;border-left:5px solid #{c}"><b style="color:#{c}">{a}</b></td><td style="padding:8px">{b}</td><td style="padding:8px">{d}</td><td style="padding:8px">{o}</td></tr>' for a, b, d, o, c in EV)

exec(open(RAIZ / "e3_revisao.py", encoding="utf-8").read())

e3 = f'''<section class="capa" style="background-image:url(img/painel_b3.jpg)"><div class="in"><span class="tarja">ENCONTRO 3 · 17/12 · 19H ÀS 22H</span>
<h1>Os valores do Scrum <em>e o valor do produto</em></h1><p>Eventos, artefatos e compromissos; os cinco valores; a Sprint Planning, o DEEP e o INVEST; a IA do Scrum Master e do Product Owner; e o simulado.</p></div></section>
<main>
{video_bloco(3, "7A4E6D")}<div class="sob" style="color:#7A4E6D">Materiais do encontro</div>
<div class="grid g2">{slides3}
<div class="k" style="display:flex;gap:16px;align-items:center">{disc("award", "B04A1C")}<div><small style="font-size:12.5px;font-weight:700;letter-spacing:.14em;color:#8D8377">SIMULADO AO VIVO · FIM DA NOITE</small><br><b>link.ginoterentim.com/scrum-quiz</b><br><span class="salvo">20 questões: eventos e artefatos, valores, Product Owner e a IA do SM e do PO</span></div></div></div>

<div class="sob" style="color:#4A3F37">Objetivos</div><h2>Ao término deste encontro, <em>você será capaz de:</em></h2>
<div class="k obj"><ol>
<li><b>Descrever</b> os cinco eventos, os três artefatos e os seus compromissos.</li>
<li><b>Reconhecer</b> os cinco valores do Scrum em situações de trabalho.</li>
<li><b>Responder</b> às três perguntas da Sprint Planning e aplicar DEEP e INVEST ao Product Backlog.</li>
<li><b>Identificar</b> onde a IA apoia o Scrum Master e o Product Owner, e o que continua sob a responsabilidade de cada um.</li></ol></div>

<div class="sob" style="color:#4A3F37">Onde estamos no caminho</div>{mapa(3)}

<div class="barra"><button class="btn" id="exportar">{ic("download")} Exportar as minhas respostas</button><button class="btn l" id="imprimir">{ic("printer")} Imprimir ou salvar em PDF</button><span class="salvo"></span></div>

{secao("01", "Eventos e artefatos", "refresh-cw", "5E7D52", "Os cinco eventos, num quadro para a prova")}
<div class="k" style="margin-top:14px;overflow-x:auto"><table style="width:100%;border-collapse:collapse;font-size:15px">
<tr style="text-align:left;color:#8D8377;font-size:12.5px;letter-spacing:.12em"><th style="padding:8px">EVENTO</th><th style="padding:8px">QUEM PARTICIPA</th><th style="padding:8px">DURAÇÃO MÁXIMA</th><th style="padding:8px">OBJETIVO</th></tr>{tab}</table>
<p style="color:#5A5045;padding:0 8px">Tempos máximos para um Sprint de um mês. Fonte: Schwaber e Sutherland, The Scrum Guide (2020).</p></div>
<h3>Três artefatos, três compromissos</h3>
<div class="grid g3">{cards([("Product Backlog · Product Goal", "Lista emergente e ordenada do que é necessário para melhorar o produto. O Product Goal é o estado futuro do produto: um de cada vez.", "5E7D52"), ("Sprint Backlog · Sprint Goal", "O porquê, o quê e o como do Sprint, dos e para os Developers. O Sprint Goal é o único objetivo do Sprint.", "4E6E8E"), ("Increment · Definition of Done", "Degrau concreto rumo ao Product Goal. Só é Incremento o que atende à Definition of Done; o resto volta para o Product Backlog.", "B04A1C")], "5E7D52")}</div>
<div class="exemplo"><b>Exemplo, apenas ilustrativo · aplicativo da Quintalva, rede de farmácias fictícia</b>
<p style="margin:6px 0 0"><b>Product Goal (o destino):</b> metade das recompras de medicamentos de uso contínuo acontece pelo aplicativo.</p>
<p style="margin:6px 0 0"><b>Sprint Goal (o passo):</b> quem tem receita cadastrada repete a última compra em três toques.</p>
<p style="margin:6px 0 0"><b>Definition of Done (a régua):</b> revisado por outra pessoa; testes automatizados passando; funciona em Android e iOS; acessibilidade verificada; nenhum dado pessoal em registro.</p></div>

<h3>Sprint Planning: três perguntas</h3>
<div class="grid g3">{cards([("1 · Por quê?", "Por que este Sprint é valioso? O Product Owner propõe como aumentar o valor; o Scrum Team inteiro define o Sprint Goal.", "E5662C"), ("2 · O quê?", "O que pode ser feito neste Sprint? Os Developers selecionam os itens do Product Backlog, em conversa com o Product Owner.", "B5781E"), ("3 · Como?", "Como o trabalho escolhido será feito? Só os Developers: decompõem os itens, muitas vezes em unidades de um dia ou menos.", "4E6E8E")], "5E7D52")}</div>
<p style="color:#5A5045">O resultado é o Sprint Backlog: Sprint Goal (por quê), itens selecionados (o quê) e o plano (como). Fonte: The Scrum Guide (2020).</p>
<h3>DEEP e INVEST: boas práticas, fora do Guia</h3>
<div class="grid g2">{cards([("DEEP · o Product Backlog inteiro", "Detalhado na medida certa (topo com mais detalhe, base com menos), Estimado, Emergente e Priorizado (no Guia: ordenado). Roman Pichler e Mike Cohn.", "7A4E6D"), ("INVEST · cada item", "Independente, Negociável, Valioso, Estimável, Small (pequeno o bastante para um Sprint) e Testável. Bill Wake (2003).", "5E7D52")], "5E7D52")}</div>
<p style="color:#5A5045"><b>Na prova:</b> o Guia não exige histórias de usuário, nem DEEP, nem INVEST.</p>

{secao("02", "Os valores do Scrum", "gem", "B5781E", "Cinco valores que orientam o comportamento")}
<div class="grid g3" style="margin-top:14px">{cards([("Compromisso", "O Scrum Team se compromete a alcançar os seus objetivos e a apoiar uns aos outros.", "2F6B6F"), ("Foco", "O foco principal é o trabalho do Sprint, para o melhor progresso possível rumo aos objetivos.", "B5781E"), ("Abertura", "O time e as partes interessadas são abertos sobre o trabalho e os desafios.", "4E6E8E"), ("Respeito", "As pessoas se respeitam como capazes e independentes, e são respeitadas como tal.", "7A4E6D"), ("Coragem", "Coragem para fazer a coisa certa e trabalhar em problemas difíceis.", "B04A1C"), ("Na prova", "Transparência é pilar, e não valor. A prova cobra a situação, e não a lista.", "4A3F37")], "B5781E")}</div>

<div class="ativ"><div class="cab">{disc("gem", "B5781E")}<h3 style="margin:0">Um Valor no Seu Trabalho</h3><span class="relog">7 min</span></div>
<p>Escolha um dos cinco valores e escreva uma situação real do seu trabalho, em uma linha, começando pelo nome do valor. Sem nome de pessoa ou de empresa.</p>
<div class="exemplo"><b>Exemplo, apenas ilustrativo:</b> Coragem: na véspera da Sprint Review, a Developer viu que o item não atendia à Definition of Done e disse isso ao time, em vez de apresentá-lo como pronto.</div>
<div class="reg"><h4>O SEU REGISTRO</h4>{c3("valor_situacao", "O Valor e a Situação", "Coragem: ...", 2)}</div></div>

<div class="ativ"><div class="cab">{disc("gem", "B5781E")}<h3 style="margin:0">Qual Valor Está em Jogo</h3><span class="relog">2 min</span></div>
<p>Para cada cena, marque o valor; depois, confira.</p>
<div class="reg" id="g-cas3"><h4>O SEU REGISTRO</h4>{cachoeira3()}<div class="barra"><button class="btn" data-conferir="g-cas3">{ic("check")} Conferir as respostas</button></div></div></div>

{secao("03", "O Product Owner · abre o Encontro 4", "target", "7A4E6D", "Maximizar o valor: o resultado, e não a quantidade")}
<p style="color:#5A5045">Este bloco abre o Encontro 4, em 18/12. O conteúdo fica aqui para quem quiser adiantar a leitura.</p>
<div class="grid g2" style="margin-top:14px">{cards([("Valor atual", "O valor que o produto entrega hoje. Exemplos: satisfação do cliente, receita por colaborador.", "5E7D52"), ("Valor não realizado", "O valor potencial se as necessidades de todos os clientes fossem atendidas. Exemplos: participação de mercado, lacuna de satisfação.", "B5781E"), ("Tempo de mercado", "A rapidez para entregar e aprender com o feedback. Exemplos: lead time, frequência de lançamentos.", "4E6E8E"), ("Capacidade de inovar", "A eficácia para entregar novas capacidades. Exemplos: tempo em inovação, dívida técnica.", "7A4E6D")], "7A4E6D")}</div>
<p style="color:#5A5045">As quatro áreas-chave de valor da Evidence-Based Management (Scrum.org). Acelerar entregas e deixar a qualidade cair reduz a capacidade de inovar: as quatro áreas se equilibram.</p>
<div class="grid g3">{cards([("Uma pessoa, e não um comitê", "Pode delegar o trabalho no Product Backlog, mas continua responsável. Quem quer mudar o Product Backlog precisa convencer o Product Owner.", "7A4E6D"), ("Posturas preferidas", "Visionário, colaborador, representante do cliente, tomador de decisão, experimentador e influenciador (Lukassen e Schuurman, 2023).", "7A4E6D"), ("O lançamento", "Mais de um Incremento por Sprint é possível, e ele pode ser entregue antes do fim do Sprint, se gerar valor.", "7A4E6D")], "7A4E6D")}</div>

{secao("04", "A IA do Scrum Master e do Product Owner", "sparkles", "4E6E8E", "A IA apoia; a responsabilidade continua com as pessoas")}
<div class="grid g3" style="margin-top:14px">{cards([("Scrum Master", "PSM-AI Essentials (Scrum.org): a IA ajuda a resumir, preparar e facilitar; o pensamento crítico e a autogestão do time continuam humanos.", "4E6E8E"), ("Product Owner", "PSPO-AI Essentials (Scrum.org): a IA apoia cada postura do Product Owner; a decisão sobre o valor continua com ele.", "4E6E8E"), ("Três cuidados", "Dados (nada pessoal ou sigiloso), transparência com os usuários e os custos que passam despercebidos, como revisar e validar as respostas.", "4E6E8E")], "4E6E8E")}</div>
<div class="exemplo"><b>Um pedido bem feito, apenas ilustrativo:</b> Você é um analista de produto. Estas são as 120 avaliações do aplicativo da Quintalva, sem dados pessoais. Agrupe em até cinco temas, com a frequência de cada um e dois comentários de exemplo. Responda em tabela. Não proponha soluções.</div>

{depois3}
<div class="ativ"><div class="cab">{disc("calendar", "5E7D52")}<h3 style="margin:0">Até o Próximo Encontro</h3></div>
<p>Amanhã, 18/12, das 19h às 22h, temos o Encontro 4: o Product Owner e o valor do produto, a IA no trabalho do Scrum Master, burn-down e burn-up, o futuro do papel e a estratégia para a prova.</p>
<div class="reg"><h4>O SEU REGISTRO</h4>
{c3("meu_goal", "O Product Goal do Meu Produto", "Em uma frase: o estado futuro do produto", 2)}
{c3("pergunta", "A Minha Pergunta para o Encontro 4", "Uma dúvida que ficou desta noite", 2)}</div></div>
<div class="barra"><button class="btn" onclick="document.getElementById('exportar').click()">{ic("download")} Exportar as minhas respostas</button><button class="btn l" onclick="window.print()">{ic("printer")} Imprimir ou salvar em PDF</button></div>
</main>'''
(DOCS / "e3.html").write_text(pagina("Encontro 3 · Os valores do Scrum e o valor do produto · Scrum Master e Product Owner 2026", e3, "encontro3", "e3"), encoding="utf-8")
