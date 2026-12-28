#!/usr/bin/env python3
"""Gera o workbook digital da turma Scrum Master e Product Owner 2026 (pasta docs/).

As respostas ficam apenas no navegador de cada participante; o site não envia nada a servidor.
SLIDES diz, para cada encontro, o PDF dos slides publicado depois da aula (None antes dela).
"""
import json, html, pathlib

RAIZ = pathlib.Path(__file__).parent
DOCS = RAIZ / "docs"
D = json.load(open(RAIZ / "dados.json", encoding="utf-8"))
SLIDES = {1: "SMPO2026_Encontro1_Slides.pdf", 2: "SMPO2026_Encontro2_Slides.pdf", 3: "SMPO2026_Encontro3_Slides.pdf", 4: "SMPO2026_Encontro4_Slides.pdf"}
# Link da gravação de cada encontro (YouTube ou Vimeo). Com o link, os tempos da página viram atalhos para o minuto certo.
GRAVACAO = {1: "https://www.youtube.com/watch?v=ooHcUfXi81M", 2: "https://www.youtube.com/watch?v=0eZrRoxfMjs", 3: "https://www.youtube.com/watch?v=22AQmxxTbeY", 4: "https://www.youtube.com/watch?v=v0tgMQ-2thA"}
PLAYLIST = "https://www.youtube.com/playlist?list=PLfVqZeiPoYy8"


def ytid(u):
    import re as _re
    m = _re.search(r"(?:v=|youtu\.be/|/live/|/embed/|/shorts/)([A-Za-z0-9_-]{11})", u or "")
    return m.group(1) if m else None
PULSO = "https://ginoterentimjr.github.io/pulso/r/?i="
_U = "https://ginoterentimjr.github.io/smpo2026-workbook/"
OG = {"gravacoes": (f'<meta property="og:type" content="website"><meta property="og:title" content="As gravações dos quatro encontros · Scrum Master e Product Owner 2026">'
                    f'<meta property="og:description" content="Cada noite completa, para rever até a prova. Disponível até 31 de dezembro.">'
                    f'<meta property="og:image" content="{_U}img/email/grav_hero.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="700">'
                    f'<meta property="og:url" content="{_U}gravacoes.html"><meta name="twitter:card" content="summary_large_image">')}

ENCONTROS = [
    (1, "2026-12-15T19:00:00-03:00", "15/12", "A origem do ágil", "Dos tipos de problema ao nascimento do Scrum", "capa.jpg", "B04A1C", "e1.html"),
    (2, "2026-12-16T19:00:00-03:00", "16/12", "O que cada decisão requer", "Do problema às decisões, com o framework Cynefin", "e2_capa.jpg", "4E6E8E", "e2.html"),
    (3, "2026-12-17T19:00:00-03:00", "17/12", "Os valores e o valor do produto", "Valores do Scrum, Product Owner e IA", "painel_b3.jpg", "4E6E8E", "e3.html"),
    (4, "2026-12-18T16:30:00-03:00", "18/12", "O valor, a previsão e o Scrum Master", "Product Owner, previsão, Scrum Master e prova", "painel_b5.jpg", "5E7D52", "e4.html"),
]

e = html.escape
ic = lambda n: f'<span class="i" style="--i:url(ic/{n}.svg)"></span>'
disc = lambda n, c: f'<span class="disc" style="background:#{c}">{ic(n)}</span>'


def video_bloco(n, cor):
    url = GRAVACAO.get(n)
    vid = ytid(url)
    if not vid:
        return ""
    return (f'<section class="vid" id="gravacao" style="--c:#{cor}"><div class="vid-tx">'
            f'<span class="novo">{ic("sparkles")} NOVO</span><small>GRAVAÇÃO DO ENCONTRO {n} · YOUTUBE</small>'
            f'<h3>Reveja o encontro completo</h3><p>A aula inteira, do início ao simulado comentado. Assista aqui ou no YouTube.</p>'
            f'<a class="btn-yt" href="{e(url)}" target="_blank" rel="noopener">{ic("circle-play")} Abrir no YouTube</a></div>'
            f'<div class="vid-fr"><iframe loading="lazy" src="https://www.youtube-nocookie.com/embed/{vid}?rel=0" title="Gravação do Encontro {n}" '
            f'allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></div></section>')


def pagina(titulo, corpo, pagina_id, ativo):
    nav = "".join(f'<a href="{h}"{" style=\"color:#E5662C;opacity:1\"" if a == ativo else ""}>{t}{"<sup class=\"nv\">NOVO</sup>" if a == "gravacoes" else ""}</a>' for a, t, h in (("mapa", "Meu mapa", "index.html"), ("materiais", "Materiais", "materiais.html"), ("gravacoes", "Gravações", "gravacoes.html"), ("simulados", "Simulados", "simulados.html"), ("glossario", "Glossário", "glossario.html"), ("cert", "Certificado", "index.html#certificado")))
    return f'''<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(titulo)}</title>{OG.get(pagina_id, "")}<link rel="stylesheet" href="estilo.css?v=28dez"><link rel="icon" href="img/logo-gt-mark.png"></head>
<body data-pagina="{pagina_id}">
<header class="top"><img src="img/logo-gt-mark.png" alt=""><div class="m">GINO TERENTIM<small>RETHINKING LEARNING</small></div><div class="prazo" id="prazo" data-fim="2027-01-01T02:59:59Z" title="O workbook fica disponível até 23h59 de 31 de dezembro de 2026 (horário de Brasília)"><span class="i" style="--i:url(ic/timer.svg)"></span><span class="pz-r">DISPONÍVEL ATÉ 31/12</span><span class="pz-v" id="pz-v">&nbsp;</span></div><nav>{nav}</nav></header>
{corpo}
<footer>Gino Terentim · Rethinking Learning · Scrum Master e Product Owner 2026<br>As respostas deste workbook ficam apenas neste navegador. Para guardá-las, use “Imprimir ou salvar em PDF”.</footer>
<script>window.CERT_API="https://script.google.com/macros/s/AKfycbxgS71bItzQ2K0LBOzMYBa_4kh3P2l24PHuqjKQfSBZuaQXB_ZibHTftyWUZLuJnUbY/exec";</script><script src="prazo.js"></script><script src="app.js"></script><script src="cert.js?v=28dez"></script></body></html>'''


def banner_grav():
    if not any(ytid(GRAVACAO.get(n)) for n in GRAVACAO):
        return ""
    return (f'<a class="bgrav" href="gravacoes.html" style="background-image:url(img/pos_gravacoes.jpg)">{disc("circle-play","E5662C")}'
            f'<span><em>{ic("sparkles")} NOVO</em><small>AULAS GRAVADAS · YOUTUBE</small><b>As gravações dos quatro encontros</b>'
            f'<span>Reveja cada noite completa, com o simulado comentado</span></span>{ic("chevron-right")}</a>')


def mapa(atual=None):
    ps = ""
    for n, iso, dt, nome, sub, foto, cor, href in ENCONTROS:
        cls = "parada aqui" if atual == n else "parada"
        abre = "" if n == 1 else f' data-abre="{iso}"'
        st = "Você está aqui" if atual == n else ("Aberto" if n == 1 else "")
        play = f'<span class="play">{ic("circle-play")}</span>' if ytid(GRAVACAO.get(n)) else ""
        ps += f'''<a class="{cls}" href="{href}"{abre} style="--c:#{cor}"><span class="ft" style="background-image:url(img/{foto})">{play}</span>
<span class="n">ENCONTRO {n} · {dt}</span><b>{e(nome)}</b><span>{e(sub)}</span><span class="st">{st}</span></a>'''
    ps += f'''<a class="parada cert" href="index.html#certificado" style="--c:#C9A24D"><span class="ft">{ic("award")}<em>{ic("check")}</em></span>
<span class="n">ÚLTIMA ETAPA · 18/12</span><b>Meu certificado</b><span>Peça e emita aqui</span><span class="st">Liberado</span></a>'''
    return f'<div class="mapa"><div class="rota"></div><div class="paradas">{ps}</div></div>'


# ---------- index ----------
idx = f'''<section class="capa" style="background-image:url(img/capa.jpg)"><div class="in"><span class="tarja">WORKBOOK DIGITAL</span>
<h1>Scrum Master e <em>Product Owner 2026</em></h1>
<p>Quatro encontros, de 15 a 18 de dezembro, das 19h às 22h. Aqui ficam o caminho do curso, as atividades de cada noite e o espaço para registrar as suas respostas.</p></div></section>
<main>
<div class="sob" style="color:#B04A1C">O caminho do curso</div><h2>Quatro encontros, <em>um percurso</em></h2>
<p>Cada encontro abre na data da aula.</p>
{mapa()}
<section class="certif" id="certificado">
<div class="cert-txt"><span class="tarja-ouro">{ic("award")} A ÚLTIMA ETAPA DO PERCURSO</span>
<h2>Meu certificado <em>de participação</em></h2>
<p>Peça o seu certificado aqui. A equipe confere a presença ao vivo nos relatórios de participantes do Zoom e nos registros da Pionira (mínimo de 80% do curso) e libera a emissão neste mesmo lugar, com o seu nome, a assinatura de Gino Terentim e um código de verificação.</p>
<div class="cert-regra">{ic("triangle-alert")}<p><b>O certificado vale apenas para a participação ao vivo.</b> As gravações no YouTube servem para rever e estudar e não contam para a presença. Pedidos sem presença ao vivo comprovada são desconsiderados.</p></div>
<div class="cert-regra cert-prazo">{ic("calendar")}<p><b>Emissão somente depois de 31 de dezembro.</b> Os certificados são emitidos após o encerramento do prazo de solicitação, em 31/12/2026, e após a validação da presença pelo Zoom, em até 30 dias (até 30/01/2027). A consulta ao pedido continua disponível nesta página nesse período.</p></div>
<form id="certform" class="cform" autocomplete="on">
<label>Nome completo, como deve aparecer no certificado<input type="text" id="cnome" name="name" required minlength="5" placeholder="Ex.: Maria Fernanda Albuquerque"></label>
<label>E-mail usado na inscrição (Sympla e Pionira)<input type="email" id="cemail" name="email" required placeholder="seu@email.com"></label>
<label class="chk"><input type="checkbox" id="cdecl" required><span>Declaro que participei <b>ao vivo</b> dos encontros, com pelo menos 80% de presença, sem contar as gravações, e estou ciente de que a presença será conferida nos relatórios do Zoom e da Pionira antes da emissão.</span></label>
<div class="cbts"><button class="btn-cert" type="submit">{ic("award")} Pedir o meu certificado</button><button class="btn-cl2" type="button" id="cconsulta">Já pedi: consultar</button></div>
<div class="cmsg" id="cmsg" role="status"></div></form></div>
<div class="cert-prev" aria-hidden="true"><div class="folha"><div class="faixa"></div><img class="mk" src="img/logo-gt-mark.png" alt="">
<div class="ct">CERTIFICADO DE PARTICIPAÇÃO</div><div class="cn" id="cprev">Seu nome aqui</div>
<div class="cc">participou do curso <b>Scrum Master e Product Owner 2026</b>, preparatório para as certificações PSM I e PSPO I da Scrum.org, de 15 a 18 de dezembro de 2026, com carga horária de 12 horas.</div>
<div class="cass"><img src="img/assinatura-gt.png" alt=""><span>Gino Terentim</span></div><div class="selo-c">{ic("award")}</div></div></div>
</section>
<div class="sob" style="color:#B04A1C">Depois do curso</div><h2>Continue estudando <em>até a prova</em></h2>
{banner_grav()}<div class="hub2">
<a href="materiais.html" style="background-image:url(img/pos_materiais.jpg)">{disc("library","B04A1C")}<small>COMECE AQUI</small><b>Material complementar</b><span>Guias, slides e plano de estudo</span></a>
<a href="simulados.html" style="background-image:url(img/pos_simulados.jpg)">{disc("timer","4E6E8E")}<small>PRATIQUE</small><b>Simulados</b><span>PSM I, PSPO I, PSM-AI e PSPO-AI</span></a>
<a href="exercicios.html" style="background-image:url(img/pos_exercicios.jpg)">{disc("trending-down","5E7D52")}<small>FAÇA AS CONTAS</small><b>Burn-down e burn-up</b><span>Exercícios com gabarito</span></a>
<a href="glossario.html" style="background-image:url(img/pos_glossario.jpg)">{disc("book-a","7A4E6D")}<small>CONSULTE</small><b>Glossário da prova</b><span>Os termos que mais caem</span></a></div>
<div class="sob" style="color:#4A3F37">Como usar</div><h2>Quatro passos <em>simples</em></h2>
<div class="grid g4">
<div class="k">{disc("map","B04A1C")}<h3>Abra o encontro</h3><p>Clique na parada da noite, no mapa acima.</p></div>
<div class="k">{disc("pencil","B5781E")}<h3>Registre</h3><p>Escreva em <b>O Seu Registro</b>. Cada campo se salva sozinho.</p></div>
<div class="k">{disc("lock","2F6B6F")}<h3>Sem cadastro</h3><p>As respostas ficam apenas neste navegador. Só o pedido de certificado envia o seu nome e e-mail.</p></div>
<div class="k">{disc("printer","5E7D52")}<h3>Guarde</h3><p>Ao fim de cada encontro, use <b>Imprimir ou salvar em PDF</b>.</p></div>
</div></main>'''
(DOCS / "index.html").write_text(pagina("Scrum Master e Product Owner 2026 · Workbook", idx, "mapa", "mapa"), encoding="utf-8")


# ---------- encontro 1 ----------
def passos(lst):
    return '<ol class="passos">' + "".join(f"<li>{x}</li>" for x in lst) + "</ol>"


def ficha(com, mat, ent, tempo):
    return f'<div class="ficha"><div><b>COM QUEM</b>{com}</div><div><b>MATERIAL</b>{mat}</div><div><b>ENTREGA</b>{ent}</div><div><b>TEMPO</b><span style="color:#E5662C;font-weight:700">{tempo}</span></div></div>'


def campo(k, rot, dica, linhas=3):
    return f'<div><label class="c" for="{k}">{rot}</label><textarea id="{k}" data-campo="e1.{k}" rows="{linhas}" placeholder="{e(dica)}"></textarea></div>'


BLOCOS = [
    ("01", "Tipos de problema", "mountain-snow", "2F6B6F", "Três tipos de problema, três abordagens", [
        ("Conhecido · passado", "“Alguém já fez isso, e funcionou?” Abordagem preditiva. Exemplo: a 12ª agência no padrão das onze anteriores."),
        ("Conhecível · presente", "“Sei o que resolver, mas preciso descobrir como?” Abordagem ágil. Exemplo: crédito por assinatura para um público novo."),
        ("Incognoscível · futuro", "“Eu nem consigo formular o problema?” Sinais fracos e foresight. Exemplo: agentes de IA comprando pelo cliente.")],
     "Um mesmo projeto tem partes de tipos diferentes, como as células de uma colmeia: cada parte pede a sua abordagem."),
    ("02", "PDCA e DCAP", "refresh-cw", "B5781E", "Dois ciclos, duas formas de pensar", [
        ("PDCA", "O plano orienta a execução. Herdeiro do racionalismo de Descartes (1637): primeiro o raciocínio, depois a ação."),
        ("DCAP", "A execução orienta o plano. Herdeiro do empirismo de Locke: o conhecimento nasce da experiência."),
        ("Errar cedo custa pouco", "Quanto mais tarde se descobre o erro, mais caro corrigi-lo. Ciclos curtos antecipam a descoberta.")],
     "No conhecível, o DCAP percorre o caminho em trechos curtos; no conhecido, o PDCA percorre o caminho inteiro com segurança."),
    ("03", "As raízes", "factory", "4E6E8E", "Da linha reta ao círculo", [
        ("Shewhart, 1939", "Especificar, produzir e inspecionar deixam de ser uma linha reta e passam a ser um círculo."),
        ("Deming e o Japão", "A roda de Deming (1950) é reescrita como PDCA pelos executivos japoneses (1951); em 1993, Deming propõe o PDSA."),
        ("Toyota", "Kaizen, andon e kanban levam o ciclo ao chão de fábrica: melhoria contínua, transparência e fluxo puxado.")],
     "Royce, em 1970, já recomendava ciclos: a cascata pura é uma leitura simplificada do artigo dele."),
    ("04", "O artigo de 1986", "users-round", "7A4E6D", "Do revezamento ao rúgbi", [
        ("Tipo A · revezamento", "Fases em sequência, cada área passa o bastão à seguinte (NASA)."),
        ("Tipo B · sobreposição", "As fases se sobrepõem nas bordas (Fuji-Xerox)."),
        ("Tipo C · rúgbi", "A equipe avança junta, do começo ao fim (Honda e Canon).")],
     "Seis características: instabilidade embutida, equipes auto-organizadas, fases sobrepostas, multiaprendizado, controle sutil e transferência do aprendizado (Takeuchi e Nonaka, Harvard Business Review, 1986)."),
    ("05", "O nascimento do Scrum", "milestone", "5E7D52", "Do artigo ao framework", [
        ("1986 e 1993", "O artigo de Takeuchi e Nonaka; o primeiro Scrum, com Jeff Sutherland, na Easel Corporation."),
        ("1995 e 2001", "Schwaber e Sutherland apresentam o Scrum na OOPSLA; 17 pessoas assinam o Manifesto Ágil em Snowbird."),
        ("2010 e 2020", "A primeira versão do Scrum Guide; a versão atual, mais curta e menos prescritiva, base das provas PSM e PSPO.")],
     "A herança: a meta desafiadora corresponde ao Product Goal; a equipe auto-organizada, o Scrum Team; o multiaprendizado, a Sprint Review e a Sprint Retrospective."),
]

TIPOS = D["TIPOS"]


def blocos_html():
    out = ""
    for num, nome, icn, cor, tit, cards, nota in BLOCOS:
        cs = "".join(f'<div class="k conc" style="--c:#{cor}"><b>{e(a)}</b><p style="margin:6px 0 0">{e(b)}</p></div>' for a, b in cards)
        out += f'''<div class="sob" style="color:#{cor}">{num} · {e(nome.upper())}</div>
<div style="display:flex;gap:14px;align-items:center">{disc(icn, cor)}<h2 style="margin:0">{e(tit)}</h2></div>
<div class="grid g3" style="margin-top:14px">{cs}</div><p style="color:#5A5045">{e(nota)}</p>'''
    return out


def casos_html():
    it = ""
    for i, (_, _, _, txt, certo, rot, pts) in enumerate(D["CASOS"], 1):
        ops = "".join(f'<label><input type="radio" name="caso{i}" value="{j}" data-campo="e1.caso{i}">{j + 1} · {e(t[1])}</label>' for j, t in enumerate(TIPOS))
        it += f'''<div class="caso" data-certo="{certo}" data-rot="{e(rot)}" data-expl="{e(" ".join(pts))}"><p><b>Caso {i}.</b> {e(txt)}</p><div class="opcoes">{ops}</div><p class="res" style="margin-top:8px"></p></div>'''
    return it


def mitos_html():
    it = ""
    for i, m in enumerate(D["MF"][:2], 1):
        frase, resp, pts, fonte = m[2], m[3], [x[1] for x in m[4]], m[5]
        val = "M" if resp == "MITO" else "F"
        ops = f'<label><input type="radio" name="mf{i}" value="M" data-campo="e1.mf{i}">Mito</label><label><input type="radio" name="mf{i}" value="F" data-campo="e1.mf{i}">Fato</label>'
        it += f'<div class="caso" data-certo="{val}" data-rot="{resp.capitalize()}" data-expl="{e(" ".join(pts) + " " + fonte)}"><p><b>Afirmação {i}.</b> {e(frase)}</p><div class="opcoes">{ops}</div><p class="res" style="margin-top:8px"></p></div>'
    return it


slides_card = (f'<a class="mat" href="materiais/{SLIDES[1]}" download>{disc("download", "B04A1C")}<div><small>SLIDES DO ENCONTRO 1 · PDF</small><b>Baixar os slides</b><br><span class="salvo">O arquivo completo do encontro, para consulta e estudo</span></div></a>'
               if SLIDES[1] else
               f'<div class="mat tr">{disc("presentation", "A2988C")}<div><small>SLIDES DO ENCONTRO 1 · PDF</small><b>Disponíveis ao fim do encontro</b><br><span class="salvo">O arquivo entra aqui depois das 22h de 15/12</span></div></div>')

e1 = f'''<section class="capa" style="background-image:url(img/capa.jpg)"><div class="in"><span class="tarja">ENCONTRO 1 · 15/12 · 19H ÀS 22H</span>
<h1>A origem <em>do ágil</em></h1><p>Dos tipos de problema ao nascimento do Scrum: Shewhart, Deming, a Toyota, o artigo de 1986 e o framework que é a base das provas PSM e PSPO.</p></div></section>
<main>
{video_bloco(1, "B04A1C")}<div class="sob" style="color:#B04A1C">Materiais do encontro</div>
<div class="grid g2">{slides_card}
<div class="k" style="display:flex;gap:16px;align-items:center">{disc("chart-column", "E5662C")}<div><small style="font-size:12.5px;font-weight:700;letter-spacing:.14em;color:#8D8377">PULSO · DUAS PERGUNTAS À COMUNIDADE</small><br>
<a href="{PULSO}uw35r3" target="_blank" rel="noopener"><b>Retrato da comunidade</b></a> · <a href="{PULSO}9tgrem" target="_blank" rel="noopener"><b>O plano diante da realidade</b></a></div></div></div>

<div class="sob" style="color:#4A3F37">Objetivos</div><h2>Ao término deste encontro, <em>você será capaz de:</em></h2>
<div class="k obj"><ol>
<li><b>Classificar</b> um problema como conhecido, conhecível ou incognoscível.</li>
<li><b>Comparar</b> os ciclos PDCA e DCAP e escolher o adequado a cada tipo de problema.</li>
<li><b>Relacionar</b> Shewhart, Deming, a Toyota e o artigo de 1986 ao nascimento do Scrum.</li></ol></div>

<div class="sob" style="color:#4A3F37">Onde estamos no caminho</div>{mapa(1)}

<div class="barra"><button class="btn" id="exportar">{ic("download")} Exportar as minhas respostas</button><button class="btn l" id="imprimir">{ic("printer")} Imprimir ou salvar em PDF</button><span class="salvo"></span></div>

<div class="sob" style="color:#B04A1C">Parte 1 · Aula gravada · 19h às 20h30</div><h2>Os conceitos <em>da noite</em></h2>
{blocos_html()}

<div class="sob" style="color:#4E6E8E">Para ler com calma</div><h2>As raízes <em>do PDCA</em></h2>
<p>Shewhart, Deming e a Toyota explicam de onde vem o ciclo que o Scrum herdou. Este conteúdo não entrou na aula ao vivo e fica aqui para a sua leitura.</p>
<div class="grid g3">
<div class="k">{disc("refresh-cw", "4E6E8E")}<h3>Shewhart, 1939: da linha reta ao círculo</h3>
<p>Walter Shewhart, físico e estatístico da Western Electric e dos Laboratórios Bell, é considerado o pai do controle estatístico de processo. Em 1924, um memorando de uma página trouxe o gráfico de controle: a qualidade deixou de ser a inspeção do produto pronto e passou a ser cuidada no processo.</p>
<p>No livro <i>Statistical Method from the Viewpoint of Quality Control</i> (1939), editado por W. Edwards Deming, especificar, produzir e inspecionar deixam de formar uma linha reta e passam a formar um círculo: a inspeção alimenta a próxima especificação.</p>
<p><small>Fonte: Shewhart, <i>Statistical Method from the Viewpoint of Quality Control</i>, 1939.</small></p></div>
<div class="k">{disc("rotate-ccw", "B04A1C")}<h3>Da roda de Deming ao PDSA</h3>
<p><b>1950:</b> Deming ministra no Japão um curso de oito dias para a JUSE e apresenta uma roda: projetar, produzir, vender e pesquisar. Em 1951, a JUSE cria o Prêmio Deming.</p>
<p><b>1951:</b> executivos japoneses reescrevem a roda como PDCA (planejar, fazer, checar, agir), sem autoria reivindicada, segundo Masaaki Imai.</p>
<p><b>1986:</b> <i>Out of the Crisis</i> leva a roda ao Ocidente. Deming preferia chamá-la de ciclo de Shewhart.</p>
<p><b>1993:</b> em <i>The New Economics</i>, Deming propõe o PDSA: estudar no lugar de checar. Checar confere se o resultado saiu como planejado; estudar pergunta o que o resultado ensina.</p>
<p><small>Fonte: Moen e Norman, “Circling Back”, <i>Quality Progress</i>, 2010; Deming, <i>The New Economics</i>, 1993.</small></p></div>
<div class="k">{disc("factory", "B5781E")}<h3>O Sistema Toyota de Produção</h3>
<p>Sem capital nem escala para copiar as fábricas americanas do pós-guerra, a Toyota precisou inventar outra forma de produzir. Taiichi Ohno organizou o sistema e o descreveu em livro publicado no Japão em 1978.</p>
<p><b>Andon:</b> qualquer operador pode parar a linha ao perceber um problema, que fica visível na hora. <b>Kaizen:</b> melhoria contínua em pequenos passos, feita por quem faz o trabalho. <b>Kanban:</b> o processo seguinte sinaliza o que produzir.</p>
<p>No Scrum, o andon inspira a transparência, e o kaizen inspira a Sprint Retrospective.</p>
<p><small>Fonte: Ohno, <i>Toyota Production System: Beyond Large-Scale Production</i>, Productivity Press, 1988.</small></p></div>
</div>

<div class="sob" style="color:#B04A1C">Parte 2 · Ao vivo · 20h45 às 22h</div><h2>A prática, <em>com a comunidade</em></h2>

<div class="ativ"><div class="cab">{disc("circle-help", "B04A1C")}<h3 style="margin:0">Que Problema É Este</h3><span class="relog">17 min</span></div>
<p>Cinco casos, em cachoeira no chat. Para cada um: que tipo de problema é este?</p>
{passos(["<b>Ouça o caso e pense:</b> que tipo de problema é este?", "<b>Digite o número no chat, sem apertar Enter</b>, e segure a resposta até o sinal.", "<b>No sinal “já”, todos apertam Enter juntos.</b> No YouTube, digite assim que ouvir o sinal: o chat tem atraso.", "<b>Confira a resposta</b> no slide seguinte e, se quiser, marque aqui."])}
{ficha("Todos, no chat", "Chat do Zoom ou do YouTube", "Um número por caso", "17 min")}
<div class="reg" id="g-casos"><h4>O SEU REGISTRO</h4>{casos_html()}<div class="barra"><button class="btn" data-conferir="g-casos">{ic("check")} Conferir as respostas</button></div></div></div>

<div class="ativ"><div class="cab">{disc("utensils", "B5781E")}<h3 style="margin:0">Os Irmãos McDonald</h3><span class="relog">5 min</span></div>
<p>Lembre a cena do filme <i>Fome de Poder</i>: a quadra de tênis, a cozinha desenhada a giz no chão e a equipe simulando os pedidos.</p>
{passos(["<i>2 min</i> · Escrevam em <b>O Problema dos Irmãos McDonald</b> que problema eles queriam resolver. Pensem no cliente, no tempo de espera e no que não funcionava no restaurante.", "<i>2 min</i> · Marquem em <b>A Abordagem</b> PDCA ou DCAP e expliquem em <b>Por Que</b>. O que, na cena, mostra a abordagem que eles usaram?", "<i>1 min</i> · Compartilhem no chat uma linha: PDCA ou DCAP, e o motivo. Mostrem só o que quiserem mostrar."])}
{ficha("Individualmente", "Este workbook", "<b>A Abordagem</b> e o <b>Por Que</b>, e uma linha no chat", "5 min")}
<div class="reg"><h4>O SEU REGISTRO</h4>
{campo("mc_problema", "O Problema dos Irmãos McDonald", "Que problema eles queriam resolver?", 3)}
<label class="c">A Abordagem</label><div class="opcoes"><label><input type="radio" name="mc_abordagem" value="PDCA" data-campo="e1.mc_abordagem">PDCA · o plano orienta a execução</label><label><input type="radio" name="mc_abordagem" value="DCAP" data-campo="e1.mc_abordagem">DCAP · a execução orienta o plano</label></div>
{campo("mc_porque", "Por Que", "O que, na cena, mostra a abordagem que eles usaram", 3)}</div></div>

<div class="ativ"><div class="cab">{disc("pencil", "B5781E")}<h3 style="margin:0">O Seu Projeto em Ciclos</h3><span class="relog">15 min</span></div>
<p>Pense no seu projeto principal: que partes dele já são conhecidas, e que partes só se descobrem fazendo?</p>
<div class="exemplo"><b>Exemplo, apenas ilustrativo · Seguradora Orvalen, empresa fictícia</b>
<div class="grid g2" style="gap:6px 22px;margin-top:8px"><div><b>O Meu Projeto:</b> novo canal digital para o segurado comunicar sinistros.</div><div><b>Revezamento ou Rúgbi:</b> revezamento; o jurídico só analisa depois que a tecnologia termina.</div>
<div><b>Partes Conhecidas:</b> integração com o sistema de apólices; hospedagem na nuvem padrão.</div><div><b>Partes Conhecíveis:</b> que documentos o segurado consegue enviar pelo celular; que mensagens reduzem o abandono.</div></div>
<div style="margin-top:8px"><b>O Próximo Ciclo</b><br>D · Fazer: envio de fotos liberado para 100 segurados de automóvel<br>C · Checar: tempo até o sinistro completo e taxa de abandono<br>A · Agir: ajustar as instruções da tela<br>P · Planejar: ampliar para 1.000 segurados</div></div>
<p><b>O que o próximo ciclo precisa ter:</b> cabe em uma ou duas semanas; testa uma hipótese só; tem algo observável e mensurável; fica numa parte conhecível.</p>
{passos(["<i>3 min</i> · Escrevam em <b>O Meu Projeto</b> o seu projeto principal, em uma frase. Sigiloso? Use um nome genérico. Sem projeto agora? Use um que conheça de perto.", "<i>4 min</i> · Separem em <b>Partes Conhecidas</b> e <b>Partes Conhecíveis</b>. Conhecida: já foi feita antes. Conhecível: só se descobre fazendo.", "<i>2 min</i> · Marquem em <b>Revezamento ou Rúgbi</b> como o trabalho anda hoje. Revezamento: passa de área em área. Rúgbi: todos avançam juntos.", "<i>4 min</i> · Desenhem em <b>O Próximo Ciclo</b> um DCAP para uma parte conhecível. Fazer, checar, agir e planejar, com os critérios acima.", "<i>2 min</i> · Compartilhem no chat uma linha: a parte conhecível e o próximo teste. Mostrem só o que quiserem mostrar."])}
{ficha("Individualmente", "Este workbook", "<b>O Próximo Ciclo</b> preenchido e uma linha no chat", "15 min")}
<div class="reg"><h4>O SEU REGISTRO</h4>
{campo("projeto", "O Meu Projeto", "Em uma frase: o projeto e o resultado esperado", 2)}
<div class="grid g2">{campo("conhecidas", "Partes Conhecidas", "Já foram feitas antes e funcionaram")}{campo("conheciveis", "Partes Conhecíveis", "Só se descobrem fazendo")}</div>
<label class="c">Revezamento ou Rúgbi</label><div class="opcoes"><label><input type="radio" name="rr" value="Revezamento" data-campo="e1.rr">Revezamento</label><label><input type="radio" name="rr" value="Sobreposição" data-campo="e1.rr">Sobreposição nas bordas</label><label><input type="radio" name="rr" value="Rúgbi" data-campo="e1.rr">Rúgbi</label></div>
{campo("rr_porque", "Por que", "Como o trabalho anda hoje entre as áreas", 2)}
<label class="c">O Próximo Ciclo</label>
<div class="grid g2">{campo("d", "D · Fazer", "O que será feito, com quem e em que escala", 2)}{campo("c", "C · Checar", "O que será observado e medido", 2)}{campo("a", "A · Agir", "O que ajustar com o que se aprendeu", 2)}{campo("p", "P · Planejar", "O próximo passo, a partir do resultado", 2)}</div></div>
<details><summary>Os pontos que não podem faltar</summary><p>O ciclo fica numa parte conhecível, porque o conhecido não precisa de experimento e o incognoscível ainda não tem um problema formulado. O fazer é pequeno o bastante para caber em uma ou duas semanas; o checar tem um número ou um comportamento observável; o planejar nasce do que o checar mostrou.</p></details></div>

<div class="ativ"><div class="cab">{disc("lightbulb", "4E6E8E")}<h3 style="margin:0">Mito ou Fato</h3><span class="relog">4 min</span></div>
<p>Duas afirmações sobre a origem do ágil. Digite M ou F no chat e envie no sinal; depois, registre e confira aqui.</p>
<div class="reg" id="g-mitos"><h4>O SEU REGISTRO</h4>{mitos_html()}<div class="barra"><button class="btn" data-conferir="g-mitos">{ic("check")} Conferir as respostas</button></div></div></div>

<div class="ativ"><div class="cab">{disc("calendar", "5E7D52")}<h3 style="margin:0">Até o Próximo Encontro</h3></div>
<p>Amanhã, 16/12, das 19h às 22h: <b>o framework Cynefin</b>. Até lá, observe o seu trabalho com as lentes desta noite.</p>
<div class="reg"><h4>O SEU REGISTRO</h4>
{campo("decisao", "Uma Decisão para Amanhã", "Em que decisão de amanhã vou separar o conhecido do conhecível?", 2)}
{campo("pergunta", "A Minha Pergunta para o Encontro 2", "Uma dúvida que ficou desta noite", 2)}</div></div>
<div class="barra"><button class="btn" onclick="document.getElementById('exportar').click()">{ic("download")} Exportar as minhas respostas</button><button class="btn l" onclick="window.print()">{ic("printer")} Imprimir ou salvar em PDF</button></div>
</main>'''
(DOCS / "e1.html").write_text(pagina("Encontro 1 · A origem do ágil · Scrum Master e Product Owner 2026", e1, "encontro1", "e1"), encoding="utf-8")

exec(open(RAIZ / "e2.py", encoding="utf-8").read())
exec(open(RAIZ / "e3.py", encoding="utf-8").read())
exec(open(RAIZ / "e4.py", encoding="utf-8").read())
exec(open(RAIZ / "ia.py", encoding="utf-8").read())
exec(open(RAIZ / "pos.py", encoding="utf-8").read())
exec(open(RAIZ / "grav.py", encoding="utf-8").read())
exec(open(RAIZ / "sim_pagina.py", encoding="utf-8").read())
exec(open(RAIZ / "cert_pagina.py", encoding="utf-8").read())

for n, iso, dt, nome, sub, foto, cor, href in ENCONTROS[4:]:
    c = f'''<section class="capa" style="background-image:url(img/{foto})"><div class="in"><span class="tarja">ENCONTRO {n} · {dt} · 19H ÀS 22H</span>
<h1>{e(nome)}</h1><p>Esta página abre em {dt}, no início do encontro.</p></div></section><main>{mapa(n)}</main>'''
    (DOCS / href).write_text(pagina(f"Encontro {n} · Scrum Master e Product Owner 2026", c, f"encontro{n}", ""), encoding="utf-8")
print("ok")
