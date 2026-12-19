# Gráficos SVG dos exercícios de burn-down e burn-up, no padrão da casa: rótulos em todos os eixos, mesmo estilo.
TINTA, FRACO, GRADE, LAR, VERDE, BORDO, AZUL = "#2A211C", "#7A6E62", "#E6DED3", "#E5662C", "#5E7D52", "#8E2C3A", "#4E6E8E"
FONTE = "font-family:Poppins,system-ui,sans-serif"


def _eixos(W, H, m, xs, ymax, ypasso, rotx, roty, xlab):
    l, t, r, b = m
    pw, ph = W - l - r, H - t - b
    X = lambda v: l + (v - xs[0]) / (xs[-1] - xs[0]) * pw
    Y = lambda v: t + ph - v / ymax * ph
    s = ""
    for v in range(0, ymax + 1, ypasso):
        s += f'<line x1="{l}" y1="{Y(v):.1f}" x2="{W-r}" y2="{Y(v):.1f}" stroke="{GRADE}" stroke-width="1"/>'
        s += f'<text x="{l-10}" y="{Y(v)+5:.1f}" text-anchor="end" font-size="14" fill="{FRACO}" style="{FONTE}">{v}</text>'
    for v in xs:
        s += f'<text x="{X(v):.1f}" y="{t+ph+24}" text-anchor="middle" font-size="14" fill="{FRACO}" style="{FONTE}">{xlab(v)}</text>'
    s += f'<line x1="{l}" y1="{t+ph}" x2="{W-r}" y2="{t+ph}" stroke="{TINTA}" stroke-width="1.6"/>'
    s += f'<line x1="{l}" y1="{t}" x2="{l}" y2="{t+ph}" stroke="{TINTA}" stroke-width="1.6"/>'
    s += f'<text x="{l+pw/2:.1f}" y="{H-8}" text-anchor="middle" font-size="15" font-weight="700" fill="{TINTA}" style="{FONTE}">{rotx}</text>'
    s += f'<text transform="translate(22,{t+ph/2:.1f}) rotate(-90)" text-anchor="middle" font-size="15" font-weight="700" fill="{TINTA}" style="{FONTE}">{roty}</text>'
    return s, X, Y


def _linha(pts, X, Y, cor, larg=3, traco=""):
    d = " ".join(f"{'M' if i == 0 else 'L'}{X(x):.1f},{Y(y):.1f}" for i, (x, y) in enumerate(pts))
    return f'<path d="{d}" fill="none" stroke="{cor}" stroke-width="{larg}" stroke-linejoin="round" stroke-linecap="round"{f" stroke-dasharray={chr(34)}{traco}{chr(34)}" if traco else ""}/>'


def _pontos(pts, X, Y, cor):
    return "".join(f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="5" fill="#fff" stroke="{cor}" stroke-width="2.6"/>' for x, y in pts)


def _legenda(itens, x, y):
    s = ""
    for i, (cor, txt, traco) in enumerate(itens):
        yy = y + i * 22
        s += f'<line x1="{x}" y1="{yy}" x2="{x+30}" y2="{yy}" stroke="{cor}" stroke-width="3"{f" stroke-dasharray={chr(34)}{traco}{chr(34)}" if traco else ""}/>'
        s += f'<text x="{x+38}" y="{yy+5}" font-size="14" fill="{TINTA}" style="{FONTE}">{txt}</text>'
    return s


def burndown(total, dias, real, titulo, W=720, H=380):
    m = (78, 20, 24, 58)
    xs = list(range(0, dias + 1))
    passo = 10 if total <= 120 else 20
    ymax = ((total + passo - 1) // passo) * passo
    s, X, Y = _eixos(W, H, m, xs, ymax, passo, "Dias do Sprint", "Pontos restantes", lambda v: str(v))
    s += _linha([(0, total), (dias, 0)], X, Y, FRACO, 2.4, "7 6")
    s += _linha(real, X, Y, LAR, 3.4) + _pontos(real, X, Y, LAR)
    s += _legenda([(FRACO, "Linha ideal", "7 6"), (LAR, "Trabalho restante real", "")], W - 250, 34)
    return f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{titulo}" style="width:100%;height:auto;display:block">{s}</svg>'


def burnup(escopo, feito, ultimo, titulo, ymax=None, rotx="Dias do Sprint", W=720, H=380, xlab=None):
    m = (78, 20, 24, 58)
    xs = list(range(0, ultimo + 1))
    top = max(max(y for _, y in escopo), max(y for _, y in feito))
    passo = 20 if top <= 160 else 50
    ymax = ymax or ((top + passo) // passo) * passo
    s, X, Y = _eixos(W, H, m, xs, ymax, passo, rotx, "Pontos", xlab or (lambda v: str(v)))
    s += _linha(escopo, X, Y, BORDO, 3) + _linha(feito, X, Y, VERDE, 3.4) + _pontos(feito, X, Y, VERDE)
    s += _legenda([(BORDO, "Escopo total", ""), (VERDE, "Trabalho concluído", "")], 84, 34)
    return f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{titulo}" style="width:100%;height:auto;display:block">{s}</svg>'
