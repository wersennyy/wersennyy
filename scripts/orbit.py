"""Dark profile artwork: a ring of ellipses with a twisting cross section."""

from math import cos, pi


def gradient(name, colors, direction='x2="0" y2="1"'):
    stops = "".join(
        f'<stop offset="{i / (len(colors) - 1):.2f}" stop-color="#{c}"/>' for i, c in enumerate(colors)
    )
    return f'<linearGradient id="{name}" {direction}>{stops}</linearGradient>'


def orbit():
    glow = """<radialGradient id="glow">
    <stop stop-color="#122951"/><stop offset="1" stop-color="#090c12" stop-opacity="0"/>
    </radialGradient>"""
    ink = gradient("wire", ["234685", "779edf", "315991", "122343"], 'x1="0" y1="0" x2=".95" y2=".7"')
    dots = '<pattern id="dots" width="30" height="30" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.25" fill="#243044"/></pattern>'
    body = f"<defs>{glow}{ink}{dots}</defs>"
    body += '<ellipse cx="903" cy="188" rx="482" ry="396" fill="url(#glow)"/>'
    body += '<rect x="614" width="590" height="375" fill="url(#dots)"/>'
    body += '<g transform="translate(902 194) rotate(-23) scale(.97 .69)" fill="none" stroke="url(#wire)" stroke-width="1.6">\n'
    for i in range(156):
        theta = 2 * pi * i / 156
        angle = 360 * i / 156
        r = 147 + 17 * cos(theta * 3)
        body += (
            f'<ellipse rx="87" ry="43" transform="rotate({angle:.2f}) translate({r:.2f} 0) '
            f'rotate({angle * 1.5 + 35:.2f})"/>\n'
        )
    body += "</g>"
    return body


def footer():
    ink = gradient("wave", ["0d1117", "203968", "4672b1", "203968", "0d1117"], 'x2="1" y2="0"')
    body = f'<defs>{ink}</defs><g fill="none" stroke="url(#wave)" stroke-width="1" opacity=".7">\n'
    for i in range(19):
        body += (
            f'<path d="M0 50 C240 {154 - i * 7} 352 {-94 + i * 11} 600 50 S960 {i * 7 - 54} 1200 50"/>\n'
        )
    return body + "</g>"
