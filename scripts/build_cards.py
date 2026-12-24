"""Build the profile's static SVG cards using the header's graphite/lime palette."""
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
ASSETS.mkdir(exist_ok=True)
FONT = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"


def text(x, y, value, size=20, color="#F5F5F5", weight=400, spacing=0):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{weight}" letter-spacing="{spacing}">{escape(value)}</text>'


def card(name, width, height, title, description, body):
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">
<title id="title">{escape(title)}</title><desc id="desc">{escape(description)}</desc>
<rect x="1" y="1" width="{width-2}" height="{height-2}" rx="18" fill="#15151A" stroke="#303038"/>
<g font-family="{FONT}">{body}</g>
</svg>
'''
    (ASSETS / name).write_text(svg, encoding="utf-8")


def main():
    skills = [
        ("skills-code.svg", "Code & tools", ["Python · TypeScript", "Git · GitHub Actions", "SQLite · CLI tools"], "WORKING WITH", "M8 5 2 11l6 6m8-12 6 6-6 6M14 2l-4 18"),
        ("skills-systems.svg", "Linux & systems", ["Linux · Bash", "Ubuntu · Debian", "Hyprland · Networking"], "BUILDING & EXPLORING", "M3 5h20v15H3zM7 10l3 3-3 3m6 0h5"),
        ("skills-learning.svg", "ML & MLOps", ["Machine learning basics", "Embeddings · ONNX", "MLOps fundamentals"], "CURRENTLY LEARNING", "M2 9 13 3l11 6-11 6L2 9m5 3v6l6 3 6-3v-6"),
    ]
    for filename, heading, lines, status, icon in skills:
        body = f'<path d="{icon}" transform="translate(26 25)" fill="none" stroke="#E8FF4A" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/>'
        body += text(26, 91, heading, 25, weight=600)
        for i, line in enumerate(lines):
            body += text(26, 132 + i * 32, line, 19, "#B0B0B8")
        body += '<path d="M26 220h32" stroke="#E8FF4A" stroke-width="2"/>'
        body += text(26, 252, status, 12, "#E8FF4A", spacing=1)
        card(filename, 390, 278, heading, f'{status}: ' + '; '.join(lines), body)

    body = text(28, 38, "01 / FEATURED PROJECT", 13, "#8B8B96", spacing=1.2)
    body += text(28, 91, "VaultMind", 34, weight=600)
    body += text(28, 130, "Semantic search for Obsidian.", 21, "#B0B0B8")
    body += text(28, 162, "Multilingual. On your device.", 21, "#B0B0B8")
    body += '<rect x="28" y="195" width="202" height="30" rx="8" fill="#E8FF4A" fill-opacity=".08" stroke="#E8FF4A" stroke-opacity=".25"/>'
    body += text(43, 215, "COMMUNITY PLUGIN", 14, "#E8FF4A", spacing=.6)
    body += '<path d="M534 207h15m-6-6 6 6-6 6" fill="none" stroke="#E8FF4A" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>'
    card("project-vaultmind.svg", 590, 250, "VaultMind", "An Obsidian Community plugin for local multilingual semantic search. Python and TypeScript.", body)

    body = text(28, 38, "02 / PRACTICAL NOTES", 13, "#8B8B96", spacing=1.2)
    body += text(28, 91, "Linux & networking", 30, weight=600)
    body += text(28, 130, "Server setup and deployment.", 21, "#B0B0B8")
    body += text(28, 162, "A hands-on configuration guide.", 21, "#B0B0B8")
    body += text(28, 215, "LINUX · BASH · NETWORKING", 14, "#E8FF4A", spacing=.3)
    body += '<path d="M534 207h15m-6-6 6 6-6 6" fill="none" stroke="#E8FF4A" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>'
    card("project-systems.svg", 590, 250, "Linux & networking", "Practical notes on configuring a self-hosted server and networking.", body)

    for filename, label in [("contact-telegram.svg", "Telegram"), ("contact-tiktok.svg", "TikTok"), ("contact-stepik.svg", "Stepik")]:
        body = text(22, 32, label, 17, "#E8FF4A")
        body += '<path d="M143 31l9-9m-8 0h8v8" fill="none" stroke="#E8FF4A" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>'
        card(filename, 176, 50, label, f'Open the existing {label} profile', body)


if __name__ == "__main__":
    main()
