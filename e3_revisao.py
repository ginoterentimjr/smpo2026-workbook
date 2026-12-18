# Encontro 3, depois da aula: áudio, gravação por assunto, perguntas da turma e revisão espaçada (executado dentro de e3.py)
def link_t(seg):
    url = GRAVACAO.get(3)
    h = f"{seg // 3600}:{seg % 3600 // 60:02d}:{seg % 60:02d}"
    if not url:
        return f'<b class="tempo">{h}</b>'
    sep = "&" if "?" in url else "?"
    alvo = f"{url}{sep}t={seg}s" if "youtu" in url else f"{url}#t={seg}s"
    return f'<a class="tempo" href="{alvo}" target="_blank" rel="noopener"><b>{h}</b></a>'


def hs(t):
    p = [int(x) for x in t.split(":")]
    return p[0] * 3600 + p[1] * 60 + p[2]


INDICE3 = [("0:07:09", "Retomada do Encontro 2"), ("0:16:43", "O desenho do Scrum começa"), ("0:17:18", "Product Backlog"), ("0:18:50", "DEEP"),
           ("0:25:14", "Meta do Produto"), ("0:27:11", "INVEST"), ("0:30:24", "MoSCoW"), ("0:36:15", "A Sprint"), ("0:37:20", "Sprint Planning e o Golden Circle"),
           ("0:43:20", "Caixa de tempo"), ("0:47:05", "Sprint Backlog"), ("0:49:26", "Incremento"), ("0:51:07", "Definição de Pronto e de Ready: o pão"),
           ("0:57:09", "Daily Scrum"), ("1:02:12", "Sprint Review"), ("1:11:44", "Sprint Retrospective"), ("1:21:22", "Oito pegadinhas: mito ou fato"),
           ("1:22:43", "Os cinco valores"), ("1:50:39", "A IA do Scrum Master e do Product Owner"), ("2:03:26", "O simulado comentado")]

PERG3 = [("O que a prova PSPO cobra de diferente da PSM?", "0:13:05"), ("Vale a pena tirar a PSM I em 2027?", "0:14:29"),
         ("O Scrum Master vai acabar? E o relatório do Gartner?", "0:15:23"), ("Relatório de status: de onde vem a informação?", "0:18:16"),
         ("Quando o Product Backlog fica pronto?", "0:23:35"), ("Sprint de 15 dias: quanto dura a Sprint Planning?", "0:55:03"),
         ("Pode ter o CEO na Sprint Review?", "1:02:56"), ("Posso pedir feedback ao Product Owner antes da Review?", "1:08:16"),
         ("Quem define a Definição de Pronto?", "1:20:27"), ("Existe Sprint zero?", "1:23:39"), ("O Scrum reconhece user story?", "1:26:01"),
         ("Um produto pode ter dois Product Owners?", "1:59:05"), ("Como superar o teatro da agilidade?", "2:25:13"), ("Roadmap é obrigatório no Scrum?", "2:32:59")]

REV3 = [
    ("2026-12-18", "Rodada 1 · um dia depois", [
        ("1", "Numa Sprint de duas semanas, qual é a duração máxima da Sprint Planning?", ["2 horas", "4 horas", "8 horas"], "8 horas",
         "O Guia fixa até 8 horas para uma Sprint de um mês e diz que, em Sprints menores, ela normalmente é menor. O teto continua sendo 8 horas."),
        ("2", "Quem responde pelo Sprint Backlog?", ["O Product Owner", "Os Developers", "O Scrum Master"], "Os Developers",
         "O Sprint Backlog é um plano dos Developers e para os Developers."),
        ("3", "Qual é o compromisso do Product Backlog?", ["A Meta da Sprint", "A Meta do Produto", "A Definição de Pronto"], "A Meta do Produto",
         "Product Backlog e Meta do Produto; Sprint Backlog e Meta da Sprint; Incremento e Definição de Pronto."),
        ("4", "No fim da Sprint, um item não atende à Definição de Pronto. O que acontece com ele?",
         ["Volta ao Product Backlog", "É apresentado na Review como quase pronto", "Entra sozinho na próxima Sprint"], "Volta ao Product Backlog",
         "Item que não atende à Definição de Pronto não pode ser liberado nem apresentado na Review: volta ao Product Backlog."),
        ("5", "O Guia do Scrum exige que os itens sejam escritos como user stories?", ["Sim", "Não"], "Não",
         "O Guia fala só em itens do Product Backlog, em qualquer formato. User story é uma prática, não uma regra.")]),
    ("2026-12-20", "Rodada 2 · três dias depois", [
        ("6", "Quem pode cancelar uma Sprint?", ["O Scrum Master", "O Product Owner", "Qualquer pessoa do Scrum Team"], "O Product Owner",
         "Só o Product Owner cancela, e só quando a Meta da Sprint perde o sentido."),
        ("7", "Para quem é a Daily Scrum?", ["Para os Developers", "Para o Product Owner", "Para os gestores"], "Para os Developers",
         "O Product Owner e o Scrum Master só participam como Developers, se estiverem trabalhando em itens do Sprint Backlog."),
        ("8", "O que é a Sprint Review?", ["Uma apresentação formal aos stakeholders", "Uma sessão de trabalho para inspecionar o resultado e adaptar", "O portão de aprovação da release"],
         "Uma sessão de trabalho para inspecionar o resultado e adaptar", "A Review é sessão de trabalho, não apresentação, e não é portão para liberar valor."),
        ("9", "Transparência é:", ["Um dos cinco valores do Scrum", "Um dos três pilares do empirismo"], "Um dos três pilares do empirismo",
         "Pilares: transparência, inspeção e adaptação. Valores: compromisso, foco, abertura, respeito e coragem."),
        ("10", "A organização não tem um padrão de Pronto. Quem cria a Definição de Pronto?", ["O Scrum Team", "O Product Owner sozinho", "O Scrum Master"], "O Scrum Team",
         "Sem padrão da organização, o Scrum Team cria uma Definição de Pronto adequada ao produto.")]),
    ("2026-12-24", "Rodada 3 · uma semana depois", [
        ("11", "Existe Sprint zero no Scrum?", ["Sim, para preparar o ambiente", "Não: toda Sprint gera ao menos um Incremento"], "Não: toda Sprint gera ao menos um Incremento",
         "Não há Sprint de preparação nem de estabilização no Guia."),
        ("12", "Três Scrum Teams trabalham no mesmo produto. Quantos Product Backlogs e Product Owners?", ["Um de cada", "Três de cada", "Um backlog e três Product Owners"], "Um de cada",
         "Um produto, um Product Backlog, um Product Owner, mesmo com vários times."),
        ("13", "O Product Owner diz aos Developers como implementar um item. Que valor está mais em risco?", ["Foco", "Respeito", "Coragem"], "Respeito",
         "Os Developers decidem como transformar itens em Incremento; tirar isso deles fere o respeito e a autogestão."),
        ("14", "Pode haver mais de um Incremento numa Sprint, liberado antes da Review?", ["Sim", "Não"], "Sim",
         "Vários Incrementos podem ser criados numa Sprint, e a Review não é portão para a entrega."),
        ("15", "A Meta da Sprint pode mudar no meio da Sprint?", ["Sim, se o Product Owner quiser", "Não: o escopo pode ser renegociado, sem pôr a meta em risco"],
         "Não: o escopo pode ser renegociado, sem pôr a meta em risco", "A Meta da Sprint fica fixa. Se perder o sentido, o Product Owner cancela a Sprint.")]),
]


def revisao3():
    out = ""
    for data, titulo, qs in REV3:
        d = data.split("-")
        itens = ""
        for n, q, ops, certo, expl in qs:
            radios = "".join(f'<label><input type="radio" name="rv3_{n}" value="{e(o)}" data-campo="e3.rev{n}">{e(o)}</label>' for o in ops)
            itens += (f'<div class="caso" data-certo="{e(certo)}" data-rot="{e(certo)}" data-expl="{e(expl)}"><p><b>{n}.</b> {e(q)}</p>'
                      f'<div class="opcoes">{radios}</div><p class="res" style="margin-top:8px"></p></div>')
        gid = f"rv3-{data}"
        out += (f'<div class="reg" id="{gid}" data-libera="{data}" style="margin-top:14px"><h4>{e(titulo.upper())}</h4>'
                f'<p class="trava">Esta rodada abre em {d[2]}/{d[1]}. Voltar no dia certo faz a memória trabalhar: é isso que fixa o conteúdo.</p>{itens}'
                f'<div class="barra"><button class="btn" data-conferir="{gid}">{ic("check")} Conferir as respostas</button></div></div>')
    return out


audio3 = ('<div class="k" style="display:flex;gap:16px;align-items:center;flex-wrap:wrap">' + disc("radio", "4E6E8E") +
          '<div style="flex:1;min-width:240px"><small style="font-size:12.5px;font-weight:700;letter-spacing:.14em;color:#8D8377">O ENCONTRO 3 EM 5 MINUTOS · ÁUDIO</small><br>'
          '<b>Para ouvir no carro ou na caminhada</b><br>'
          '<audio controls preload="none" style="width:100%;margin-top:8px" src="materiais/SMPO2026_Encontro3_Resumo_5_minutos.mp3"></audio>'
          '<span class="salvo">Narração com a voz do professor, gerada por IA a partir do conteúdo da aula.</span></div></div>')

indice3 = "".join(f'<div style="padding:4px 0;border-bottom:1px solid #EFE7DC">{link_t(hs(t))} · {e(n)}</div>' for t, n in INDICE3)
perg3 = "".join(f'<div style="padding:4px 0;border-bottom:1px solid #EFE7DC">{link_t(hs(t))} · {e(q)}</div>' for q, t in PERG3)

depois3 = (secao("05", "Para revisar o Encontro 3", "rotate-ccw", "4E6E8E", "Ouça, encontre na gravação e teste a memória") +
           f'<div style="margin-top:14px">{audio3}</div>'
           f'<h3>Encontre o assunto na gravação</h3><div class="k"><div class="grid g2" style="gap:4px 24px">{indice3}</div>'
           '<p class="salvo" style="margin-top:10px">Os tempos são da gravação completa do Encontro 3.</p></div>'
           f'<h3>A sua pergunta foi respondida aqui</h3><div class="k"><div style="display:grid;gap:4px">{perg3}</div></div>'
           '<h3>Revisão espaçada</h3><p style="color:#5A5045">Cinco perguntas hoje, cinco daqui a três dias e cinco daqui a uma semana. '
           'Responda de memória, sem consultar, e só depois confira: errar e corrigir aqui é o que faz acertar na prova.</p>' + revisao3())
