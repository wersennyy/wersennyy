"""Generate the mono profile artwork using only the standard library."""

from html import escape
from pathlib import Path

from artwork import footer, geometry, gradient

ASSETS = Path(__file__).resolve().parents[1] / "assets" / "mono"
ASSETS.mkdir(parents=True, exist_ok=True)
INK = "#e9e9e9"
SILVER = "#c4c4c4"
MUTED = "#aeaeae"
LINE = "#2c2c2c"
MONO = "Menlo,Consolas,monospace"
SANS = "Arial,Helvetica,sans-serif"


def text(x, y, value, size, color=INK, weight=400, spacing=0, font=SANS, anchor="start"):
    return (
        f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" fill="{color}" '
        f'font-weight="{weight}" letter-spacing="{spacing}" text-anchor="{anchor}">{escape(str(value))}</text>\n'
    )


def label(x, y, value, color=SILVER, size=11):
    return text(x, y, value, size, color, 700, 0.8, MONO)


def stroke(d, color, width=2):
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"/>\n'


def card(name, width, height, title, description, body, background="#121212", border=True, radius=14):
    outline = (
        f'<rect x=".6" y=".6" width="{width - 1.2}" height="{height - 1.2}" rx="{radius}" fill="none" stroke="#323232" stroke-width="1.2"/>'
        if border
        else ""
    )
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">
<title id="title">{escape(title)}</title><desc id="desc">{escape(description)}</desc>
<defs><clipPath id="frame"><rect width="{width}" height="{height}" rx="{radius}"/></clipPath></defs>
<g clip-path="url(#frame)">
<rect width="{width}" height="{height}" fill="{background}"/>
{body}</g>{outline}
</svg>
'''
    (ASSETS / name).write_text(svg, encoding="utf-8")


def build_cover():
    for name, width, height in (("signal.svg", 1200, 360), ("signal-mobile.svg", 680, 300)):
        mobile = width == 680
        left = 37 if mobile else 76
        artwork = geometry(width, height, mobile)
        artwork += text(
            left - 3,
            125 if mobile else 177,
            "wersennyy",
            57 if mobile else 78,
            "#ededed",
            700,
            -1.6 if mobile else -2.1,
        )
        artwork += text(
            left,
            166 if mobile else 230,
            "ai · linux · networking",
            23 if mobile else 29,
            "#c8c8c8",
            400,
            0.75,
        )
        if mobile:
            artwork += label(left, 226, "CURRENT SETUP", "#989898", 16)
            x, y = left, 259
        else:
            artwork += label(left, 304, "CURRENT SETUP", "#989898", 15)
            artwork += stroke("M221 290v16", "#484848", 1.2)
            x, y = left + 165, 304
        artwork += text(x, y, "MacBook Pro", 20, MUTED)
        artwork += text(x + 132, y, "14″", 20, MUTED)
        artwork += f'<circle cx="{x + 172}" cy="{y - 6}" r="2" fill="#737373"/>'
        artwork += text(x + 187, y, "macOS", 20, MUTED)
        card(
            name,
            width,
            height,
            "wersennyy — ai, linux, networking",
            "Main development machine: MacBook Pro 14-inch running macOS.",
            artwork,
            "#050505",
            False,
            18,
        )
    card(
        "wave.svg",
        1200,
        100,
        "Конец страницы",
        "Тонкие серые линии на тёмном фоне.",
        footer(),
        "#0d0d0d",
        False,
        14,
    )


ICONS = {
    "terminal": "M4 5h24v22H4zM10 12l5 4-5 4m8 0h5",
    "network": "M16 3 27 7v7c0 7-5 12-11 15C10 26 5 21 5 14V7ZM11 15l4 4 7-8",
    "code": "M9 10l-6 6 6 6m14-12 6 6-6 6M19 5l-6 22",
    "git": "M8 11v10M11 21c1-5 13-1 13-10M8 4a3.5 3.5 0 1 1 0 7 3.5 3.5 0 1 1 0-7M24 4a3.5 3.5 0 1 1 0 7 3.5 3.5 0 1 1 0-7M8 21a3.5 3.5 0 1 1 0 7 3.5 3.5 0 1 1 0-7",
    "ai": "M13 4Q13 16 2 17Q13 18 13 29Q14 18 24 17Q14 16 13 4ZM24 2v9m-4.5-4.5h9M26 23v6m-3-3h6",
    "chip": "M7 7h18v18H7zM12 12h8v8h-8zM11 3v4m5-4v4m5-4v4M11 25v4m5-4v4m5-4v4M3 11h4m-4 5h4m-4 5h4m18-10h4m-4 5h4m-4 5h4",
}


def skill(icon, status, title, tags, lines, desc):
    row = '<rect x="22" y="23" width="46" height="46" rx="12" fill="#1d1d1d" stroke="#383838"/>'
    row += '<g transform="translate(29 30)">' + stroke(ICONS[icon], SILVER, 1.9) + "</g>"
    row += label(83, 37, status)
    row += text(82, 64, title, 21, INK, 700, -0.55)
    x = 23
    for i, (tag, w) in enumerate(tags):
        if i:
            row += f'<circle cx="{x - 10}" cy="92" r="2" fill="#676767"/>'
        row += text(x, 97, tag, 15, "#d1d1d1", 700, -0.2)
        x += w + 20
    for i, line in enumerate(lines):
        row += text(23, 122 + i * 20, line, 15, MUTED)
    return row, desc


def build_skills():
    linux = skill(
        "terminal",
        "CORE SKILLS",
        "Linux & terminal",
        [("Debian", 49), ("Arch", 33), ("Ubuntu", 51), ("GNOME", 57), ("Hyprland", 66)],
        ["Shell · CLI workflows"],
        "Strong skills in Linux and terminal workflows. Experience with Debian, Arch, Ubuntu, GNOME and Hyprland.",
    )
    network = skill(
        "network",
        "CORE SKILLS",
        "Networking & security",
        [("VPN", 31), ("Allowlists", 69), ("Cybersecurity", 100)],
        ["Networking knowledge"],
        "Strong networking knowledge, VPNs, allowlists and cybersecurity.",
    )
    code = skill(
        "code",
        "LANGUAGES",
        "Code",
        [("Python", 50), ("JavaScript", 76), ("HTML", 42), ("CSS", 30)],
        ["Languages I work with"],
        "Languages: Python, JavaScript, HTML and CSS.",
    )
    git = skill(
        "git",
        "TOOLS I KNOW",
        "Git & GitHub",
        [("Git", 21), ("GitHub", 50)],
        ["Version control", "Repositories & everyday workflow"],
        "Good knowledge of Git and GitHub, version control and repository workflows.",
    )
    ai = skill(
        "ai",
        "CURRENTLY LEARNING",
        "AI & MLOps",
        [("AI", 14), ("ML", 22), ("MLOps", 50)],
        ["Learning through practice", "Actively developing my skills"],
        "Currently developing skills in artificial intelligence, machine learning and MLOps.",
    )
    arduino = skill(
        "chip",
        "EXPERIENCE",
        "Arduino",
        [("Arduino", 55)],
        ["Hands-on experience", "Worked with Arduino"],
        "Practical experience working with Arduino.",
    )
    for filename, heading, rows in [
        ("systems.svg", "Linux & terminal, Networking & security, Arduino", [linux, network, arduino]),
        ("development.svg", "Code, Git & GitHub, AI & MLOps", [code, git, ai]),
    ]:
        content = ""
        for y, (row, _) in zip((0, 144, 307), rows):
            if y:
                content += stroke(f"M22 {y}h364", LINE, 1)
            content += f'<g transform="translate(0 {y})">{row}</g>'
        card(filename, 408, 472, heading, " ".join(desc for _, desc in rows), content)


def illustration(plugin):
    # A stack of indexed notes, or a stack of network appliances.
    body = '<g transform="translate(277 62)" stroke-linejoin="round">'
    for i in [2, 1, 0]:
        edge = ["#aaaaaa", "#727272", "#505050"][i]
        depth = 5 if plugin else 15
        body += f'<g transform="translate(0 {i * 21})" stroke="{edge}" stroke-width="1.2">'
        body += f'<path d="M0 28v{depth}l53 27 53-27v-{depth}Z" fill="#111111"/>'
        body += f'<path d="M53 55v{depth}"/>'
        body += '<path d="M0 28 53 1 106 28 53 55Z" fill="url(#metal)"/>'
        if not plugin:
            body += stroke("M10 40l12 6m8 4 1 .5m5 2.5 1 .5", SILVER, 2)
            body += stroke("M63 57l34-17", edge, 1.5)
        body += "</g>"
    if plugin:
        body += stroke("M28 27l28-14M37 32l28-14M46 37l16-8", "#a0a0a0", 2)
        body += stroke("M92 75l18 18", "#0c0c0c", 9) + stroke("M92 75l18 18", SILVER, 5)
        body += '<circle cx="77" cy="60" r="23" fill="#1c1c1c" fill-opacity=".92" stroke="#0c0c0c" stroke-width="7"/><circle cx="77" cy="60" r="23" fill="none" stroke="#c5c5c5" stroke-width="3"/>'
        body += stroke("M65 60q0-9 10-12", "#858585", 2)
    return body + "</g>"


def build_projects():
    for plugin, filename, title, desc, eyebrow, lines, caption in [
        (
            True,
            "vaultmind.svg",
            "VaultMind",
            "An Obsidian Community plugin for local multilingual semantic search. Python and TypeScript.",
            "01 / FEATURED PROJECT",
            ["Semantic search for Obsidian.", "Multilingual. On your device."],
            "COMMUNITY PLUGIN",
        ),
        (
            False,
            "networking.svg",
            "Linux & networking",
            "Practical notes on configuring a self-hosted server and networking.",
            "02 / PRACTICAL NOTES",
            ["Server setup and deployment.", "A hands-on configuration guide."],
            "LINUX · BASH · NETWORKING",
        ),
    ]:
        colors = ["0d0d0d", "141414", "222222"] if plugin else ["0e0e0e", "121212", "1b1b1b"]
        body = "<defs>" + gradient("project", colors, 'x1="0" y1="1" x2="1" y2="0"')
        body += gradient("metal", ["464646", "181818"], 'x2=".6" y2="1"') + "</defs>"
        body += label(23, 32, eyebrow, SILVER)
        body += text(22, 79, title, 30 if plugin else 25, INK, 700, -1)
        for i, line in enumerate(lines):
            body += text(23, 116 + 23 * i, line, 15.5, MUTED)
        body += label(23, 187, caption, SILVER)
        body += stroke("M367 37l13-13m-13 0h13v13", SILVER, 2) + illustration(plugin)
        card(filename, 408, 211, title, desc, body, "url(#project)")


def build_stats(values, stamp):
    """Desktop and phone variants use the same snapshot and GitHub link."""
    icons = [
        "M5 22V6q0-3 3-3h19v23H8a3.5 3.5 0 0 1 0-7h19M11 4v9l4-3 4 3V4",
        "M16 2l4.4 9 10 1.5-7.2 7 1.7 10L16 25l-8.9 4.5 1.7-10-7.2-7 10-1.5Z",
        "M20 28v-3a9 7 0 0 0-18 0v3M11 4a5 5 0 1 1 0 10 5 5 0 1 1 0-10M21 4a5 5 0 0 1 0 10M24 19q6 1 6 8",
    ]
    description = "; ".join(f"{name.lower()}: {v}" for v, name in values)
    updated = f"GitHub REST API · updated {stamp} UTC"
    wide = label(26, 34, "PUBLIC SNAPSHOT", SILVER, 14)
    wide += text(874, 34, updated, 15, MUTED, anchor="end")
    wide += stroke("M26 51h848M300 75v74M600 75v74", LINE, 1.2)
    small = label(24, 37, "PUBLIC SNAPSHOT", SILVER, 17)
    small += stroke("M24 55h492M24 127h492M24 199h492M24 271h492", LINE, 1.5)
    for i, (value, name) in enumerate(values):
        x = 150 + i * 300
        digits = len(str(value))
        size = min(43, 360 // digits)
        inset = 31 + round(0.28 * size * digits)
        icon = stroke(icons[i], SILVER, 2.2)
        wide += f'<g transform="translate({x - inset} 75)">{icon}</g>'
        wide += text(x + 19, 105, value, size, INK, 700, -1, anchor="middle")
        wide += text(x, 140, name, 15, MUTED, 700, 0.3, anchor="middle")
        y = 91 + 72 * i
        small += f'<g transform="translate(24 {y - 16})">{icon}</g>'
        small += text(76, y + 7, name, 18, MUTED, 700, 0.3)
        small += text(515, y + 10, value, min(32, 235 // digits), INK, 700, anchor="end")
    small += text(24, 304, updated, 17, MUTED)
    card("activity.svg", 900, 172, "Public GitHub activity", description, wide)
    card("activity-mobile.svg", 540, 324, "Public GitHub activity", description, small, radius=20)


def build_contacts():
    icons = {
        "Telegram": "M2 15L30 4 24 29 14 21 9 25 8 18Z M8 18L23 10 14 21",
        "TikTok": "M15 3H20Q21 10 28 10V15Q24 15 20 12V21A9 9 0 1 1 11 12V17A4 4 0 1 0 15 21Z",
        "Stepik": "M2 10L16 3 30 10 16 17Z M7 14V23Q16 30 25 23V14M30 10V22",
    }
    for name, d in icons.items():
        body = '<g transform="translate(24 20)">' + stroke(d, SILVER, 2.4) + "</g>"
        body += text(72, 44, name, 24, INK, 700, -0.5) + stroke("M226 43l14-14m-13 0h13v13", SILVER, 2.5)
        card(f"link-{name.lower()}.svg", 266, 72, name, f"Open the existing {name} profile", body)


if __name__ == "__main__":
    build_cover()
    build_skills()
    build_projects()
    build_contacts()
