"""Animated light/dark SVG banners for the GitHub profile README.

The dot field is a modified Shepp-Logan phantom. Every dot keeps one fixed
noise draw, scaled down frame by frame, so the noise settles into the phantom
like a diffusion model's reverse process, holds, then runs forward again.
Pure SVG + CSS: no scripts, so it animates inside GitHub's <img> sandbox.
"""
import math
import random
import sys
from collections import defaultdict

OUT_DIR = sys.argv[1] if len(sys.argv) > 1 else "images"  # run from repo root: python3 scripts/make_banner.py
W, H = 1200, 300

ELLIPSES = [  # modified Shepp-Logan: (A, a, b, x0, y0, phi_deg)
    (1.0, .69, .92, 0, 0, 0),
    (-.8, .6624, .874, 0, -.0184, 0),
    (-.2, .11, .31, .22, 0, -18),
    (-.2, .16, .41, -.22, 0, 18),
    (.1, .21, .25, 0, .35, 0),
    (.1, .046, .046, 0, .1, 0),
    (.1, .046, .046, 0, -.1, 0),
    (.1, .046, .023, -.08, -.605, 0),
    (.1, .023, .023, 0, -.606, 0),
    (.1, .023, .046, .06, -.605, 0),
]


def phantom(u, v):
    val = 0.0
    for A, a, b, x0, y0, phi in ELLIPSES:
        t = math.radians(phi)
        dx, dy = u - x0, v - y0
        xr = dx * math.cos(t) + dy * math.sin(t)
        yr = -dx * math.sin(t) + dy * math.cos(t)
        if (xr / a) ** 2 + (yr / b) ** 2 <= 1:
            val += A
    return max(0.0, min(1.0, val))


def smoothstep(e0, e1, x):
    t = max(0.0, min(1.0, (x - e0) / (e1 - e0)))
    return t * t * (3 - 2 * t)


# Grid of dots with one fixed noise draw each.
rng = random.Random(11)
CX, CY, SCALE, STEP = 1040.0, 150.0, 128.0, 8.0
DOTS = []
x = 700.0
while x <= 1172:
    y = 22.0
    while y <= 270:
        clean = math.sqrt(phantom((x - CX) / SCALE, -(y - CY) / SCALE))
        DOTS.append((x, y, clean, rng.gauss(0, 1), rng.gauss(0, 1), rng.gauss(0, 1)))
        y += STEP
    x += STEP

# Noise level per frame, from pure noise (1.0) to clean (0.0).
LEVELS = [1.0, 0.78, 0.58, 0.40, 0.25, 0.12, 0.0]


def frame_paths(s, accent):
    buckets = defaultdict(list)
    for x, y, clean, zi, jx, jy in DOTS:
        val = max(0.0, min(1.0, clean + 0.6 * s * zi))
        if val < 0.05:
            continue
        j = 5.0 * s ** 1.2
        px = min(1188, max(12, x + j * jx))
        py = min(274, max(14, y + j * jy))
        fade = smoothstep(700, 830, px)
        vq = round(val * 10) / 10
        fq = round(fade * 5) / 5
        op = (0.12 + 0.88 * vq) * fq
        if op < 0.03:
            continue
        buckets[(vq, fq)].append(f"M{px:.1f} {py:.1f}h0")
    out = []
    for (vq, fq), segs in sorted(buckets.items()):
        r = 0.55 + 2.45 * vq
        op = (0.12 + 0.88 * vq) * fq
        out.append(f'<path stroke-width="{2 * r:.2f}" stroke-opacity="{op:.2f}" d="{"".join(segs)}"/>')
    return "\n".join(out)


# Timeline (seconds): hold noise, denoise, hold clean, re-noise.
T = 12.0
D = 0.22  # crossfade length
n = len(LEVELS)
windows = defaultdict(list)
t0, step_in = 1.3, 0.5
times = [t0 + i * step_in for i in range(n)]          # f1..f6 enter
hold_end = 9.4
back = [hold_end + i * 0.3 for i in range(n)]          # f6..f0 on the way back
for k in range(1, n - 1):
    windows[k].append((times[k], times[k + 1]))
    windows[k].append((back[n - 1 - k], back[n - k]))
windows[n - 1].append((times[n - 1], back[1]))
windows[0].append((back[n - 1], T + times[1]))         # wraps past the end


def keyframes(k):
    pts = []
    for a, b in windows[k]:
        pts += [(a - D / 2, 0), (a + D / 2, 1), (b - D / 2, 1), (b + D / 2, 0)]
    # unwrap points beyond T into [0, T]
    out = []
    for t, o in pts:
        out.append((t - T if t > T else t, o))
    if k == 0:
        out += [(0.0, 1), (T, 1)]
    else:
        out += [(0.0, 0), (T, 0)]
    out.sort()
    lines, seen = [], set()
    for t, o in out:
        pct = round(100 * t / T, 2)
        if pct in seen:
            continue
        seen.add(pct)
        lines.append(f"{pct}%{{opacity:{o}}}")
    return f"@keyframes f{k}{{{''.join(lines)}}}"


THEMES = {
    "light": dict(bg="#FCFBF9", border="#E4DED6", fg="#1F2328", muted="#57606A", accent="#A51C30"),
    "dark": dict(bg="#11161D", border="#2A313B", fg="#E6EDF3", muted="#9AA4AF", accent="#F27A8D"),
}
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans', Helvetica, Arial, sans-serif"
SERIF = "'Iowan Old Style', 'Palatino Linotype', Palatino, 'Book Antiqua', Georgia, serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"

CSS = (
    ".f{opacity:0;animation-duration:%ss;animation-iteration-count:infinite;animation-timing-function:linear}"
    ".f%d{opacity:1}" % (T, n - 1)
    + "".join(f".f{k}{{animation-name:f{k}}}" for k in range(n))
    + "".join(keyframes(k) for k in range(n))
    + "@media (prefers-reduced-motion: reduce){.f{animation:none}}"
)

for name, c in THEMES.items():
    frames = []
    for k, s in enumerate(LEVELS):
        frames.append(
            f'<g class="f f{k}">\n'
            f'<g fill="none" stroke="{c["accent"]}" stroke-linecap="round">\n{frame_paths(s, c["accent"])}\n</g>\n'
            f'<text x="1172" y="289" text-anchor="end" font-family="{MONO}" font-size="10.5" fill="{c["muted"]}" fill-opacity="0.8">denoising · t = {s:.2f}</text>\n'
            f'</g>'
        )
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">
<title id="t">Md Imam Ahasan</title>
<desc id="d">Physics-grounded generative models for medical imaging, and evaluation that separates real progress from shortcuts. Seeking PhD positions for Fall 2027. A field of noisy dots settles into a CT phantom, like a diffusion model removing noise.</desc>
<style>{CSS}</style>
<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="14" fill="{c['bg']}" stroke="{c['border']}"/>
{chr(10).join(frames)}
<text x="56" y="70" font-family="{SANS}" font-size="12.5" font-weight="600" letter-spacing="2.2" fill="{c['accent']}">MEDICAL IMAGING  ·  GENERATIVE MODELS  ·  TRUSTWORTHY AI</text>
<text x="53" y="130" font-family="{SERIF}" font-size="56" font-weight="600" fill="{c['fg']}">Md Imam <tspan fill="{c['accent']}">Ahasan</tspan></text>
<text font-family="{SANS}" font-size="18" fill="{c['muted']}">
<tspan x="56" y="170">Physics-grounded generative models for medical imaging,</tspan>
<tspan x="56" y="196">and evaluation that separates real progress from shortcuts.</tspan>
</text>
<rect x="56" y="222" width="284" height="32" rx="16" fill="{c['accent']}" fill-opacity="0.09" stroke="{c['accent']}" stroke-opacity="0.45"/>
<circle cx="76" cy="238" r="4" fill="{c['accent']}"/>
<text x="206" y="243" text-anchor="middle" font-family="{SANS}" font-size="14" font-weight="600" fill="{c['accent']}">Seeking PhD positions · Fall 2027</text>
<text x="358" y="243" font-family="{SANS}" font-size="14" fill="{c['muted']}">M.Sc. 2026 · Chongqing University</text>
</svg>
'''
    with open(f"{OUT_DIR}/banner-{name}.svg", "w") as f:
        f.write(svg)
    print(name, f"{len(svg) / 1024:.0f} KB")

