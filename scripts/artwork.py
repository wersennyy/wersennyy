"""Shared SVG gradients, profile banner and footer."""


def gradient(name, colors, direction='x2="0" y2="1"'):
    stops = "".join(
        f'<stop offset="{i / (len(colors) - 1):.2f}" stop-color="#{c}"/>' for i, c in enumerate(colors)
    )
    return f'<linearGradient id="{name}" {direction}>{stops}</linearGradient>'


def ribbon():
    """Interpolate matching control points along the two edges of the wave."""
    lower = (
        395,
        416,
        570,
        241,
        755,
        365,
        812,
        222,
        860,
        102,
        971,
        188,
        1066,
        40,
        1098,
        -10,
        1122,
        -33,
        1154,
        -60,
    )
    upper = (
        703,
        403,
        865,
        314,
        493,
        67,
        837,
        154,
        984,
        191,
        910,
        316,
        1104,
        189,
        1170,
        146,
        1220,
        112,
        1285,
        103,
    )
    curves = []
    for i in range(12):
        points = [f"{a + (b - a) * i / 11:.1f}" for a, b in zip(lower, upper)]
        curves.append(f'<path d="M{points[0]} {points[1]} C{" ".join(points[2:])}"/>')
    return "\n".join(curves)


def geometry(width, height, mobile):
    step = 25 if mobile else 32
    # Keep the curves clear of the text column when the display is narrow.
    transform = "translate(162 0) scale(.46 .89)" if mobile else "translate(0 0)"
    mark = "translate(37 34) scale(.75)" if mobile else "translate(76 58) scale(.92)"
    fills = (
        gradient("blue", ["9adaff", "416df4"])
        + gradient("ice", ["e0e9fa", "87aacd"])
        + gradient("iris", ["73dfed", "6485ff"])
    )
    return f"""<defs>
<pattern id="grid" width="{step}" height="{step}" patternUnits="userSpaceOnUse" x="7" y="12">
  <circle cx="2" cy="2" r="1.15" fill="#414b5b"/>
</pattern>
<linearGradient id="lines" x1="0" y1=".9" x2="1" y2=".15">
  <stop stop-color="#5572ce"/>
  <stop offset=".39" stop-color="#6eacff"/>
  <stop offset=".68" stop-color="#86e4ef"/>
  <stop offset="1" stop-color="#537cdd"/>
</linearGradient>
<radialGradient id="quiet" cx="24%" cy="59%" r="52%">
  <stop offset=".29" stop-color="#07090d"/>
  <stop offset=".95" stop-color="#07090d" stop-opacity="0"/>
</radialGradient>
{fills}</defs>
<rect width="{width}" height="{height}" fill="url(#grid)" opacity=".6"/>
<rect width="{width}" height="{height}" fill="url(#quiet)"/>
<circle cx="{width - 63}" cy="-12" r="{135 if mobile else 232}" stroke="#3b5376" fill="none" stroke-width="1.4"/>
<g transform="{transform}" stroke="url(#lines)" fill="none" stroke-width="{2.45 if mobile else 1.8}">
{ribbon()}
</g>
<g transform="{mark}">
  <circle cx="18" cy="18" r="18" fill="url(#blue)"/>
  <rect x="49" y="1" width="34" height="34" fill="url(#ice)"/>
  <path d="M95 35l20-35 20 35z" fill="url(#iris)"/>
</g>
"""


def footer():
    ink = gradient("wave", ["0d1117", "203968", "4672b1", "203968", "0d1117"], 'x2="1" y2="0"')
    body = f'<defs>{ink}</defs><g fill="none" stroke="url(#wave)" stroke-width="1" opacity=".7">\n'
    for i in range(19):
        body += (
            f'<path d="M0 50 C240 {154 - i * 7} 352 {-94 + i * 11} 600 50 S960 {i * 7 - 54} 1200 50"/>\n'
        )
    return body + "</g>"
