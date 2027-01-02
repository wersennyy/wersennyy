"""Shared SVG gradients, profile banner and footer."""

from math import pi, sin


def gradient(name, colors, direction='x2="0" y2="1"'):
    stops = "".join(
        f'<stop offset="{i / (len(colors) - 1):.2f}" stop-color="#{c}"/>' for i, c in enumerate(colors)
    )
    return f'<linearGradient id="{name}" {direction}>{stops}</linearGradient>'


def echo_rings(width, height, mobile):
    """Mirror an expanding set of offset rings around the centered wordmark."""
    scale, count = (0.51, 21) if mobile else (1, 29)
    rings = []
    for i in range(count):
        t = i / (count - 1)
        radius = (46 + 238 * t) * scale
        x = (90 - 84 * t) * scale
        y = height / 2 + (58 - 170 * t + 58 * t * t) * scale
        shade = round(44 + 132 * sin(pi * t) ** 1.8)
        color = f"{shade:02x}" * 3
        rings.append(
            f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{radius:.2f}" '
            f'stroke="#{color}" stroke-width="{1.45 + 1.6 * t:.1f}"/>'
        )
    side = "\n".join(rings)
    return (
        f'<g fill="none">\n{side}\n'
        f'<g transform="translate({width} {height}) rotate(180)">\n{side}\n</g></g>\n'
    )


def footer():
    ink = gradient("wave", ["0d0d0d", "393939", "9a9a9a", "393939", "0d0d0d"], 'x2="1" y2="0"')
    body = f'<defs>{ink}</defs><g fill="none" stroke="url(#wave)" stroke-width="1" opacity=".7">\n'
    for i in range(19):
        body += (
            f'<path d="M0 50 C240 {154 - i * 7} 352 {-94 + i * 11} 600 50 S960 {i * 7 - 54} 1200 50"/>\n'
        )
    return body + "</g>"
