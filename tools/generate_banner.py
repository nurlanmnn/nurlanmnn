"""Draws the profile banner: a ribbon of fine lines that slowly twists.

Writes assets/banner.svg (animated) and assets/banner-still.svg (reduced motion).
"""
import math

W, H = 960, 280
LINES, FRAMES, STEPS, SECONDS = 30, 16, 12, 14
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
X0, X1 = 480, 1000


def height(u, v, phase):
    """y of the line at v (0..1 across the ribbon) at u (0..1 along it)."""
    spine = 140 + 34 * math.sin(2 * math.pi * u * 0.9 + phase) + 14 * math.sin(2 * math.pi * u * 1.7 - phase)
    twist = math.sin(2 * math.pi * u * 0.75 - phase + 0.6)
    bend = 16 * math.sin(math.pi * v * 1.6 + 2 * math.pi * u + phase)
    return spine + (v - 0.5) * 140 * twist + bend


def path(v, phase):
    """Smooth cubic path through the sampled heights (Catmull-Rom)."""
    dx = (X1 - X0) / STEPS
    y = [height(i / STEPS, v, phase) for i in range(-1, STEPS + 2)]
    d = f"M{X0} {y[1]:.1f}"
    for i in range(1, STEPS + 1):
        x = X0 + (i - 1) * dx
        d += (f"C{x + dx / 3:.0f} {y[i] + (y[i + 1] - y[i - 1]) / 6:.1f} "
              f"{x + 2 * dx / 3:.0f} {y[i + 1] - (y[i + 2] - y[i]) / 6:.1f} {x + dx:.0f} {y[i + 1]:.1f}")
    return d


def banner(animated):
    lines = ""
    for i in range(LINES):
        v = i / (LINES - 1)
        frames = [path(v, 2 * math.pi * f / FRAMES) for f in range(FRAMES)]
        move = ""
        if animated:
            move = (f'<animate attributeName="d" dur="{SECONDS}s" repeatCount="indefinite" '
                    f'values="{";".join(frames + frames[:1])}"/>')
        lines += f'<path d="{frames[0]}" stroke-opacity="{0.35 + 0.6 * v:.2f}">{move}</path>'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t"><title id="t">Nurlan Mammadli</title>
<defs><linearGradient id="ink" gradientUnits="userSpaceOnUse" x1="{X0}" x2="{W}"><stop stop-color="#ffc904" stop-opacity="0"/><stop offset=".35" stop-color="#ffc904"/><stop offset=".68" stop-color="#ff7a59"/><stop offset="1" stop-color="#7fb2ff"/></linearGradient>
<clipPath id="card"><rect width="{W}" height="{H}" rx="14"/></clipPath></defs>
<g clip-path="url(#card)"><rect width="{W}" height="{H}" fill="#0b1020"/>
<g fill="none" stroke="url(#ink)" stroke-width="1.1">{lines}</g>
<g font-family="{FONT}"><text x="56" y="140" font-size="56" font-weight="800" letter-spacing="-1.5" fill="#fff">Nurlan Mammadli</text>
<text x="58" y="176" font-size="20" font-weight="500" fill="#aeb9d0">I build AI tools and apps</text></g></g></svg>'''


for name, animated in (("banner", True), ("banner-still", False)):
    with open(f"assets/{name}.svg", "w") as f:
        f.write(banner(animated))
