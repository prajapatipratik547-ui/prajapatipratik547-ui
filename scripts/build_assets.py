#!/usr/bin/env python3
"""Builds every animated SVG that README.md shows.

    python scripts/build_assets.py

All content comes from the resume. Edit the data near the bottom of this file
(CARDS, TESTS, the hero lines) and re-run; the SVGs in assets/ are rewritten.
Pure standard library, no dependencies.
"""
from __future__ import annotations

import math
import random
from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"

C = {
    "bg": "#0B1020",
    "panel": "#10182F",
    "line": "#1E2A4A",
    "text": "#E6EDF3",
    "muted": "#9AA8C2",
    "dim": "#5B6B8F",
    "cyan": "#22D3EE",
    "mint": "#34D399",
    "amber": "#FBBF24",
    "violet": "#A78BFA",
    "rose": "#FB7185",
}
SANS = "'Segoe UI',Inter,-apple-system,BlinkMacSystemFont,'Helvetica Neue',Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,'Cascadia Mono',Consolas,'Liberation Mono',Menlo,monospace"
MONO_W = 0.6  # rough advance width of one monospace glyph, in em


def e(s: str) -> str:
    return escape(s, quote=True)


def css(s: str) -> str:
    """CSS written with $tokens instead of f-string braces."""
    for k, v in C.items():
        s = s.replace(f"${k}", v)
    return s.replace("$SANS", SANS).replace("$MONO", MONO)


BASE_CSS = """
.s{font-family:$SANS}.m{font-family:$MONO}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
"""


def svg(w: int, h: int, body: str, style: str = "", title: str = "") -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" role="img" aria-label="{e(title)}">\n'
        f"<title>{e(title)}</title>\n<style>{css(BASE_CSS + style)}</style>\n{body}\n</svg>\n"
    )


def text(x, y, s, size=16, fill="text", weight=400, font="s", anchor="start", extra=""):
    color = C.get(fill, fill)
    return (
        f'<text x="{x}" y="{y}" class="{font}" font-size="{size}" font-weight="{weight}" '
        f'fill="{color}" text-anchor="{anchor}" {extra}>{e(s)}</text>'
    )


def frame(w, h, pid, rx=18, grid=True, glow="cyan", gx="88%", gy="0%"):
    out = [
        "<defs>",
        f'<pattern id="{pid}g" width="32" height="32" patternUnits="userSpaceOnUse">'
        f'<path d="M32 0H0V32" fill="none" stroke="{C["line"]}" stroke-width="1" opacity=".5"/></pattern>',
        f'<radialGradient id="{pid}r" cx="{gx}" cy="{gy}" r="75%">'
        f'<stop offset="0" stop-color="{C[glow]}" stop-opacity=".18"/>'
        f'<stop offset="1" stop-color="{C[glow]}" stop-opacity="0"/></radialGradient>',
        f'<clipPath id="{pid}c"><rect width="{w}" height="{h}" rx="{rx}"/></clipPath>',
        "</defs>",
        f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="{rx}" fill="{C["bg"]}"/>',
    ]
    if grid:
        out.append(f'<rect width="{w}" height="{h}" rx="{rx}" fill="url(#{pid}g)"/>')
    out.append(f'<rect width="{w}" height="{h}" rx="{rx}" fill="url(#{pid}r)"/>')
    out.append(
        f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="{rx}" fill="none" stroke="{C["line"]}"/>'
    )
    return "".join(out)


def mono_width(s: str, size: float) -> float:
    return len(s) * size * MONO_W


def chips(x, y, labels, color, size=13, limit=None, pad=10, gap=8):
    out, cx = [], x
    for lab in labels:
        w = mono_width(lab, size) + 2 * pad
        if limit is not None and cx + w > limit:
            raise SystemExit(f"chip row overflows at {lab!r}: {cx + w:.0f} > {limit}")
        out.append(
            f'<rect x="{cx:.1f}" y="{y}" width="{w:.1f}" height="{size + 13}" rx="{(size + 13) / 2}" '
            f'fill="{C[color]}" fill-opacity=".08" stroke="{C[color]}" stroke-opacity=".45"/>'
        )
        out.append(text(round(cx + w / 2, 1), y + size + 3, lab, size, "text", 500, "m", "middle"))
        cx += w + gap
    return "".join(out)


# --------------------------------------------------------------------------- hero

HERO_LINES = [
    "ships LLM apps end to end: RAG, agents, evals, CI/CD",
    "hybrid retrieval lifted Hit@5 from 84% to 95%",
    "5 deployed products built from real-world problems",
    "seeking AI/ML Engineer & Data Science internships",
]


def hero() -> str:
    W, H = 1200, 400
    slot, n = 4, len(HERO_LINES)
    cycle = slot * n
    style = [
        """
.name{font-family:$SANS;font-weight:800;letter-spacing:-1px}
@keyframes blink{0%,49%{opacity:1}50%,100%{opacity:0}}
.caret{animation:blink 1s steps(1) infinite}
@keyframes twinkle{0%,100%{opacity:.35}50%{opacity:1}}
.node{animation:twinkle 4s ease-in-out infinite}
@keyframes flow{to{stroke-dashoffset:-24}}
.edge{stroke-dasharray:3 5;animation:flow 2.4s linear infinite}
@keyframes ping{0%{r:7;opacity:.9}100%{r:34;opacity:0}}
.ping{animation:ping 2.2s ease-out infinite}
@keyframes rise{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}
.rise{animation:rise .9s ease-out both}
"""
    ]
    vis = 100 / n
    term = []
    px, py, pw, ph = 52, 214, 664, 54
    term.append(f'<clipPath id="tc"><rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="10"/></clipPath>')
    term.append(
        f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="10" fill="{C["panel"]}" stroke="{C["line"]}"/>'
    )
    term.append(text(px + 20, py + 34, "›", 22, "mint", 700, "m"))
    tx = px + 46
    for i, line in enumerate(HERO_LINES):
        tw = mono_width(line, 17) + 6
        style.append(
            f"@keyframes show{i}{{0%,{vis - 0.6:.2f}%{{opacity:1}}{vis:.2f}%,100%{{opacity:0}}}}"
            f".l{i}{{opacity:{1 if i == 0 else 0};animation:show{i} {cycle}s linear {i * slot}s infinite}}"
            f"@keyframes type{i}{{0%{{transform:translateX(0)}}{100 / n * 0.45:.2f}%,100%{{transform:translateX({tw:.0f}px)}}}}"
            f".t{i}{{transform:translateX({tw:.0f}px);animation:type{i} {cycle}s steps({len(line)}) {i * slot}s infinite}}"
        )
        term.append(
            f'<g class="l{i}" clip-path="url(#tc)">'
            + text(tx, py + 33, line, 17, "text", 400, "m")
            + f'<g class="t{i}"><rect x="{tx - 2}" y="{py + 8}" width="{pw}" height="{ph - 16}" fill="{C["panel"]}"/>'
            f'<rect class="caret" x="{tx - 1}" y="{py + 16}" width="10" height="21" fill="{C["mint"]}"/></g></g>'
        )

    # Embedding-space doodle: a query node and its top-5 neighbours.
    rnd = random.Random(7)
    qx, qy = 975, 205
    pts: list[tuple[float, float]] = []
    while len(pts) < 22:
        p = (rnd.uniform(800, 1160), rnd.uniform(48, 352))
        if math.dist(p, (qx, qy)) < 42:
            continue
        if all(math.dist(p, o) > 46 for o in pts):
            pts.append(p)
    by_q = sorted(range(len(pts)), key=lambda i: math.dist(pts[i], (qx, qy)))
    top5 = set(by_q[:5])
    g = []
    seen = set()
    for i, p in enumerate(pts):
        near = sorted(range(len(pts)), key=lambda j: math.dist(p, pts[j]))[1:3]
        for j in near:
            k = tuple(sorted((i, j)))
            if k in seen:
                continue
            seen.add(k)
            q = pts[j]
            g.append(
                f'<line class="edge" x1="{p[0]:.1f}" y1="{p[1]:.1f}" x2="{q[0]:.1f}" y2="{q[1]:.1f}" '
                f'stroke="{C["dim"]}" stroke-width="1.2" opacity=".7"/>'
            )
    for rank, i in enumerate(by_q[:5]):
        p = pts[i]
        length = math.dist(p, (qx, qy))
        style.append(
            f"@keyframes r{rank}{{0%,{8 + rank * 6}%{{stroke-dashoffset:{length:.0f}}}"
            f"{20 + rank * 6}%,80%{{stroke-dashoffset:0;opacity:1}}92%,100%{{stroke-dashoffset:0;opacity:0}}}}"
            f".r{rank}{{stroke-dasharray:{length:.0f};animation:r{rank} 6s ease-out infinite}}"
        )
        g.append(
            f'<line class="r{rank}" x1="{qx}" y1="{qy}" x2="{p[0]:.1f}" y2="{p[1]:.1f}" '
            f'stroke="{C["cyan"]}" stroke-width="2" stroke-linecap="round"/>'
        )
    for i, p in enumerate(pts):
        hit = i in top5
        g.append(
            f'<circle class="node" cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{5.5 if hit else 4}" '
            f'fill="{C["mint"] if hit else C["violet"]}" style="animation-delay:{-(i * 0.37) % 4:.2f}s"/>'
        )
    g.append(f'<circle class="ping" cx="{qx}" cy="{qy}" r="7" fill="none" stroke="{C["amber"]}" stroke-width="2"/>')
    g.append(f'<circle cx="{qx}" cy="{qy}" r="8" fill="{C["amber"]}"/>')
    g.append(text(qx, qy - 18, "query", 13, "amber", 600, "m", "middle"))
    g.append(text(1160, 384, "query → top-5 neighbours · Hit@5", 13, "dim", 400, "m", "end"))

    body = [frame(W, H, "h", glow="violet", gx="90%", gy="20%")]
    body.append(
        '<defs><linearGradient id="ng" x1="0" x2="1"><stop offset="0" stop-color="#FFFFFF"/>'
        f'<stop offset=".55" stop-color="{C["text"]}"/><stop offset="1" stop-color="{C["cyan"]}"/></linearGradient></defs>'
    )
    body.append('<g clip-path="url(#hc)">' + "".join(g) + "</g>")
    body.append('<g class="rise">' + text(56, 74, "pratik@ai-lab:~$ whoami", 16, "mint", 500, "m") + "</g>")
    body.append(
        f'<g class="rise" style="animation-delay:.15s"><text x="52" y="146" class="name" font-size="68" '
        f'fill="url(#ng)">Pratik Prajapati</text></g>'
    )
    roles = ["AI/ML Engineer", "Applied AI", "LLMs & RAG", "Data Science"]
    sep = f'<tspan fill="{C["cyan"]}">  ·  </tspan>'
    body.append(
        f'<g class="rise" style="animation-delay:.3s"><text x="56" y="188" class="s" font-size="22" '
        f'font-weight="500" fill="{C["muted"]}">' + sep.join(e(r) for r in roles) + "</text></g>"
    )
    body.append('<g class="rise" style="animation-delay:.45s">' + "".join(term) + "</g>")
    body.append(
        '<g class="rise" style="animation-delay:.6s">'
        + chips(52, 296, ["B.Tech CSE (AI/DS & ML) · NIAT", "CGPA 8.36/10", "Pune, India"], "cyan", 14, limit=760)
        + "</g>"
    )
    body.append(
        '<g class="rise" style="animation-delay:.75s">'
        + text(56, 362, "RAG · AI agents · tool calling · LLM evaluation · FastAPI · Docker · CI/CD", 14, "dim", 400, "m")
        + "</g>"
    )
    return svg(W, H, "\n".join(body), "".join(style), "Pratik Prajapati — AI/ML Engineer · Applied AI · LLMs & RAG · Data Science")


# ------------------------------------------------------------------------ results

def bar(x, y, w, h, color, delay, cls="grow", opacity=1.0):
    return (
        f'<rect x="{x}" y="{y}" width="{w:.1f}" height="{h}" rx="{h / 2}" fill="{C["line"]}" opacity=".6"/>'
        if w == 0
        else f'<rect class="{cls}" style="animation-delay:{delay}s" x="{x}" y="{y}" width="{w:.1f}" '
        f'height="{h}" rx="{h / 2}" fill="{C[color] if color in C else color}" opacity="{opacity}"/>'
    )


GROW_CSS = """
@keyframes grow{from{transform:scaleX(0)}to{transform:scaleX(1)}}
.grow{transform-box:fill-box;transform-origin:left center;animation:grow 1.4s cubic-bezier(.2,.8,.2,1) both}
@keyframes up{from{opacity:0;transform:translateY(12px)}to{opacity:1;transform:none}}
.up{animation:up .8s ease-out both}
@keyframes glow{0%,100%{opacity:.55}50%{opacity:1}}
.glow{animation:glow 3s ease-in-out infinite}
"""


def results() -> str:
    W, H = 1200, 440
    b = [frame(W, H, "rs", glow="cyan", gx="20%", gy="0%")]
    b.append(text(40, 52, "EVAL REPORT", 14, "cyan", 700, "m", extra='letter-spacing="2"'))
    b.append(text(40, 88, "Robotics Hybrid RAG, measured on a hand-built 85-question set", 26, "text", 700))

    # left: retrieval bars
    lx, ly, lw, lh = 40, 112, 560, 296
    b.append(f'<rect x="{lx}" y="{ly}" width="{lw}" height="{lh}" rx="14" fill="{C["panel"]}" stroke="{C["line"]}"/>')
    track = lw - 48
    rows = [
        ("Hit@5", "84%", "95%", 0.84, 0.95, 150),
        ("MRR", "0.695", "0.804", 0.695, 0.804, 252),
    ]
    for k, (name, a, z, va, vz, y) in enumerate(rows):
        x0 = lx + 24
        b.append(text(x0, y, name, 20, "text", 700))
        b.append(
            f'<text x="{lx + lw - 24}" y="{y}" class="s" font-size="20" font-weight="700" text-anchor="end" '
            f'fill="{C["dim"]}">{a} <tspan fill="{C["muted"]}">→</tspan> <tspan fill="{C["cyan"]}">{z}</tspan></text>'
        )
        b.append(f'<rect x="{x0}" y="{y + 16}" width="{track}" height="12" rx="6" fill="{C["line"]}" opacity=".7"/>')
        b.append(bar(x0, y + 16, track * va, 12, "dim", 0.2 + k * 0.3))
        b.append(f'<rect x="{x0}" y="{y + 38}" width="{track}" height="12" rx="6" fill="{C["line"]}" opacity=".7"/>')
        b.append(bar(x0, y + 38, track * vz, 12, "url(#rg)", 0.5 + k * 0.3))
        b.append(text(x0, y + 72, "baseline", 13, "dim", 400, "m"))
        b.append(text(x0 + 90, y + 72, "dense + BM25 fused with RRF", 13, "cyan", 400, "m"))
    b.append(
        f'<defs><linearGradient id="rg" x1="0" x2="1"><stop offset="0" stop-color="{C["violet"]}"/>'
        f'<stop offset="1" stop-color="{C["cyan"]}"/></linearGradient></defs>'
    )
    b.append(text(lx + 24, ly + lh - 22, "paired bootstrap 95% confidence intervals · 906 chunks", 13, "muted", 400, "m"))

    # right: stat tiles
    tiles = [
        ("0.957", "faithfulness", "ragas · separate LLM judge", "mint"),
        ("0.90", "answer accuracy", "ragas · separate LLM judge", "cyan"),
        ("~4×", "lower reranker latency", "0.13 GB vs 1 GB default", "amber"),
        ("2.2→1 GB", "app memory, halved", "5 rerankers benchmarked", "violet"),
    ]
    tw, th, gap = 270, 138, 20
    for i, (big, lab, sub, col) in enumerate(tiles):
        x = 620 + (i % 2) * (tw + gap)
        y = 112 + (i // 2) * (th + gap)
        b.append(
            f'<g class="up" style="animation-delay:{0.3 + i * 0.15:.2f}s">'
            f'<rect x="{x}" y="{y}" width="{tw}" height="{th}" rx="14" fill="{C["panel"]}" stroke="{C["line"]}"/>'
            f'<rect class="glow" x="{x}" y="{y + 18}" width="3" height="{th - 36}" rx="1.5" fill="{C[col]}"/>'
            + text(x + 22, y + 58, big, 40, col, 800)
            + text(x + 22, y + 88, lab, 17, "text", 600)
            + text(x + 22, y + 114, sub, 13, "muted", 400, "m")
            + "</g>"
        )
    return svg(W, H, "\n".join(b), GROW_CSS, "Evaluation report: Hit@5 84% to 95%, MRR 0.695 to 0.804, faithfulness 0.957, answer accuracy 0.90")


# ----------------------------------------------------------------------- pipeline

def pipeline() -> str:
    W, H = 1200, 370
    b = [frame(W, H, "pp", glow="violet", gx="80%", gy="0%")]
    b.append(text(40, 52, "ARCHITECTURE", 14, "violet", 700, "m", extra='letter-spacing="2"'))
    b.append(text(40, 88, "How Robotics Hybrid RAG answers a question", 26, "text", 700))
    b.append(text(1160, 88, "Hit@5 95% · MRR 0.804", 16, "amber", 700, "m", "end"))

    def box(x, y, w, h, title, subs, col="cyan", dashed=False):
        dash = ' stroke-dasharray="5 5"' if dashed else ""
        out = (
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{C["panel"]}" '
            f'stroke="{C[col]}" stroke-opacity=".7"{dash}/>'
        )
        out += text(x + w / 2, y + 26, title, 16, "text", 700, "s", "middle")
        for i, s in enumerate(subs):
            out += text(x + w / 2, y + 46 + i * 17, s, 13, "muted", 400, "m", "middle")
        return out

    cy = 222  # main line
    edges = [
        "M180 160 L220 160",
        "M180 160 C200 160 200 282 220 282",
        "M400 160 C430 160 430 222 455 222",
        "M400 282 C430 282 430 222 455 222",
        "M595 222 L635 222",
        "M805 222 L845 222",
        "M975 222 L1010 222",
    ]
    for d in edges:
        b.append(f'<path d="{d}" fill="none" stroke="{C["dim"]}" stroke-width="2"/>')
    # corpus feeds both indexes (dashed)
    b.append(f'<path d="M180 300 C200 300 200 190 220 182" fill="none" stroke="{C["dim"]}" stroke-width="1.5" stroke-dasharray="4 5"/>')
    b.append(f'<path d="M180 300 L220 300" fill="none" stroke="{C["dim"]}" stroke-width="1.5" stroke-dasharray="4 5"/>')
    # eval link
    b.append(f'<path d="M1085 252 L1085 290" fill="none" stroke="{C["mint"]}" stroke-width="1.5" stroke-dasharray="4 5"/>')

    paths = {
        "pa": f"M110 160 L220 160 L400 160 C430 160 430 {cy} 455 {cy} L1085 {cy}",
        "pb": f"M110 160 C200 160 200 282 220 282 L400 282 C430 282 430 {cy} 455 {cy} L1085 {cy}",
    }
    b.append("<defs>" + "".join(f'<path id="{k}" d="{v}"/>' for k, v in paths.items()) + "</defs>")
    for k in paths:
        for j in range(3):
            col = C["cyan"] if k == "pa" else C["amber"]
            b.append(
                f'<circle r="4.5" fill="{col}" opacity="0"><animateMotion dur="4.5s" repeatCount="indefinite" '
                f'begin="{j * 1.5 + (0.75 if k == "pb" else 0):.2f}s" keyPoints="0;1" keyTimes="0;1" calcMode="linear">'
                f'<mpath href="#{k}"/></animateMotion>'
                f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.08;.9;1" dur="4.5s" '
                f'begin="{j * 1.5 + (0.75 if k == "pb" else 0):.2f}s" repeatCount="indefinite"/></circle>'
            )

    b.append(box(40, 131, 140, 58, "Question", ["from the user"], "amber"))
    b.append(box(40, 262, 140, 86, "Corpus", ["32 datasheets", "+ ROS 2 Nav2", "906 chunks"], "dim", dashed=True))
    b.append(box(220, 131, 180, 58, "Dense retrieval", ["bge-small · Qdrant"], "cyan"))
    b.append(box(220, 253, 180, 58, "BM25 keyword", ["exact-term match"], "amber"))
    b.append(box(455, 193, 140, 58, "RRF fusion", ["rank-based merge"], "violet"))
    b.append(box(635, 193, 170, 58, "Cross-encoder", ["rerank · 0.13 GB"], "violet"))
    b.append(box(845, 193, 130, 58, "LLM (Groq)", ["grounded prompt"], "cyan"))
    b.append(box(1010, 193, 150, 58, "Cited answer", ["exact page cited"], "mint"))
    b.append(box(960, 290, 200, 58, "ragas eval", ["separate LLM judge"], "mint", dashed=True))
    b.append(text(1085, 130, "…or says it cannot", 13, "rose", 500, "m", "middle"))
    b.append(f'<path d="M1085 136 L1085 190" stroke="{C["rose"]}" stroke-width="1.5" stroke-dasharray="3 4"/>')
    b.append(text(455, 300, "RRF lifted Hit@5 84% → 95%", 13, "muted", 400, "m"))
    b.append(text(455, 320, "5 rerankers benchmarked", 13, "muted", 400, "m"))
    b.append(text(455, 340, "24 pytest tests run in CI", 13, "muted", 400, "m"))
    return svg(W, H, "\n".join(b), "", "Architecture: question → dense (bge-small, Qdrant) + BM25 → RRF fusion → cross-encoder rerank → Groq LLM → page-cited answer, evaluated with ragas")


# -------------------------------------------------------------------------- cards

CARDS = [
    {
        "file": "card-robotics-rag.svg",
        "tag": "FLAGSHIP · HYBRID-SEARCH RAG",
        "title": "Robotics Hybrid RAG",
        "lines": [
            "RAG assistant over 32 hardware datasheets and ROS 2 Nav2 docs (906 chunks)",
            "that cites the exact page for every answer, or says it cannot.",
        ],
        "big": "84% → 95%",
        "big_label": ["Hit@5 with hybrid retrieval", "MRR 0.695 → 0.804"],
        "chips": ["Python", "Qdrant", "BM25", "FastEmbed", "Cross-Encoder", "ragas", "Groq", "Streamlit", "pytest"],
        "accent": "cyan",
        "status": "OPEN SOURCE",
        "wide": True,
    },
    {
        "file": "card-researchlens.svg",
        "tag": "MULTI-DOCUMENT RAG PLATFORM",
        "title": "ResearchLens AI",
        "lines": ["Answers strictly from uploaded PDF, DOCX and TXT", "files, citing the exact file and page."],
        "big": "158",
        "big_label": ["Vitest tests", "covering the REST API"],
        "chips": ["Gemini", "BM25", "Node.js", "React", "TypeScript", "MongoDB"],
        "accent": "violet",
        "status": "LIVE",
    },
    {
        "file": "card-satark.svg",
        "tag": "PROMPTWARS × KICK TO TECH 2026",
        "title": "Satark AI",
        "lines": ["Scam-message detector: 31-rule engine + Gemini", "structured JSON → 0–100 risk, in 8 languages."],
        "big": "100",
        "big_label": ["Lighthouse accessibility", "208 tests · ~82% coverage"],
        "chips": ["Gemini 2.5 Flash", "TypeScript", "React", "Express", "Zod", "Docker"],
        "accent": "amber",
        "status": "LIVE",
    },
    {
        "file": "card-hawasaathi.svg",
        "tag": "CODE FOR A BILLION 2026",
        "title": "HawaSaathi",
        "lines": ["Telegram air-quality agent with personalised alerts", "in English, Hindi and Marathi, by text or voice."],
        "big": "4-tool",
        "big_label": ["LLM agent that never", "guesses numbers"],
        "chips": ["Python", "FastAPI", "Groq tools", "Whisper", "Supabase", "Telegram"],
        "accent": "mint",
        "status": "LIVE",
    },
    {
        "file": "card-gupt.svg",
        "tag": "PROMPTWARS × NIAT PUNE",
        "title": "Gupt",
        "lines": ["Redacts Aadhaar, PAN, cards, phones, emails, IPs", "and API keys fully in the browser. Nothing leaves."],
        "big": "~97%",
        "big_label": ["line coverage", "234 unit + 41 e2e tests"],
        "chips": ["TypeScript", "Vite", "Web Workers", "Vitest", "0 dependencies"],
        "accent": "rose",
        "status": "LIVE",
    },
]

CARD_CSS = """
@keyframes sweep{from{transform:translateX(-40%)}to{transform:translateX(140%)}}
.sweep{animation:sweep 5s ease-in-out infinite}
@keyframes pulse{0%{r:4;opacity:.9}100%{r:13;opacity:0}}
.pulse{animation:pulse 1.8s ease-out infinite}
@keyframes up{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}
.up{animation:up .8s ease-out both}
"""


def card(c: dict) -> str:
    wide = c.get("wide", False)
    W, H = (1200, 250) if wide else (590, 280)
    a = c["accent"]
    pid = c["file"].split(".")[0].replace("-", "")
    b = [frame(W, H, pid, grid=wide, glow=a, gx="100%", gy="0%")]
    # shimmering top edge
    b.append(
        f'<defs><linearGradient id="{pid}s" x1="0" x2="1"><stop offset="0" stop-color="{C[a]}" stop-opacity="0"/>'
        f'<stop offset=".5" stop-color="{C[a]}"/><stop offset="1" stop-color="{C[a]}" stop-opacity="0"/></linearGradient></defs>'
        f'<g clip-path="url(#{pid}c)"><rect class="sweep" x="0" y="0" width="{W * 0.45:.0f}" height="3" fill="url(#{pid}s)"/></g>'
    )
    b.append(text(28, 44, c["tag"], 13, a, 700, "m", extra='letter-spacing="1.5"'))
    live = c["status"] == "LIVE"
    dot = "mint" if live else "muted"
    sw = mono_width(c["status"], 13)
    b.append(text(W - 28, 44, c["status"], 13, dot, 700, "m", "end"))
    b.append(f'<circle cx="{W - 40 - sw:.0f}" cy="39" r="4" fill="{C[dot]}"/>')
    if live:
        b.append(f'<circle class="pulse" cx="{W - 40 - sw:.0f}" cy="39" r="4" fill="none" stroke="{C[dot]}" stroke-width="2"/>')
    b.append('<g class="up" style="animation-delay:.1s">' + text(28, 90, c["title"], 30 if wide else 28, "text", 800) + "</g>")
    for i, line in enumerate(c["lines"]):
        b.append(text(28, 124 + i * 24, line, 17 if wide else 16, "muted", 400))

    if wide:
        bx, by = 830, 116
        b.append(
            f'<g class="up" style="animation-delay:.3s">'
            f'<rect x="{bx}" y="{by - 52}" width="342" height="160" rx="14" fill="{C["panel"]}" stroke="{C["line"]}"/>'
            + text(bx + 24, by + 6, c["big"], 50, a, 800)
            + text(bx + 26, by + 44, c["big_label"][0], 15, "text", 600, "m")
            + text(bx + 26, by + 70, c["big_label"][1], 15, "muted", 400, "m")
            + "</g>"
        )
        b.append(chips(28, 196, c["chips"], a, 13, limit=800))
    else:
        big_w = len(c["big"]) * 44 * 0.68  # bold sans digits run wider than mono
        b.append(
            '<g class="up" style="animation-delay:.3s">'
            + text(28, 212, c["big"], 44, a, 800)
            + text(28 + big_w + 18, 190, c["big_label"][0], 14, "text", 600, "m")
            + text(28 + big_w + 18, 210, c["big_label"][1], 14, "muted", 400, "m")
            + "</g>"
        )
        b.append(chips(28, 236, c["chips"], a, 13, limit=W - 20))
    alt = f'{c["title"]}: {" ".join(c["lines"])} {c["big"]} {" ".join(c["big_label"])}'
    return svg(W, H, "\n".join(b), CARD_CSS, alt)


# -------------------------------------------------------------------------- tests

TESTS = [
    # name, unit/integration, end-to-end, note
    ("Gupt", 234, 41, "~97% line coverage"),
    ("Satark AI", 208, 0, "~82% coverage · CI · Docker"),
    ("ResearchLens AI", 158, 0, "REST API · Vitest"),
    ("HawaSaathi", 0, 83, "end-to-end checks"),
    ("Robotics Hybrid RAG", 24, 0, "pytest · runs in CI"),
]


def quality() -> str:
    W = 1200
    top, step = 132, 42
    H = top + step * len(TESTS) + 40
    b = [frame(W, H, "qt", glow="mint", gx="95%", gy="100%")]
    b.append(text(40, 52, "QUALITY GATE", 14, "mint", 700, "m", extra='letter-spacing="2"'))
    b.append(text(40, 88, "Every project ships with automated tests", 26, "text", 700))
    total = sum(u + e2e for _, u, e2e, _ in TESTS)
    b.append(text(1160, 88, f"{total} tests & checks across 5 projects", 16, "amber", 700, "m", "end"))
    maxv = max(u + e2e for _, u, e2e, _ in TESTS)
    x0, span = 260, 470
    for i, (name, u, e2e, note) in enumerate(TESTS):
        y = top + i * step
        b.append(text(40, y + 13, name, 17, "text", 600))
        b.append(f'<rect x="{x0}" y="{y}" width="{span}" height="16" rx="8" fill="{C["line"]}" opacity=".55"/>')
        wu = span * u / maxv
        we = span * e2e / maxv
        if u:
            b.append(bar(x0, y, wu, 16, "cyan", 0.2 + i * 0.12))
        if e2e:
            b.append(
                f'<rect class="grow" style="animation-delay:{0.5 + i * 0.12:.2f}s" x="{x0 + wu:.1f}" y="{y}" '
                f'width="{we:.1f}" height="16" rx="8" fill="{C["mint"]}"/>'
            )
        label = f"{u} + {e2e} e2e" if u and e2e else str(u or e2e)
        b.append(text(x0 + wu + we + 14, y + 14, label, 17, "text", 700))
        b.append(text(1160, y + 13, note, 14, "muted", 400, "m", "end"))
    ly = H - 22
    b.append(f'<rect x="{x0}" y="{ly - 11}" width="12" height="12" rx="3" fill="{C["cyan"]}"/>')
    b.append(text(x0 + 20, ly, "unit & integration tests", 13, "muted", 400, "m"))
    b.append(f'<rect x="{x0 + 240}" y="{ly - 11}" width="12" height="12" rx="3" fill="{C["mint"]}"/>')
    b.append(text(x0 + 260, ly, "end-to-end checks", 13, "muted", 400, "m"))
    return svg(W, H, "\n".join(b), GROW_CSS, f"Automated tests per project, {total} in total")


def main() -> None:
    OUT.mkdir(exist_ok=True)
    files = {
        "hero.svg": hero(),
        "results.svg": results(),
        "pipeline.svg": pipeline(),
        "quality.svg": quality(),
    }
    for c in CARDS:
        files[c["file"]] = card(c)
    for name, content in files.items():
        (OUT / name).write_text(content, encoding="utf-8", newline="\n")
        print(f"wrote assets/{name} ({len(content):,} bytes)")


if __name__ == "__main__":
    main()
