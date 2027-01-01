"""Orbital artwork and custom lettering for the dark profile header."""


def gradient(name, colors, direction='x2="0" y2="1"'):
    stops = "".join(
        f'<stop offset="{i / (len(colors) - 1):.2f}" stop-color="#{c}"/>' for i, c in enumerate(colors)
    )
    return f'<linearGradient id="{name}" {direction}>{stops}</linearGradient>'


# Geometric lowercase lettering. Each glyph has the same 44-unit x-height.
GLYPHS = {
    "w": (
        63,
        "M0 0H11V26C11 37 26 37 26 26V0H37V26C37 37 52 37 52 26V0H63V26C63 44 43 51 31.5 39C20 51 0 44 0 26Z",
    ),
    "e": (
        45,
        "M44 26H11C13 37 27 40 34 31L43 35C39 42 32 45 23 45C9 45 0 36 0 22C0 9 10-1 23-1C38-1 47 11 44 26ZM11 18H34C32 5 14 5 11 18Z",
    ),
    "r": (28, "M0 44V20Q0 0 21 0H28V10H22Q11 10 11 21V44Z"),
    "s": (
        40,
        "M39 12L29 14C28 10 25 8 19 8C15 8 12 9 12 12C12 15 14 16 24 18C36 20 40 24 40 31C40 40 32 45 20 45C9 45 2 41 0 32L10 30C11 34 15 36 21 36C26 36 29 35 29 32C29 29 26 28 17 26C6 24 1 21 1 13C1 4 9-1 20-1C31-1 37 4 39 12Z",
    ),
    "n": (43, "M0 44V20C0 7 9-1 21.5-1C34-1 43 7 43 20V44H32V20C32 6 11 6 11 20V44Z"),
    "y": (
        43,
        "M0 0H11V23C11 37 32 37 32 23V0H43V39C43 54 35 62 19 62H6V52H19Q32 52 32 41V39C21 48 0 43 0 23Z",
    ),
}


def wordmark(cx, y, scale):
    name = "wersennyy"
    gap = 4
    width = sum(GLYPHS[ch][0] for ch in name) + gap * (len(name) - 1)
    body = f'<g aria-label="{name}" transform="translate({cx} {y}) scale({scale}) skewX(-10) translate({4 - width / 2} 0)" fill="url(#ink)" fill-rule="evenodd">\n'
    x = 0
    for ch in name:
        advance, path = GLYPHS[ch]
        body += f'<path transform="translate({x} 0)" d="{path}"/>\n'
        x += advance + gap
    return body + "</g>"


def orb(x, y, radius, rotation):
    return (
        f'<g transform="translate({x} {y}) rotate({rotation})">'
        f'<circle r="{radius * 1.72:.2f}" fill="url(#aura)"/>'
        f'<circle r="{radius}" fill="url(#rim)"/>'
        f'<circle r="{radius - min(1.25, radius * 0.035):.2f}" fill="url(#sphere)"/>'
        "</g>\n"
    )


def orbit(width, height, scale, offset=0):
    body = """<defs>
<linearGradient id="ink" x1="0" x2=".15" y1="0" y2="1">
 <stop stop-color="#f2f6ff"/><stop offset=".62" stop-color="#d8e3f7"/><stop offset="1" stop-color="#8ba9d6"/>
</linearGradient>
<radialGradient id="sphere" cx=".35" cy=".72" r=".766">
 <stop stop-color="#05070c"/><stop offset=".42" stop-color="#080c14"/>
 <stop offset=".67" stop-color="#0e1b31"/><stop offset=".85" stop-color="#1b365e"/>
 <stop offset=".955" stop-color="#416daf"/><stop offset="1" stop-color="#81a6dd"/>
</radialGradient>
<linearGradient id="rim" x1="0" y1=".85" x2="1" y2=".15">
 <stop stop-color="#131a27"/><stop offset=".6" stop-color="#2a466e"/>
 <stop offset=".9" stop-color="#6a9de7"/><stop offset="1" stop-color="#d6e5ff"/>
</linearGradient>
<radialGradient id="aura">
 <stop stop-color="#3668b6" stop-opacity=".55"/>
 <stop offset=".52" stop-color="#2c5dad" stop-opacity=".26"/>
 <stop offset="1" stop-color="#1e4c92" stop-opacity="0"/>
</radialGradient>
<linearGradient id="ring" x2="1" y2="1">
 <stop stop-color="#658ec7"/><stop offset=".55" stop-color="#233a63"/><stop offset="1" stop-color="#668ac5"/>
</linearGradient>
</defs>
"""
    for right in (False, True):
        # The two corner clusters share a light source in the centre of the banner.
        tx, ty = (width + offset, 0) if right else (-offset, height)
        angle = 180 if right else 0
        body += f'<g transform="translate({tx} {ty}) rotate({angle}) scale({scale})">'
        body += '<g fill="none" stroke="url(#ring)">'
        for r, opacity in [(193, 0.8), (209, 0.45), (252, 0.6), (302, 0.62), (375, 0.35)]:
            body += f'<circle r="{r}" opacity="{opacity}"/>'
        body += '<circle r="337" stroke-dasharray="1 6" stroke-width="2" opacity=".8"/></g>'
        if right:
            body += orb(0, 0, 165, -9)
            body += orb(227, -199, 44, -30)
            body += orb(113, -225, 8, 2)
            body += orb(325, -89, 12, 10)
            body += '<circle cx="223" cy="-302" r="3" fill="#7097ce"/>'
        else:
            body += orb(0, 0, 173, 3)
            body += orb(159, -255, 52, 22)
            body += orb(258, -216, 12, 17)
            body += orb(240, -77, 23, -22)
            body += '<circle cx="339" cy="-160" r="3.5" fill="#7fa2d5"/>'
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
