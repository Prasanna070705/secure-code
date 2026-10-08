"""Generate the Secure Code mark: a dodecahedron drawn as line art (visible edges only), as SVG."""
import itertools
import math
from pathlib import Path

PHI = (1 + 5 ** 0.5) / 2
V = [(x, y, z) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]
for a, b in itertools.product((-1, 1), repeat=2):
    V += [(0, a / PHI, b * PHI), (a / PHI, b * PHI, 0), (a * PHI, 0, b / PHI)]
EDGE = 2 / PHI
edges = [(i, j) for i, j in itertools.combinations(range(20), 2) if abs(math.dist(V[i], V[j]) - EDGE) < 1e-6]
# faces: pentagons = 5-cycles of edges; find via each vertex triple sharing a plane
adj = {i: {j for a, b in edges for j in (a, b) if i in (a, b) and j != i} for i in range(20)}
faces = set()
for a in range(20):
    for b in adj[a]:
        for c in adj[b] - {a}:
            for d in adj[c] - {a, b}:
                for e in adj[d] - {a, b, c}:
                    if a in adj[e]:
                        faces.add(frozenset((a, b, c, d, e)))
faces = [list(f) for f in faces]


def rot(p, ax, ay, az):
    x, y, z = p
    y, z = y * math.cos(ax) - z * math.sin(ax), y * math.sin(ax) + z * math.cos(ax)
    x, z = x * math.cos(ay) + z * math.sin(ay), -x * math.sin(ay) + z * math.cos(ay)
    x, y = x * math.cos(az) - y * math.sin(az), x * math.sin(az) + y * math.cos(az)
    return x, y, z


def _basis(z, up):
    n = math.sqrt(sum(c * c for c in z)); z = [c / n for c in z]
    d = sum(a * b for a, b in zip(up, z)); y = [a - d * b for a, b in zip(up, z)]
    n = math.sqrt(sum(c * c for c in y)); y = [c / n for c in y]
    x = [y[1] * z[2] - y[2] * z[1], y[2] * z[0] - y[0] * z[2], y[0] * z[1] - y[1] * z[0]]
    return x, y, z


def symmetric_corner_view(tilt: float = 0.22):
    """View straight down a corner (3 faces meet in the middle), rotated so the drawing is mirror-symmetric,
    then tilted a little so it reads as a solid seen slightly from above."""
    z = (1, 1, 1)
    for up in V:
        if abs(abs(sum(a * b for a, b in zip(up, z))) / (math.dist(up, (0, 0, 0)) * math.dist(z, (0, 0, 0))) - 1) < 1e-6:
            continue  # parallel to the viewing axis: no usable "up" direction
        x, y, zz = _basis(z, up)
        pts = [(sum(a * b for a, b in zip(v, x)), sum(a * b for a, b in zip(v, y))) for v in V]
        if all(any(math.isclose(-px, qx, abs_tol=1e-6) and math.isclose(py, qy, abs_tol=1e-6) for qx, qy in pts)
               for px, py in pts):
            c, s_ = math.cos(tilt), math.sin(tilt)  # tilt about the horizontal axis
            return x, [c * a + s_ * b for a, b in zip(y, zz)], [-s_ * a + c * b for a, b in zip(y, zz)]
    raise RuntimeError("no symmetric view found")


def mark(stroke: str, size: int = 240, width: float = 7) -> str:
    bx, by, bz = symmetric_corner_view()
    P = [tuple(sum(a * b for a, b in zip(v, axis)) for axis in (bx, by, bz)) for v in V]
    visible = set()
    for f in faces:  # a face is visible if its outward normal points at the viewer (+z)
        cx = [sum(P[i][k] for i in f) / 5 for k in range(3)]
        if cx[2] > 0:
            ring = sorted(f, key=lambda i: math.atan2(P[i][1] - cx[1], P[i][0] - cx[0]))
            visible |= {tuple(sorted((ring[k], ring[(k + 1) % 5]))) for k in range(5)}
    xs, ys = [p[0] for p in P], [p[1] for p in P]
    span = max(max(xs) - min(xs), max(ys) - min(ys))
    pad = width * 2
    sc = (size - 2 * pad) / span
    pt = lambda i: ((P[i][0] - min(xs)) * sc + pad, (max(ys) - P[i][1]) * sc + pad)
    lines = "".join(f'<line x1="{pt(a)[0]:.1f}" y1="{pt(a)[1]:.1f}" x2="{pt(b)[0]:.1f}" y2="{pt(b)[1]:.1f}"/>'
                    for a, b in sorted(visible))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {size} {size}" role="img" aria-label="Secure Code">'
            f'<g fill="none" stroke="{stroke}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round">'
            f"{lines}</g></svg>")


if __name__ == "__main__":
    out = Path(__file__).resolve().parent.parent / "ui" / "static"
    (out / "logo_mark_indigo.svg").write_text(mark("#1A1B41"))
    (out / "logo_mark_honeydew.svg").write_text(mark("#F1FFE7"))
    print("written", sorted(p.name for p in out.glob("logo_mark_*.svg")))
