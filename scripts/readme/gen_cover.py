#!/usr/bin/env python3
"""Generate the animated README covers: assets/cover-en.svg and assets/cover-ru.svg.

Pure SVG + CSS keyframes, no scripts, no external fonts, so GitHub renders it inside <img>.
Text comes from months.tsv (months and projects); the candle chart is a seeded random walk.
Usage: python3 scripts/readme/gen_cover.py
"""
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE.parent.parent / "assets"

W, H = 1280, 640
CYCLE = 12  # seconds
BG, PANEL, LINE = "#0d1117", "#11161d", "#1f2833"
CREAM, RUST, AMBER, MUTED = "#EFE9DB", "#E8501F", "#F5A524", "#7d8896"
SANS = '"Inter","SF Pro Display","Helvetica Neue","Segoe UI",Arial,sans-serif'
MONO = 'ui-monospace,"SF Mono",Menlo,Consolas,"DejaVu Sans Mono",monospace'

TEXT = {
    "en": dict(tag="RUST \u00d7 ALGOTRADING", title=["Rust for", "Algorithmic", "Trading"], tsize=78,
               sub1="One chapter a day. 365 days.", sub2=("From ", "cargo new", " to production."),
               day="DAY", project="project:", col=4, pcol=6,
               label="Rust for Algorithmic Trading: 365 chapters from cargo new to production"),
    "ru": dict(tag="RUST \u00d7 \u0410\u041b\u0413\u041e\u0422\u0420\u0415\u0419\u0414\u0418\u041d\u0413", title=["Rust для", "алготрейдинга"], tsize=74,
               sub1="Одна глава в день. 365 дней.", sub2=("От ", "cargo new", " до боевой системы."),
               day="ДЕНЬ", project="проект:", col=3, pcol=5,
               label="Rust для алготрейдинга: 365 глав от cargo new до боевой системы"),
}

def months():
    return [l.split("\t") for l in (HERE / "months.tsv").read_text(encoding="utf-8").splitlines() if l.strip()]

def walk(n=24, seed=7):
    s = seed
    def rnd():
        nonlocal s
        s = (s * 1103515245 + 12345) % 2147483648
        return s / 2147483648
    closes, p = [], 30.0
    for _ in range(n):
        p += 1.7 + (rnd() - 0.5) * 11
        closes.append(p)
    lo, hi = min(closes), max(closes)
    norm = [8 + (c - lo) / (hi - lo) * 74 for c in closes]
    opens = [norm[0] - 2] + norm[:-1]
    out = []
    for o, c in zip(opens, norm):
        out.append((o, c, max(o, c) + 1 + rnd() * 3.5, min(o, c) - 1 - rnd() * 3.5))
    return out

def kf(name, frames, timing=None):
    body = "".join(f"{pct:.2f}%{{{css}}}" for pct, css in frames)
    return f"@keyframes {name}{{{body}}}"

def build(lang):
    t = TEXT[lang]
    ms = months()
    css, parts = [], []

    # ---- chart geometry
    px0, px1, py0, py1 = 732, 1196, 130, 540
    n = 24
    pitch = (px1 - px0) / n
    data = walk(n)
    Y = lambda v: py1 - v / 100 * (py1 - py0)
    xs = [px0 + pitch * (i + 0.5) for i in range(n)]

    # ---- panel + grid (static)
    parts.append(f'<rect width="{W}" height="{H}" fill="{BG}"/>')
    parts.append(f'<rect x="700" y="56" width="524" height="528" rx="18" fill="{PANEL}" stroke="{LINE}"/>')
    for i in range(6):
        y = py0 + i * (py1 - py0) / 5
        parts.append(f'<line x1="{px0-8}" x2="{px1+8}" y1="{y:.1f}" y2="{y:.1f}" stroke="{LINE}" stroke-width="1" opacity=".7"/>')
    for i in range(0, n + 1, 4):
        x = px0 + pitch * i
        parts.append(f'<line x1="{x:.1f}" x2="{x:.1f}" y1="{py0-8}" y2="{py1+8}" stroke="{LINE}" stroke-width="1" opacity=".45"/>')
    parts.append(f'<text x="728" y="96" font-family=\'{MONO}\' font-size="14" fill="{MUTED}" letter-spacing="1">BTC/USDT \u00b7 1D</text>')
    parts.append(f'<line x1="1112" x2="1134" y1="91" y2="91" stroke="{AMBER}" stroke-width="2.5" stroke-linecap="round"/>')
    parts.append(f'<text x="1196" y="96" text-anchor="end" font-family=\'{MONO}\' font-size="14" fill="{MUTED}" letter-spacing="1">SMA 5</text>')

    # ---- left column (static, entrance once)
    parts.append(f'<rect x="64" y="62" width="44" height="4" rx="2" fill="{RUST}"/>')
    parts.append(f'<text x="64" y="100" font-family=\'{MONO}\' font-size="16" font-weight="700" letter-spacing="4" fill="{RUST}">{t["tag"]}</text>')
    base = {3: 190, 2: 232}[len(t["title"])]
    step = t["tsize"] + 2
    for i, line in enumerate(t["title"]):
        y = base + i * step
        parts.append(f'<text class="rise r{i}" x="62" y="{y}" font-family=\'{SANS}\' font-size="{t["tsize"]}" font-weight="800" letter-spacing="-2" fill="{CREAM}">{line}</text>')
    sy = base + (len(t["title"]) - 1) * step + 56
    a, b, c = t["sub2"]
    parts.append(f'<text class="rise r3" x="64" y="{sy}" font-family=\'{SANS}\' font-size="25" fill="#aab4bf">{t["sub1"]}</text>')
    parts.append(f'<text class="rise r3" x="64" y="{sy+34}" font-family=\'{SANS}\' font-size="25" fill="#aab4bf">{a}<tspan font-family=\'{MONO}\' font-size="23" fill="{RUST}">{b}</tspan>{c}</text>')

    # ---- terminal box (frame static; content dynamic)
    parts.append(f'<rect x="64" y="464" width="572" height="120" rx="14" fill="{PANEL}" stroke="{LINE}"/>')
    parts.append(f'<rect x="84" y="570" width="532" height="3" rx="1.5" fill="{LINE}"/>')

    dyn = []
    # typed command: 23 chars, 13.2px each
    cmd_w, steps = 304, 23
    dyn.append(f'<text x="84" y="500" font-family=\'{MONO}\' font-size="22" fill="{CREAM}" textLength="{cmd_w}" lengthAdjust="spacingAndGlyphs"><tspan fill="{RUST}">$</tspan> cargo new trading-bot</text>')
    dyn.append(f'<rect class="cover" x="84" y="480" width="{cmd_w}" height="28" fill="{PANEL}"/>')
    dyn.append(f'<rect class="caret" x="84" y="481" width="10" height="24" fill="{RUST}"/>')
    t0, t1 = 1.0, 8.0
    css.append(kf("cover", [(t0 + (t1 - t0) * k / steps, f"transform:scaleX({1-k/steps:.4f})") for k in range(steps + 1)] + [(100, "transform:scaleX(0)")]))
    cf = [(t0 + (t1 - t0) * k / steps, f"transform:translateX({k*cmd_w/steps:.1f}px);opacity:1") for k in range(steps + 1)]
    blink, on, pct = [], 0, t1 + 3
    while pct < 92:
        blink.append((pct, f"transform:translateX({cmd_w}px);opacity:{on}")); on ^= 1; pct += 4.2
    css.append(kf("caret", [(0, "transform:translateX(0);opacity:1")] + cf + blink + [(100, f"transform:translateX({cmd_w}px);opacity:0")]))

    # months ticker
    for i, m in enumerate(ms):
        a_, b_ = int(m[1]), int(m[2])
        start = 6 + 86 * (a_ - 1) / 365
        end = 6 + 86 * (int(ms[i + 1][1]) - 1) / 365 if i + 1 < len(ms) else 92.5
        last = " last" if i == len(ms) - 1 else ""
        dyn.append(
            f'<g class="mt m{i}{last}">'
            f'<text x="84" y="533" font-family=\'{MONO}\' font-size="20" font-weight="700" fill="{CREAM}"><tspan fill="{RUST}">{t["day"]} {b_:03d}</tspan> \u00b7 {m[t["col"]]}</text>'
            f'<text x="84" y="558" font-family=\'{MONO}\' font-size="17" fill="{MUTED}">{t["project"]} {m[t["pcol"]]}</text></g>')
        fr = [(0, "opacity:0;transform:translateY(6px)"), (max(start - 0.3, 0), "opacity:0;transform:translateY(6px)"),
              (start + 0.5, "opacity:1;transform:translateY(0)"), (end - 0.4, "opacity:1;transform:translateY(0)"),
              (end, "opacity:0;transform:translateY(-4px)"), (100, "opacity:0")]
        if start <= 0.3:
            fr = fr[1:]
        css.append(kf(f"m{i}", fr))
        css.append(f".m{i}{{animation-name:m{i}}}")
    dyn.append(f'<rect class="bar" x="84" y="570" width="532" height="3" rx="1.5" fill="{RUST}"/>')
    css.append(kf("bar", [(0, "transform:scaleX(0)"), (6, "transform:scaleX(0)"), (92, "transform:scaleX(1)"), (100, "transform:scaleX(1)")]))

    # candles
    cs = []
    for i, (o, c_, h, l) in enumerate(data):
        up = c_ >= o
        col = CREAM if up else RUST
        yo, yc, yh, yl = Y(o), Y(c_), Y(h), Y(l)
        top, hgt = min(yo, yc), max(abs(yo - yc), 2.5)
        fill = "none" if up else col
        cs.append(f'<g class="c c{i}"><line x1="{xs[i]:.1f}" x2="{xs[i]:.1f}" y1="{yh:.1f}" y2="{yl:.1f}" stroke="{col}" stroke-width="1.6"/>'
                  f'<rect x="{xs[i]-4.5:.1f}" y="{top:.1f}" width="9" height="{hgt:.1f}" rx="1.2" fill="{fill}" stroke="{col}" stroke-width="1.6"/></g>')
        s = 8 + i * 0.8
        css.append(kf(f"c{i}", [(0, "opacity:0;transform:scaleY(0)"), (s, "opacity:0;transform:scaleY(0)"), (s + 2.4, "opacity:1;transform:scaleY(1)"), (100, "opacity:1;transform:scaleY(1)")]))
        css.append(f".c{i}{{animation-name:c{i}}}")
    dyn.append("<g>" + "".join(cs) + "</g>")

    # SMA(5)
    closes = [Y(d[1]) for d in data]
    pts = [(xs[i], sum(closes[i - 4:i + 1]) / 5) for i in range(4, n)]
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    dyn.append(f'<path class="sma" d="{d}" pathLength="1" fill="none" stroke="{AMBER}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>')
    css.append(kf("sma", [(0, "stroke-dashoffset:1"), (30, "stroke-dashoffset:1"), (43, "stroke-dashoffset:0"), (100, "stroke-dashoffset:0")]))
    ex, ey = pts[-1]
    pulses = [(0, "opacity:0;transform:scale(1)"), (43, "opacity:0;transform:scale(1)")]
    p = 43
    while p < 88:
        pulses += [(p + 0.01, "opacity:.9;transform:scale(1)"), (p + 6, "opacity:0;transform:scale(3)")]
        p += 7
    pulses.append((100, "opacity:0"))
    dyn.append(f'<circle class="ring" cx="{ex:.1f}" cy="{ey:.1f}" r="5" fill="none" stroke="{AMBER}" stroke-width="2"/>')
    dyn.append(f'<circle class="dot" cx="{ex:.1f}" cy="{ey:.1f}" r="4.5" fill="{AMBER}"/>')
    css.append(kf("ring", pulses))
    css.append(kf("dot", [(0, "opacity:0"), (42, "opacity:0"), (44, "opacity:1"), (100, "opacity:1")]))

    # BUY / SELL tags
    bi = min(range(4, 13), key=lambda i: data[i][3])
    si = max(range(16, n), key=lambda i: data[i][2])
    def tag(x, y, text, fill, ink, cls, up):
        w = 52
        pointer = f"M{x-6:.1f},{y:.1f} L{x:.1f},{y-8 if up else y+8:.1f} L{x+6:.1f},{y:.1f}Z"
        ty = y + 8 if up else y - 8 - 22
        return (f'<g class="tg {cls}"><path d="{pointer}" fill="{fill}"/>'
                f'<rect x="{x-w/2:.1f}" y="{ty:.1f}" width="{w}" height="22" rx="11" fill="{fill}"/>'
                f'<text x="{x:.1f}" y="{ty+15:.1f}" text-anchor="middle" font-family=\'{MONO}\' font-size="12" font-weight="800" letter-spacing="1" fill="{ink}">{text}</text></g>')
    # BUY pill sits below the low; SELL pill above the high
    dyn.append(tag(xs[bi], Y(data[bi][3]) + 6, "BUY", CREAM, BG, "buy", True))
    dyn.append(tag(xs[si], Y(data[si][2]) - 6, "SELL", RUST, "#fff", "sell", False))
    css.append(kf("buy", [(0, "opacity:0;transform:translateY(8px)"), (36, "opacity:0;transform:translateY(8px)"), (39, "opacity:1;transform:translateY(0)"), (100, "opacity:1;transform:translateY(0)")]))
    css.append(kf("sell", [(0, "opacity:0;transform:translateY(-8px)"), (44, "opacity:0;transform:translateY(-8px)"), (47, "opacity:1;transform:translateY(0)"), (100, "opacity:1;transform:translateY(0)")]))
    css.append(kf("dyn", [(0, "opacity:1"), (92, "opacity:1"), (97, "opacity:0"), (99.9, "opacity:0"), (100, "opacity:1")]))
    css.append(kf("rise", [(0, "opacity:0;transform:translateY(14px)"), (100, "opacity:1;transform:translateY(0)")]))

    style = f"""
.c{{transform-box:fill-box;transform-origin:50% 50%}}
.cover{{transform-box:fill-box;transform-origin:100% 50%;transform:scaleX(0)}}
.caret{{opacity:0}}
.mt{{opacity:0}} .mt.last{{opacity:1}}
.bar{{transform-box:fill-box;transform-origin:0 50%}}
.sma{{stroke-dasharray:1;stroke-dashoffset:0}}
.ring{{opacity:0;transform-box:fill-box;transform-origin:50% 50%}}
.tg{{transform-box:fill-box}}
.rise{{animation:rise .9s cubic-bezier(.2,.7,.2,1) both}}
.r0{{animation-delay:.05s}} .r1{{animation-delay:.17s}} .r2{{animation-delay:.29s}} .r3{{animation-delay:.45s}}
@media (prefers-reduced-motion:no-preference){{
#dyn{{animation:dyn {CYCLE}s linear infinite}}
.c{{animation-duration:{CYCLE}s;animation-iteration-count:infinite;animation-timing-function:cubic-bezier(.2,.8,.2,1)}}
.mt{{animation-duration:{CYCLE}s;animation-iteration-count:infinite;animation-timing-function:linear}}
.cover{{animation:cover {CYCLE}s step-end infinite}}
.caret{{animation:caret {CYCLE}s step-end infinite}}
.bar{{animation:bar {CYCLE}s linear infinite}}
.sma{{animation:sma {CYCLE}s ease-in-out infinite}}
.ring{{animation:ring {CYCLE}s ease-out infinite}}
.dot{{animation:dot {CYCLE}s linear infinite}}
.buy{{animation:buy {CYCLE}s ease-out infinite}}
.sell{{animation:sell {CYCLE}s ease-out infinite}}
}}
@media (prefers-reduced-motion:reduce){{ .rise{{animation:none}} .cover{{transform:scaleX(0)}} .caret{{opacity:0}} }}
""" + "\n".join(css)
    svg = (f'<?xml version="1.0" encoding="UTF-8"?>\n'
           f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{t["label"]}">\n'
           f'<title>{t["label"]}</title>\n<style>{style}</style>\n'
           + "\n".join(parts) + '\n<g id="dyn">' + "\n".join(dyn) + "</g>\n</svg>\n")
    return svg

OUT.mkdir(exist_ok=True)
for lang in ("en", "ru"):
    (OUT / f"cover-{lang}.svg").write_text(build(lang), encoding="utf-8")
    print("wrote", OUT / f"cover-{lang}.svg")
