# Aulas gravadas: os quatro encontros no YouTube (executado dentro de build.py, depois de pos.py).

def card_grav(n, iso, dt, nome, sub, foto, cor, href):
    url = GRAVACAO.get(n)
    vid = ytid(url)
    pdf = SLIDES.get(n)
    if vid:
        tela = (f'<div class="vid-fr"><iframe loading="lazy" src="https://www.youtube-nocookie.com/embed/{vid}?rel=0" title="Gravação do Encontro {n}" '
                'allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" '
                'referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></div>')
        yt = f'<a class="btn-yt" href="{e(url)}" target="_blank" rel="noopener">{ic("circle-play")} Abrir no YouTube</a>'
    else:
        tela = f'<div class="vid-fr vazio" style="background-image:url(img/{foto})"><span>{ic("clock")} Em publicação</span></div>'
        yt = ""
    extra = ""
    if n == 3:
        extra = '<p class="salvo" style="margin:8px 0 0">Na página do Encontro 3, o índice por assunto leva ao minuto exato de cada tema da gravação.</p>'
    sl = (f'<a class="btn-cl" href="materiais/{pdf}" download>{ic("download")} Slides em PDF</a>' if pdf else "")
    return f'''<article class="gcard" id="e{n}" style="--c:#{cor}">{tela}
<div class="gtx"><small>ENCONTRO {n} · {dt}/2026</small><h3>{e(nome)}</h3><p>{e(sub)}</p>{extra}
<div class="gbts">{yt}<a class="btn-cl" href="{href}">{ic("map")} Página do encontro</a>{sl}</div></div></article>'''


GRAV_CSS = """
<style>
.gintro{display:flex;gap:18px;align-items:center;justify-content:space-between;flex-wrap:wrap;margin:6px 0 22px}
.gintro p{margin:0;max-width:640px;color:#5A5045}
.glist{display:grid;grid-template-columns:repeat(2,1fr);gap:22px}
.gcard{background:#fff;border:1px solid var(--borda);border-top:6px solid var(--c);border-radius:18px;overflow:hidden;box-shadow:0 10px 24px rgba(42,33,28,.08)}
.gcard .vid-fr{border-radius:0}
.gtx{padding:18px 22px 22px}.gtx small{font-size:12px;font-weight:700;letter-spacing:.16em;color:var(--c)}
.gtx h3{margin:4px 0 4px;font-size:21px}.gtx p{margin:0;color:#5A5045}
.gbts{display:flex;flex-wrap:wrap;gap:10px;margin-top:14px}
.btn-cl{display:inline-flex;align-items:center;gap:8px;border:1.5px solid var(--borda);border-radius:999px;padding:8px 16px;font-weight:600;font-size:14.5px;color:#2A211C;text-decoration:none;background:#fff}
.btn-cl:hover{border-color:var(--lar);color:var(--lar)}
.vid-fr.vazio{background:#1B1512 center/cover;display:flex;align-items:center;justify-content:center}
.vid-fr.vazio span{background:rgba(27,21,18,.8);color:#FBEEE5;border-radius:999px;padding:8px 16px;font-weight:600;display:inline-flex;gap:8px;align-items:center}
.aviso-g{display:flex;gap:14px;align-items:center;background:#fff;border:1px solid var(--borda);border-left:6px solid var(--ouro);border-radius:14px;padding:14px 18px;margin-top:26px}
@media(max-width:820px){.glist{grid-template-columns:1fr}}
</style>"""

pl = (f'<a class="btn-yt" href="{e(PLAYLIST)}" target="_blank" rel="noopener">{ic("list-video")} Playlist completa no YouTube</a>' if PLAYLIST else "")
gr = capa("pos_gravacoes.jpg", "DEPOIS DO CURSO · AULAS GRAVADAS", "Os quatro encontros,", "para rever",
          "Cada noite completa, do primeiro conceito ao simulado comentado, para estudar no seu ritmo até a prova.")
gr += f'''<main>
<div class="sob" style="color:#E5662C">Aulas gravadas</div><h2>Reveja cada encontro <em>no seu ritmo</em></h2>
<div class="gintro"><p>Assista aqui mesmo ou abra no YouTube para acelerar a velocidade e usar as legendas automáticas. Os slides de cada noite, com o relatório e o gabarito do simulado, estão ao lado de cada vídeo.</p>{pl}</div>
<div class="glist">{"".join(card_grav(*x) for x in ENCONTROS)}</div>
<div class="aviso-g">{disc("award","B5781E")}<p style="margin:0">As gravações servem para rever e estudar. Elas não contam para o certificado de participação, que é emitido apenas para a presença ao vivo, com o mínimo de 80% do curso, conferida nos relatórios do Zoom e da Pionira.</p></div>
</main>'''
(DOCS / "gravacoes.html").write_text(pagina("Aulas gravadas · Scrum Master e Product Owner 2026", POS_CSS + GRAV_CSS + gr, "gravacoes", "gravacoes"), encoding="utf-8")
