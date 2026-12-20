# Página do Encontro 4 (executada dentro de build.py, depois de e3.py)
def c4(k, rot, dica, linhas=3):
    return f'<div><label class="c" for="e4_{k}">{rot}</label><textarea id="e4_{k}" data-campo="e4.{k}" rows="{linhas}" placeholder="{e(dica)}"></textarea></div>'

def escolha4(gid, itens, ops):
    it = ""
    for k, txt, certo, expl in itens:
        o = "".join(f'<label><input type="radio" name="e4_{gid}{k}" value="{v}" data-campo="e4.{gid}{k}">{e(r)}</label>' for v, r in ops)
        rot = dict(ops)[certo]
        it += f'<div class="caso" data-certo="{certo}" data-rot="{e(rot)}" data-expl="{e(expl)}"><p><b>{k}.</b> {e(txt)}</p><div class="opcoes">{o}</div><p class="res" style="margin-top:8px"></p></div>'
    return it

AREAS = [("V", "Valor atual"), ("N", "Valor não realizado"), ("T", "Tempo de mercado"), ("I", "Capacidade de inovar")]
MED = [("1", "Satisfação do cliente", "V", "Mede o valor que o produto entrega hoje."),
       ("2", "Participação de mercado", "N", "Mostra o valor ainda não capturado."),
       ("3", "Lead time, do pedido do cliente à entrega", "T", "Mede a rapidez para entregar e aprender."),
       ("4", "Tempo gasto com defeitos e dívida técnica", "I", "Pesa na eficácia para entregar novas capacidades."),
       ("5", "Frequência de lançamentos", "T", "Mede a rapidez para entregar e aprender."),
       ("6", "Distância entre a experiência atual e a desejada pelo cliente", "N", "É valor ainda não realizado.")]
BU = [("Cena", "Depois do Sprint 7, a data prevista de lançamento se afastou. No burn-up, o concluído subiu de 10 em 10 pontos do Sprint 1 ao 7, e o escopo foi de 100 para 120 pontos. Qual é a leitura correta?", "B",
       "O ritmo se manteve e o alvo cresceu. O Product Owner decide com as partes interessadas: mantém o escopo e ajusta a data, ou mantém a data e reordena o que entra. Hora extra nunca é a resposta de prova.")]
BU_OPS = [("A", "O time desacelerou e precisa de horas extras"), ("B", "O escopo cresceu, e o ritmo se manteve"), ("C", "O gráfico não permite nenhuma conclusão")]

PULSO = "https://ginoterentimjr.github.io/pulso/r/?e="
slides4 = (f'<a class="mat" href="materiais/{SLIDES[4]}" download>{disc("download", "5E7D52")}<div><small>SLIDES DO ENCONTRO 4 · PDF</small><b>Baixar os slides</b><br><span class="salvo">O arquivo completo do encontro, para consulta e estudo</span></div></a>'
           if SLIDES[4] else
           f'<div class="mat tr">{disc("presentation", "A2988C")}<div><small>SLIDES DO ENCONTRO 4 · PDF</small><b>Disponíveis ao fim do encontro</b><br><span class="salvo">O arquivo entra aqui depois das 22h de 18/12</span></div></div>')

def pulso_card(rot, tit, ev, txt):
    return (f'<a class="mat" href="{PULSO}{ev}" target="_blank" rel="noopener">{disc("radio", "E5662C")}<div><small>{rot}</small><b>{tit}</b><br>'
            f'<span class="salvo">{txt}</span></div></a>')

e4 = f'''<section class="capa" style="background-image:url(img/painel_b5.jpg)"><div class="in"><span class="tarja">ENCONTRO 4 · 18/12 · 19H ÀS 22H</span>
<h1>O valor, a previsão <em>e o Scrum Master</em></h1><p>O Product Owner e as áreas de valor; burn-down, burn-up e lançamento; o Scrum Master, os times autogerenciados e o Nexus; a IA e o futuro do papel; a estratégia para a prova e o simulado.</p></div></section>
<main>
{video_bloco(4, "5E7D52")}<div class="sob" style="color:#5E7D52">Materiais do encontro</div>
<div class="grid g2">{slides4}
<div class="k" style="display:flex;gap:16px;align-items:center">{disc("award", "B04A1C")}<div><small style="font-size:12.5px;font-weight:700;letter-spacing:.14em;color:#8D8377">SIMULADO AO VIVO · FIM DA NOITE</small><br><b>link.ginoterentim.com/scrum-quiz</b><br><span class="salvo">20 questões: Product Owner e valor, previsão, Scrum Master, Nexus e IA</span></div></div>
<a class="mat" href="ia.html">{disc("sparkles", "4E6E8E")}<div><small>MATERIAL COMPLEMENTAR</small><b>A IA no trabalho do SM e do PO</b><br><span class="salvo">Fundamentos, ética, pedidos eficazes e exercícios com gabarito</span></div></a>
{pulso_card("PULSO 1 · BLOCO 1", "Product Owner e valor", "smpo-2026-encontro-4-pul-s37g", "Três perguntas, respostas anônimas")}
{pulso_card("PULSO 2 · RETOMADA", "Previsão e lançamento", "smpo-2026-encontro-4-pul-qmak", "Três perguntas, respostas anônimas")}
{pulso_card("PULSO 3 · BLOCO 3", "Scrum Master e times", "smpo-2026-encontro-4-pul-vmx7", "Três perguntas, respostas anônimas")}
{pulso_card("PULSO 4 · BLOCO 4", "A IA e o Scrum Master", "smpo-2026-encontro-4-pul-f96a", "Três perguntas, respostas anônimas")}</div>

<div class="sob" style="color:#4A3F37">Objetivos</div><h2>Ao término deste encontro, <em>você será capaz de:</em></h2>
<div class="k obj"><ol>
<li><b>Explicar</b> como o Product Owner maximiza o valor do produto, com a Evidence-Based Management, o Product Goal e as partes interessadas.</li>
<li><b>Interpretar</b> um burn-down e um burn-up e decidir com base no que já aconteceu.</li>
<li><b>Distinguir</b> o que o Scrum Master faz pelo time, pelo Product Owner e pela organização, e o que ele não faz.</li>
<li><b>Aplicar</b> uma estratégia de prova, reconhecendo o lugar da IA no trabalho do Scrum Master.</li></ol></div>

<div class="sob" style="color:#4A3F37">Onde estamos no caminho</div>{mapa(4)}

<div class="barra"><button class="btn" id="exportar">{ic("download")} Exportar as minhas respostas</button><button class="btn l" id="imprimir">{ic("printer")} Imprimir ou salvar em PDF</button><span class="salvo"></span></div>

{secao("01", "Product Owner e valor", "target", "7A4E6D", "Maximizar o valor: o resultado, e não a quantidade")}
<div class="grid g2" style="margin-top:14px">{cards([("Valor atual · Current Value", "O valor que o produto entrega hoje. Exemplo: satisfação do cliente.", "5E7D52"), ("Valor não realizado · Unrealized Value", "O valor potencial se as necessidades de todos os clientes possíveis fossem atendidas. Exemplo: participação de mercado.", "B5781E"), ("Tempo de mercado · Time to Market", "A rapidez para entregar e aprender com o feedback. Exemplos: lead time, frequência de lançamentos.", "4E6E8E"), ("Capacidade de inovar · Ability to Innovate", "A eficácia para entregar novas capacidades. Exemplo: tempo gasto com defeitos e dívida técnica.", "7A4E6D")], "7A4E6D")}</div>
<p style="color:#5A5045">As quatro áreas-chave de valor da Evidence-Based Management (Scrum.org). Duas olham o mercado; duas, a capacidade da organização. Acelerar entregas e deixar a qualidade cair reduz a capacidade de inovar.</p>
<h3>Metas em três níveis, um ciclo empírico</h3>
<div class="grid g3">{cards([("Meta estratégica", "De longo prazo, ligada à missão.", "7A4E6D"), ("Metas intermediárias", "Mostram se o caminho está certo.", "7A4E6D"), ("Metas táticas imediatas", "De curto prazo, perseguidas agora pelo time.", "7A4E6D")], "7A4E6D")}</div>
<p style="color:#5A5045">Entre elas, o ciclo empírico: formular uma hipótese de melhoria, fazer um experimento e medir o resultado contra a meta. É o ciclo do domínio complexo do Encontro 2.</p>

<div class="ativ"><div class="cab">{disc("chart-column", "7A4E6D")}<h3 style="margin:0">Seis Medidas, Quatro Áreas</h3><span class="relog">3 min</span></div>
<p>Para cada medida, marque a área de valor; depois, confira.</p>
<div class="reg" id="g-med4"><h4>O SEU REGISTRO</h4>{escolha4("med", MED, AREAS)}<div class="barra"><button class="btn" data-conferir="g-med4">{ic("check")} Conferir as respostas</button></div></div></div>

<h3>Product Goal e quem faz o quê no Product Backlog</h3>
<div class="grid g2">{cards([("Product Owner", "Desenvolve e comunica o Product Goal, cria e comunica os itens, ordena o Product Backlog e garante que seja transparente, visível e entendido. Pode delegar, mas continua responsável.", "7A4E6D"), ("Developers", "Dimensionam os itens que vão fazer e refinam o Product Backlog com o Product Owner.", "4E6E8E"), ("Scrum Master", "Ajuda o Product Owner a encontrar técnicas para definir o Product Goal e gerenciar o Product Backlog.", "B5781E"), ("Partes interessadas", "Influenciam; para mudar o Product Backlog, precisam convencer o Product Owner.", "5E7D52")], "7A4E6D")}</div>
<p style="color:#5A5045">O Product Goal é o estado futuro do produto. O Scrum Team trabalha em um Product Goal por vez: alcança ou abandona um antes de assumir o próximo. Fonte: The Scrum Guide (2020).</p>
<div class="grid g2">{cards([("Posturas preferidas", "Visionário, colaborador, representante do cliente, tomador de decisão, experimentador e influenciador.", "5E7D52"), ("Posturas mal compreendidas", "Escriturário, redator de histórias, gerente de projetos, especialista único, guardião do portão e gerente.", "B04A1C")], "7A4E6D")}</div>
<p style="color:#5A5045">Fonte: Scrum.org, Product Owner Stances (Chris Lukassen e Robbin Schuurman).</p>
<div class="exemplo"><b>A situação clássica da prova:</b> um cliente quer um item novo no meio do Sprint, e isso compromete o Sprint Goal. Os Developers pedem ao Product Owner que converse com o cliente; o Product Owner avalia e, se for o caso, o item entra no Product Backlog. O Sprint Goal não é posto em risco.</div>

{secao("02", "Previsão e lançamento", "gauge", "4E6E8E", "Prever com o que já aconteceu")}
<div class="grid g2" style="margin-top:14px">{cards([("Burn-down · quanto falta", "Trabalho restante ao longo do tempo. Real acima do ideal é sinal para inspecionar, e não veredito sobre as pessoas. Esconde a mudança de escopo.", "4E6E8E"), ("Burn-up · o feito e o alvo", "Duas linhas: o concluído e o escopo total. Quando se encontram, o lançamento está pronto. Mostra se o time desacelerou ou se o alvo cresceu.", "5E7D52")], "4E6E8E")}</div>
<div class="grid g3">{cards([("Desempenho passado", "Na Sprint Planning, conhecer o desempenho anterior, a capacidade futura e a Definition of Done torna a previsão mais confiável.", "4E6E8E"), ("Velocidade fora do Guia", "Prática possível, como pontos de história e estimativas, mas não obrigatória, e não serve para comparar times.", "4E6E8E"), ("Previsão se revisa", "A cada Sprint chegam dados novos: a previsão é atualizada, e não defendida.", "4E6E8E")], "4E6E8E")}</div>
<p style="color:#5A5045">Em ambientes complexos, somente o que já aconteceu pode ser usado para a tomada de decisão voltada para o futuro. Burn-down e burn-up são práticas úteis, e o Guia não as exige.</p>
<h3>Lançamento: quando o valor chega ao cliente</h3>
<div class="grid g3">{cards([("O Incremento nasce", "Quando um item atende à Definition of Done; pode haver mais de um Incremento no mesmo Sprint.", "5E7D52"), ("Antes do fim do Sprint", "Um Incremento pode ser entregue às partes interessadas antes do fim do Sprint.", "5E7D52"), ("A Sprint Review não é portão", "Nunca deve ser considerada um marco para liberar valor. A decisão de lançar é do Product Owner.", "5E7D52")], "5E7D52")}</div>
<p style="color:#5A5045">O roadmap é uma prática de produto, fora dos artefatos do Scrum, que mostra como o produto deve evoluir rumo ao Product Goal. Para ir além: o roadmap orientado a metas, de Roman Pichler.</p>

<div class="ativ"><div class="cab">{disc("chart-column", "4E6E8E")}<h3 style="margin:0">Leia o Burn-up e Decida</h3><span class="relog">3 min</span></div>
<div class="reg" id="g-bu4"><h4>O SEU REGISTRO</h4>{escolha4("bu", BU, BU_OPS)}<div class="barra"><button class="btn" data-conferir="g-bu4">{ic("check")} Conferir a resposta</button></div></div></div>

{secao("03", "Scrum Master e times", "users-round", "B5781E", "O Scrum Master responde pela eficácia do Scrum Team")}
<div class="grid g3" style="margin-top:14px">{cards([("Ao Scrum Team", "Treina em autogestão e multifuncionalidade; ajuda a focar em Incrementos de alto valor; provoca a remoção de impedimentos; garante que os eventos aconteçam, positivos, produtivos e dentro do timebox.", "B5781E"), ("Ao Product Owner", "Ajuda com técnicas para o Product Goal e o Product Backlog; ajuda o time a entender itens claros e concisos; ajuda no planejamento empírico do produto; facilita a colaboração com as partes interessadas, quando pedido ou necessário.", "7A4E6D"), ("À organização", "Lidera, treina e orienta a adoção do Scrum; planeja e aconselha implementações; ajuda a aplicar uma abordagem empírica; remove barreiras entre partes interessadas e times.", "4E6E8E")], "B5781E")}</div>
<p style="color:#5A5045"><b>Na prova, os verbos:</b> o Scrum Master provoca a remoção de impedimentos, e não remove tudo sozinho; garante que os eventos aconteçam, sem precisar conduzi-los.</p>
<div class="grid g2">{cards([("Autogerenciados", "O Scrum Team decide internamente quem faz o quê, quando e como. Sem subtimes nem hierarquias: todos são Developers.", "B5781E"), ("Multifuncionais", "Juntos, os membros têm todas as habilidades necessárias para criar valor a cada Sprint. Time grande demais se divide em vários Scrum Teams, com o mesmo Product Goal, Product Backlog e Product Owner.", "B5781E")], "B5781E")}</div>
<h3>Nexus: o Scrum com três a nove times</h3>
<div class="grid g3">{cards([("Um produto", "Um Product Owner e um Product Backlog para cerca de três a nove Scrum Teams.", "4A3F37"), ("Nexus Integration Team", "Product Owner, um Scrum Master e membros dos times: responde por um Incremento Integrado pronto ao menos a cada Sprint.", "4A3F37"), ("Eventos e artefatos", "Refinamento entre times; Nexus Sprint Planning, Daily, Review (substitui as Reviews dos times) e Retrospective; Nexus Sprint Backlog com o Nexus Sprint Goal; Incremento Integrado com a Definition of Done.", "4A3F37")], "4A3F37")}</div>
<p style="color:#5A5045">Fonte: Scrum.org, The Nexus Guide. Na PSM I, a regra que mais aparece: um produto, um Product Backlog, um Product Owner, a mesma Definition of Done.</p>

{secao("04", "A IA e o futuro do Scrum Master", "sparkles", "4E6E8E", "A IA apoia; o julgamento continua humano")}
<div class="grid g3" style="margin-top:14px">{cards([("Ao time", "A IA resume eventos e acordos, mostra padrões nos dados de fluxo e sugere formatos de Retrospective. Humano: ler o clima, facilitar o conflito e devolver o problema ao time.", "4E6E8E"), ("Ao Product Owner", "A IA organiza o feedback de clientes, prepara opções de ordenação e simula cenários de lançamento. A decisão sobre o valor continua do Product Owner.", "4E6E8E"), ("À organização", "A IA aponta que cinco times citaram requisitos pouco claros; o diagnóstico (falta de Product Owner, desalinhamento, dívida técnica) é do Scrum Master.", "4E6E8E")], "4E6E8E")}</div>

<p style="color:#5A5045"><b>Para estudar mais:</b> o <a href="ia.html">material complementar de IA</a> traz fundamentos, segurança e ética, pedidos eficazes e exercícios com gabarito, nas categorias das provas PSM-AI e PSPO-AI Essentials.</p>
<div class="ativ"><div class="cab">{disc("radio", "E5662C")}<h3 style="margin:0">Sumindo ou Mudando?</h3><span class="relog">6 min</span></div>
<p>Registre aqui a sua situação. Uma linha, com um exemplo real, sem nome de pessoa nem de empresa.</p>
<div class="exemplo"><b>Exemplo, apenas ilustrativo:</b> Mudando: o papel de Scrum Master foi incorporado à coordenação, e a IA passou a resumir as Retrospectives; ninguém mais responde pela melhoria contínua.</div>
<div class="reg"><h4>O SEU REGISTRO</h4>{c4("sumindo_mudando", "A Minha Situação", "Sumindo ou mudando: ...", 2)}</div></div>

{secao("05", "Prova e simulado", "award", "B04A1C", "Seis táticas para a PSM I e a PSPO I")}
<div class="grid g3" style="margin-top:14px">{cards([("1 · O Guia em inglês", "Três leituras, com calma: a prova usa os termos dele.", "B04A1C"), ("2 · Open Assessments", "Gratuitos na Scrum.org, até passar de 95% com folga.", "B04A1C"), ("3 · Pelo Guia", "Responda pelo Guia, e não pela prática da sua empresa.", "B04A1C"), ("4 · Palavras-chave", "Deve, sempre, nunca, somente, quem: uma palavra muda a resposta.", "B04A1C"), ("5 · Marque e siga", "Na dúvida, marque e siga; o relógio não espera.", "B04A1C"), ("6 · Simulados do curso", "Refaça os simulados dos quatro encontros, com o gabarito comentado.", "B04A1C")], "B04A1C")}</div>
<p style="color:#5A5045">Formato da PSM I e da PSPO I: 80 questões, 60 minutos, 85% para aprovação, em inglês. Cerca de 45 segundos por questão.</p>

<div class="ativ"><div class="cab">{disc("flag", "5E7D52")}<h3 style="margin:0">Depois do Curso</h3></div>
<p>O certificado de participação é liberado neste workbook para quem tiver 80% de presença registrada na Pionira. As gravações chegam ao YouTube na semana que vem.</p>
<div class="reg"><h4>O SEU REGISTRO</h4>
{c4("data_prova", "A Data da Minha Prova", "PSM I ou PSPO I, e a data em que vou fazer", 1)}
{c4("plano", "O Meu Plano até a Prova", "Leituras do Guia, Open Assessments e simulados, semana a semana", 3)}
{c4("muda", "O Que Muda no Meu Trabalho", "Uma prática que começo na segunda-feira", 2)}</div></div>
<div class="barra"><button class="btn" onclick="document.getElementById('exportar').click()">{ic("download")} Exportar as minhas respostas</button><button class="btn l" onclick="window.print()">{ic("printer")} Imprimir ou salvar em PDF</button></div>
</main>'''
(DOCS / "e4.html").write_text(pagina("Encontro 4 · O valor, a previsão e o Scrum Master · Scrum Master e Product Owner 2026", e4, "encontro4", "e4"), encoding="utf-8")
