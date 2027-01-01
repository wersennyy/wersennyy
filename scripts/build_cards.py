"""Generate the alpine profile artwork using only the standard library."""

from html import escape
from pathlib import Path

from landscape import footer, gradient, panorama, shape

ASSETS = Path(__file__).resolve().parents[1] / "assets"
ASSETS.mkdir(exist_ok=True)
NAVY = "#0a2856"
BLUE = "#1059be"
SLATE = "#415976"
WHITE = "#ffffff"
MONO = "Menlo,Consolas,monospace"
SANS = "Arial,Helvetica,sans-serif"


def text(x, y, value, size, color=NAVY, weight=400, spacing=0, font=SANS, anchor="start"):
    return (
        f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" fill="{color}" '
        f'font-weight="{weight}" letter-spacing="{spacing}" text-anchor="{anchor}">{escape(str(value))}</text>\n'
    )


def label(x, y, value, color=BLUE, size=11):
    return text(x, y, value, size, color, 700, 0.8, MONO)


def stroke(d, color, width=2):
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"/>\n'


def card(name, width, height, title, description, body, background="#f3f8ff", border=True, radius=18):
    outline = (
        f'<rect x=".6" y=".6" width="{width - 1.2}" height="{height - 1.2}" rx="{radius}" fill="none" stroke="#cfdef0" stroke-width="1.2"/>'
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


def build_landscape():
    cover = panorama()
    cover += text(60, 125, "wersennyy", 99, NAVY, 700, -5)
    cover += text(67, 181, "ai · linux · networking", 32, "#124f9f", 400, 0, MONO)
    cover += shape("#082554", "M0 360H1200V452H0Z")
    cover += stroke(
        "M211 419V391Q211 387 215 387H256Q260 387 260 391V419M203 420H268L264 424H207Z", "#b9dfff", 3
    )
    cover += stroke("M226 398l6 5-6 5m12 0h8", WHITE, 2.5)
    cover += label(296, 414, "CURRENT SETUP", "#b4d7ff", 23)
    cover += stroke("M516 388v36M842 388v36", "#426695")
    cover += text(555, 417, "MacBook Pro", 32, WHITE, 700, -0.9)
    cover += text(765, 417, "14″", 30, "#bee1ff")
    cover += text(887, 417, "macOS", 32, WHITE, 700, -0.6)
    card(
        "alpine.svg",
        1200,
        452,
        "wersennyy — ai, linux, networking",
        "Main development machine: MacBook Pro 14-inch running macOS.",
        cover,
        NAVY,
        False,
        28,
    )
    card(
        "horizon.svg",
        1200,
        110,
        "Конец страницы",
        "Горная панорама с синим хвойным лесом.",
        footer(),
        NAVY,
        False,
        20,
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
    row = '<rect x="22" y="23" width="46" height="46" rx="13" fill="url(#tile)"/>'
    row += '<g transform="translate(29 30)">' + stroke(ICONS[icon], WHITE, 2.1) + "</g>"
    row += label(83, 37, status)
    row += text(82, 64, title, 21, NAVY, 700, -0.55)
    x = 23
    for i, (tag, w) in enumerate(tags):
        if i:
            row += f'<circle cx="{x - 10}" cy="92" r="2" fill="#74a8e8"/>'
        row += text(x, 97, tag, 15, BLUE, 700, -0.2)
        x += w + 20
    for i, line in enumerate(lines):
        row += text(23, 122 + i * 20, line, 15, SLATE)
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
        content = "<defs>" + gradient("tile", ["499dff", "1462d8", "104ba8"], 'x2=".6" y2="1"') + "</defs>"
        for y, (row, _) in zip((0, 144, 307), rows):
            if y:
                content += stroke(f"M22 {y}h364", "#ccddf2", 1)
            content += f'<g transform="translate(0 {y})">{row}</g>'
        card(filename, 408, 472, heading, " ".join(desc for _, desc in rows), content)


def illustration(plugin):
    # Three isometric layers: indexed pages or rack-mounted servers.
    result = '<g transform="translate(273 66)">'
    for i in [2, 1, 0]:
        result += f'<g transform="translate(0 {i * 21})">'
        if plugin:
            result += shape(["#b2dcff", "#82baff", "#5294fa"][i], "M2 28v5l53 27 54-27v-5Z")
            result += shape(["#ffffff", "#cceaff", "#93c9ff"][i], "M2 28 55 1 109 28 55 55Z")
        else:
            result += shape("#4088ed", "M2 28v15l53 27V55Z")
            result += shape("#164793", "M109 28v15L55 70V55Z")
            result += shape("#85bafa" if i else "#b6dafe", "M2 28 55 1 109 28 55 55Z")
            result += stroke("M11 40l14 7m7 3.5 2 1m5 2.5 2 1", "#e4f6ff", 2.4)
            result += stroke("M67 56l32-16", "#70b8ff", 1.8)
        result += "</g>"
    if plugin:
        result += stroke("M28 27l28-14M37 32l28-14M46 37l16-8", "#6da3f1", 3)
        result += stroke("M95 70l21 21", NAVY, 11) + stroke("M95 70l21 21", "#b4e2ff", 7)
        result += '<circle cx="80" cy="55" r="23" fill="#2773dd" fill-opacity=".72" stroke="#0a3984" stroke-width="10"/><circle cx="80" cy="55" r="23" fill="none" stroke="white" stroke-width="6"/>'
        result += stroke("M68 55q0-9 10-12", "#e3f6ff", 3)
    return result + "</g>"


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
        ink, detail, accent = (WHITE, "#eff7ff", "#d5edff") if plugin else (NAVY, SLATE, BLUE)
        colors = ["0a409e", "135dd4", "328eff"] if plugin else ["edf5ff", "f5faff", "cae4ff"]
        body = "<defs>" + gradient("project", colors, 'x1="0" y1="1" x2="1" y2="0"') + "</defs>"
        body += '<g opacity=".17" fill="none" stroke="' + (WHITE if plugin else "#5998df") + '">'
        for r in range(84, 190, 14):
            body += f'<circle cx="404" cy="163" r="{r}"/>'
        body += "</g>"
        body += label(23, 32, eyebrow, accent)
        body += text(22, 79, title, 30 if plugin else 25, ink, 700, -1)
        for i, line in enumerate(lines):
            body += text(23, 116 + 23 * i, line, 15.5, detail)
        body += label(23, 187, caption, accent)
        body += stroke("M367 37l13-13m-13 0h13v13", ink, 2.3) + illustration(plugin)
        card(filename, 408, 211, title, desc, body, "url(#project)", not plugin)


def build_stats(values, stamp):
    body = label(27, 39, "PUBLIC SNAPSHOT", BLUE, 18)
    body += text(874, 39, f"GitHub REST API · updated {stamp} UTC", 18, SLATE, anchor="end")
    body += stroke("M27 60h846M302 81v81M604 81v81", "#cadbf0", 1.2)
    icons = [
        "M5 22V6q0-3 3-3h19v23H8a3.5 3.5 0 0 1 0-7h19M11 4v9l4-3 4 3V4",
        "M16 2l4.4 9 10 1.5-7.2 7 1.7 10L16 25l-8.9 4.5 1.7-10-7.2-7 10-1.5Z",
        "M20 28v-3a9 7 0 0 0-18 0v3M11 4a5 5 0 1 1 0 10 5 5 0 1 1 0-10M21 4a5 5 0 0 1 0 10M24 19q6 1 6 8",
    ]
    for i, (value, name) in enumerate(values):
        x = 151 + i * 301
        digits = len(str(value))
        size = min(50, 365 // digits)
        inset = 34 + round(0.28 * size * digits)
        body += f'<g transform="translate({x - inset} 86)">' + stroke(icons[i], BLUE, 2.4) + "</g>"
        body += text(x + 14, 120, value, size, NAVY, 700, -1, anchor="middle")
        body += text(x, 159, name, 18, SLATE, 700, 0.3, anchor="middle")
    card(
        "public-activity.svg",
        900,
        190,
        "Public GitHub activity",
        "; ".join(f"{name.lower()}: {v}" for v, name in values),
        body,
    )


def build_contacts():
    icons = {
        "Telegram": "M2 15L30 4 24 29 14 21 9 25 8 18Z M8 18L23 10 14 21",
        "TikTok": "M15 3H20Q21 10 28 10V15Q24 15 20 12V21A9 9 0 1 1 11 12V17A4 4 0 1 0 15 21Z",
        "Stepik": "M2 10L16 3 30 10 16 17Z M7 14V23Q16 30 25 23V14M30 10V22",
    }
    for name, d in icons.items():
        body = '<g transform="translate(24 20)">' + stroke(d, BLUE, 2.4) + "</g>"
        body += text(72, 44, name, 24, NAVY, 700, -0.5) + stroke("M226 43l14-14m-13 0h13v13", BLUE, 2.5)
        card(f"link-{name.lower()}.svg", 266, 72, name, f"Open the existing {name} profile", body)


if __name__ == "__main__":
    build_landscape()
    build_skills()
    build_projects()
    build_contacts()
