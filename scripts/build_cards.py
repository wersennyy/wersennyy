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


ICONS = {
    "terminal": "M3 4h18v16H3zM7 9l3 3-3 3m6 0h4",
    "network": "M12 3v6m-7 6v-4h14v4M9 3h6v4H9zM2 16h6v5H2zm14 0h6v5h-6z",
    "code": "M8 6l-6 6 6 6m8-12 6 6-6 6M14 3l-4 18",
    "git": "M6 6v12m12-12v3a6 6 0 0 1-6 6H6M3 3h6v6H3zm0 12h6v6H3zM15 3h6v6h-6z",
    "ai": "M8 3H5v5M16 3h3v5M3 12h18M8 21H5v-5m11 5h3v-5M8 8h8v8H8z",
    "chip": "M6 6h12v12H6zM9 9h6v6H9zM9 2v4m6-4v4M9 18v4m6-4v4M2 9h4m-4 6h4m12-6h4m-4 6h4",
}


def icon(kind, x=28, y=24):
    return f'<path d="{ICONS[kind]}" transform="translate({x} {y})" fill="none" stroke="#E8FF4A" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/>'


def pill(x, y, label, width):
    shape = f'<rect x="{x}" y="{y}" width="{width}" height="36" rx="8" fill="#202027" stroke="#35353E"/>'
    return shape + text(x + 14, y + 24, label, 19, "#E4E4EA")


def skill_card(filename, title, description, kind, body, status):
    content = icon(kind) + text(68, 45, title, 23, weight=600)
    content += '<path d="M28 66h534" stroke="#303038"/>'
    content += body
    content += '<path d="M28 213h24" stroke="#E8FF4A" stroke-width="2"/>'
    content += text(64, 217, status, 12, "#E8FF4A", spacing=1)
    card(filename, 590, 242, title, description, content)


def build_skills():
    body = pill(28, 86, "Debian", 112) + pill(150, 86, "Arch", 88) + pill(248, 86, "Ubuntu", 112)
    body += pill(28, 132, "GNOME", 100) + pill(138, 132, "Hyprland", 142)
    body += text(28, 195, "Shell · CLI workflows", 18, "#B0B0B8")
    skill_card("skills-systems.svg", "Linux & terminal",
               "Strong skills in Linux and terminal workflows. Experience with Debian, Arch, Ubuntu, GNOME and Hyprland.",
               "terminal", body, "CORE SKILLS")

    body = pill(28, 86, "VPN", 78) + pill(116, 86, "Allowlists", 156)
    body += pill(28, 132, "Cybersecurity", 200)
    body += text(28, 195, "Networking knowledge", 18, "#B0B0B8")
    skill_card("skills-network.svg", "Networking & security",
               "Strong networking knowledge, VPNs, allowlists and cybersecurity.",
               "network", body, "CORE SKILLS")

    body = pill(28, 86, "Python", 112) + pill(150, 86, "JavaScript", 160)
    body += pill(28, 132, "HTML", 88) + pill(126, 132, "CSS", 78)
    body += text(28, 195, "Languages I work with", 18, "#B0B0B8")
    skill_card("skills-code.svg", "Code",
               "Languages: Python, JavaScript, HTML and CSS.",
               "code", body, "LANGUAGES")

    body = pill(28, 86, "Git", 78) + pill(116, 86, "GitHub", 112)
    body += text(28, 158, "Version control", 23, "#E4E4EA")
    body += text(28, 190, "Repositories & everyday workflow", 18, "#B0B0B8")
    skill_card("skills-git.svg", "Git & GitHub",
               "Good knowledge of Git and GitHub, version control and repository workflows.",
               "git", body, "TOOLS I KNOW")

    body = pill(28, 86, "AI", 66) + pill(104, 86, "ML", 66) + pill(180, 86, "MLOps", 100)
    body += text(28, 158, "Learning through practice", 23, "#E4E4EA")
    body += text(28, 190, "Actively developing my skills", 18, "#B0B0B8")
    skill_card("skills-learning.svg", "AI & MLOps",
               "Currently developing skills in artificial intelligence, machine learning and MLOps.",
               "ai", body, "CURRENTLY LEARNING")

    body = pill(28, 86, "Arduino", 126)
    body += text(28, 158, "Hands-on experience", 23, "#E4E4EA")
    body += text(28, 190, "Worked with Arduino", 18, "#B0B0B8")
    body += '<g transform="translate(446 96)" opacity=".45"><rect x="0" y="0" width="82" height="82" rx="10" fill="#202027" stroke="#53535D"/><path d="M25 25h32v32H25zM30 14v11m11-11v11m11-11v11M30 57v11m11-11v11m11-11v11M14 30h11m-11 11h11m-11 11h11m32-22h11M57 41h11m-11 11h11" fill="none" stroke="#E8FF4A" stroke-width="2"/></g>'
    skill_card("skills-arduino.svg", "Arduino",
               "Practical experience working with Arduino.",
               "chip", body, "EXPERIENCE")

    laptop = '<g transform="translate(30 26)"><rect x="16" y="0" width="142" height="86" rx="9" fill="#0E0E10" stroke="#6D6D78" stroke-width="2"/><rect x="23" y="7" width="128" height="71" rx="4" fill="#1C1C23"/><path d="M34 30l10 8-10 8m18 0h24" fill="none" stroke="#E8FF4A" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><path d="M1 88h172l-10 12H11z" fill="#24242C" stroke="#6D6D78" stroke-width="1.5"/><path d="M68 89h38" stroke="#85858F" stroke-width="2"/></g>'
    body = laptop + text(222, 42, "CURRENT SETUP", 11, "#E8FF4A", spacing=1.2)
    body += text(222, 79, "MacBook Pro", 26, weight=600)
    body += pill(419, 54, "14″", 74)
    body += text(222, 109, "macOS", 18, "#B0B0B8")
    card("setup-mac.svg", 590, 148, "MacBook Pro 14″ · macOS",
         "Main development machine: MacBook Pro 14-inch running macOS.", body)


def main():
    build_skills()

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
