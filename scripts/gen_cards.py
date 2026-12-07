import pathlib
from html import escape

out = pathlib.Path(__file__).resolve().parent.parent / "assets" / "courses"
out.mkdir(parents=True, exist_ok=True)

FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"

themes = {
    "dark": dict(bg="#0d1117", card="#11161d", border="#2a313c", title="#f0f6fc", text="#9198a1", faint="#6e7681", rule="#21262d"),
    "light": dict(bg="#ffffff", card="#ffffff", border="#d1d9e0", title="#1f2328", text="#59636e", faint="#818b98", rule="#e6eaef"),
}

courses = [
    dict(
        slug="effect",
        kicker="2 COURSES · 1 PURCHASE",
        title="Effect v3 &amp; v4",
        lines=["Typed errors, services and layers,", "concurrency, schema, and streams."],
        stats=["148 lessons", "22 sections"],
        status=[("Out now", True), ("v4 from January", False)],
        accent=("#6366f1", "#a855f7"),
    ),
    dict(
        slug="effect-atom",
        kicker="REACT STATE",
        title="Effect Atom",
        lines=["Async data, mutations, caching,", "persistence, and tests on Effect v4."],
        stats=["29 lessons", "8 challenges"],
        status=[("Out now", True)],
        accent=("#ec4899", "#f97316"),
    ),
    dict(
        slug="effect-cluster",
        kicker="DISTRIBUTED SYSTEMS",
        title="Effect Cluster",
        lines=["Entities and durable workflows,", "from actors to Kubernetes."],
        stats=["62 lessons", "13 challenges"],
        status=[("Coming in February", False)],
        accent=("#14b8a6", "#22c55e"),
    ),
]

W, H = 400, 250


def pill(x, y, label, live, t, accent):
    w = 14 + len(label) * 6.6 + (14 if live else 0) + 10
    dot = (
        f'<circle cx="{x + 13}" cy="{y + 11}" r="3.5" fill="{accent[0]}"/>' if live else ""
    )
    tx = x + (24 if live else 11)
    stroke = accent[0] if live else t["border"]
    fill_op = "0.12" if live else "0"
    return (
        w,
        f'<rect x="{x}" y="{y}" width="{w:.0f}" height="22" rx="11" fill="{accent[0]}" fill-opacity="{fill_op}" stroke="{stroke}" stroke-opacity="{0.55 if live else 1}"/>'
        f'{dot}<text x="{tx}" y="{y + 15}" font-size="11.5" font-weight="600" fill="{t["title"] if live else t["text"]}">{escape(label)}</text>',
    )


for c in courses:
    for name, t in themes.items():
        a0, a1 = c["accent"]
        g = f'g-{c["slug"]}-{name}'
        pills, px = [], 24
        for label, live in c["status"]:
            w, s = pill(px, 24, label, live, t, c["accent"])
            pills.append(s)
            px += w + 8
        body = "".join(
            f'<text x="24" y="{150 + i * 21}" font-size="14.5" fill="{t["text"]}">{escape(line)}</text>'
            for i, line in enumerate(c["lines"])
        )
        stats = f'  ·  '.join(c["stats"])
        svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="{FONT}">
<defs>
<linearGradient id="{g}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{a0}"/><stop offset="1" stop-color="{a1}"/></linearGradient>
<radialGradient id="{g}-glow" cx="1" cy="0" r="0.9"><stop offset="0" stop-color="{a1}" stop-opacity="{0.22 if name == "dark" else 0.14}"/><stop offset="1" stop-color="{a1}" stop-opacity="0"/></radialGradient>
<clipPath id="{g}-clip"><rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="14"/></clipPath>
</defs>
<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="14" fill="{t["card"]}" stroke="{t["border"]}"/>
<g clip-path="url(#{g}-clip)">
<rect width="{W}" height="{H}" fill="url(#{g}-glow)"/>
<rect width="{W}" height="3" fill="url(#{g})"/>
</g>
{"".join(pills)}
<text x="24" y="86" font-size="11" font-weight="700" letter-spacing="1.4" fill="url(#{g})">{c["kicker"]}</text>
<text x="24" y="118" font-size="27" font-weight="700" letter-spacing="-0.6" fill="{t["title"]}">{c["title"]}</text>
{body}
<line x1="24" y1="200" x2="{W - 24}" y2="200" stroke="{t["rule"]}"/>
<text x="24" y="228" font-size="13" font-weight="500" fill="{t["faint"]}">{stats}</text>
<text x="{W - 24}" y="228" font-size="13" font-weight="600" text-anchor="end" fill="{t["title"]}">View course →</text>
</svg>
'''
        (out / f'{c["slug"]}-{name}.svg').write_text(svg)
