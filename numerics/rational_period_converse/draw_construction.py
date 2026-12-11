"""Vector illustrations of the cylinder construction (no sampled numerical data).

Run with Python 3. The SVGs are the editable, resolution-independent originals.
"""

from html import escape
from math import cos, sin, pi, acos, sqrt
from pathlib import Path

OUT = Path(__file__).parent / "figures"
OUT.mkdir(exist_ok=True)

INK = "#172438"
MUTED = "#536174"
LIGHT = "#c8d0dc"
BLUE = "#2477bb"
TEAL = "#087e83"
ORANGE = "#c67112"
PURPLE = "#7951b0"


class Figure:
    def __init__(self, width, height, title, description):
        self.w, self.h = width, height
        self.parts = [
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img">',
            f'<title>{escape(title)}</title><desc>{escape(description)}</desc>',
            '<rect width="100%" height="100%" fill="white"/>',
            '<defs><marker id="arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="context-stroke"/></marker></defs>',
        ]

    def text(self, x, y, value, size=22, color=INK, anchor="start", math=False, weight=400):
        family = "Georgia, Times New Roman, serif" if math else "Arial, Helvetica, sans-serif"
        content = escape(value)
        # SVG baseline shifts keep v, w and e consistent across math fonts.
        for symbol, subscript in [("ᵥ", "v"), ("𝓌", "w"), ("ₑ", "e")]:
            content = content.replace(symbol, f'<tspan baseline-shift="sub" font-size="70%">{subscript}</tspan>')
        self.parts.append(f'<text x="{x:.2f}" y="{y:.2f}" font-family="{family}" font-size="{size}" font-weight="{weight}" fill="{color}" text-anchor="{anchor}">{content}</text>')

    def line(self, x1, y1, x2, y2, color=INK, width=2, dash=None, arrows=None, opacity=1):
        attrs = ''
        if dash:
            attrs += f' stroke-dasharray="{dash}"'
        if arrows in ("end", "both"):
            attrs += ' marker-end="url(#arrow)"'
        if arrows == "both":
            attrs += ' marker-start="url(#arrow)"'
        self.parts.append(f'<line x1="{x1:.3f}" y1="{y1:.3f}" x2="{x2:.3f}" y2="{y2:.3f}" stroke="{color}" stroke-width="{width}" stroke-linecap="round" opacity="{opacity}"{attrs}/>')

    def circle(self, x, y, r, fill=INK, stroke=None, width=2):
        self.parts.append(f'<circle cx="{x:.3f}" cy="{y:.3f}" r="{r}" fill="{fill}" stroke="{stroke or fill}" stroke-width="{width}"/>')

    def path(self, points, color=INK, width=2, fill="none", opacity=1, close=False):
        d = "M " + " L ".join(f"{x:.3f},{y:.3f}" for x, y in points)
        if close:
            d += " Z"
        self.parts.append(f'<path d="{d}" stroke="{color}" stroke-width="{width}" fill="{fill}" opacity="{opacity}" stroke-linecap="round" stroke-linejoin="round"/>')

    def rect(self, x, y, w, h, fill):
        self.parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}"/>')

    def save(self, name):
        (OUT / f"{name}.svg").write_text("\n".join(self.parts + ["</svg>\n"]))


def dimension(f, x1, x2, y, label, color=INK, above=True):
    f.line(x1, y, x2, y, color, 1.5, arrows="both")
    f.text((x1+x2)/2, y-12 if above else y+30, label, 22, color, "middle", math=True)


def cylinder():
    f = Figure(1080, 500, "A cylinder becomes an interval", "A rectangle with top and bottom identified represents a flat cylinder. Every vertical closed leaf maps to a single point of a tree segment. The left and right critical boundary walks map to the two endpoints. Boundary monodromy fixes this segment pointwise.")
    f.text(36, 43, "A cylinder becomes an interval", 28, weight=500)
    f.text(36, 78, "The map keeps the transverse coordinate and forgets the closed-leaf coordinate.", 20, MUTED)

    xl, xr, yt, yb = 105, 495, 150, 350
    f.text(300, 125, "Flat cylinder: fundamental rectangle", 21, anchor="middle")
    f.rect(xl, yt, xr-xl, yb-yt, "#f2f7fb")
    for x in range(135, 495, 30):
        f.line(x, yt, x, yb, BLUE, 1.4, opacity=.4)
    selected = 315
    f.line(selected, yt, selected, yb, TEAL, 4)
    f.line(selected, 285, selected, 232, TEAL, 2.5, arrows="end")
    f.circle(selected, 195, 5, TEAL)
    for y in (yt, yb):
        f.line(xl, y, xr, y, LIGHT, 1.8, dash="7 6")
        f.line(220, y, 257, y, MUTED, 1.8, arrows="end")
    f.line(xl, yt, xl, yb, PURPLE, 4)
    f.line(xr, yt, xr, yb, ORANGE, 4)
    f.text(86, 256, "y", 24, anchor="end", math=True)
    f.text(300, 385, "top and bottom identified: y ∼ y + ℓ", 20, MUTED, "middle", math=True)
    f.text(105, 423, "boundary in Γᵥ", 21, PURPLE, "middle", math=True)
    f.text(495, 423, "boundary in Γ𝓌", 21, ORANGE, "middle", math=True)
    dimension(f, xl, xr, 455, "width h", above=False)

    f.line(545, 252, 665, 252, INK, 2, arrows="end")
    f.text(605, 224, "u(x,y) = x", 25, anchor="middle", math=True)
    f.text(855, 125, "Segment in the building", 21, anchor="middle")
    x0, x1, y = 725, 1000, 252
    f.line(x0-30, y, x0, y, LIGHT, 2)
    f.line(x1, y, x1+30, y, LIGHT, 2)
    f.line(x0, y, x1, y, BLUE, 5)
    xsel = x0 + (selected-xl)/(xr-xl)*(x1-x0)
    f.circle(x0, y, 7, PURPLE)
    f.circle(x1, y, 7, ORANGE)
    f.circle(xsel, y, 7, TEAL)
    f.text(xsel, y-25, "one leaf → one point", 19, TEAL, "middle")
    f.text(x0, y+39, "oᵥ", 25, PURPLE, "middle", math=True)
    f.text(x1, y+39, "Gₑo𝓌", 25, ORANGE, "middle", math=True)
    dimension(f, x0, x1, 328, "length h")
    f.text(862, 403, "Boundary holonomy fixes", 20, MUTED, "middle")
    f.text(862, 431, "the entire segment.", 20, MUTED, "middle")
    f.save("01-cylinder-collapse")


def zero_source(f, cx, cy, radius, d, colors, labels):
    """Exact level curves in the monomial model, up to radial scaling.

    Sector j is centered at 2πj/d; critical rays lie at odd multiples π/d.
    |Re z^(d/2)| is constant on each plotted curve.
    """
    exponent = d / 2
    for j in range(d):
        theta0 = 2*pi*j/d
        amin, amax = theta0-pi/d, theta0+pi/d
        arc = [(cx+radius*cos(amin+(amax-amin)*i/60), cy-radius*sin(amin+(amax-amin)*i/60)) for i in range(61)]
        f.path([(cx, cy)] + arc, "none", 0, colors[j], .09, True)
        for level in (.18, .38, .62, .84):
            # r^exponent cos(exponent*(theta-theta0)) = level * radius^exponent
            limit = acos(level)/exponent
            pts = []
            for i in range(101):
                theta = theta0-limit + 2*limit*i/100
                r = radius*(level/cos(exponent*(theta-theta0)))**(1/exponent)
                pts.append((cx+r*cos(theta), cy-r*sin(theta)))
            f.path(pts, colors[j], 1.5, opacity=.7)
        theta = amin
        f.line(cx, cy, cx+radius*cos(theta), cy-radius*sin(theta), INK, 1.8)
        lr = radius*.72
        # White backing keeps label readable over foliation arcs.
        tx, ty = cx+lr*cos(theta0), cy-lr*sin(theta0)
        f.rect(tx-13, ty-18, 26, 28, "white")
        f.text(tx, ty+7, labels[j], 22, colors[j], "middle", math=True)
    f.circle(cx, cy, 5, INK)


def zeros():
    f = Figure(1080, 670, "The directions around a zero", "A simple zero has three sectors, colored A, B, C, which map to three distinct rays of a tripod. A double zero has four sectors alternating A and B and can map to a line, identifying opposite sectors. In both cases adjacent sectors map to distinct directions.")
    f.text(36, 43, "The directions around a zero", 28, weight=500)
    f.text(36, 78, "Colored curves are leaves; black rays are the critical trajectories.", 20, MUTED)

    f.text(36, 125, "Simple zero", 23, weight=500)
    f.text(36, 157, "q = z dz²", 24, math=True)
    zero_source(f, 335, 232, 108, 3, [TEAL, ORANGE, PURPLE], ["A", "B", "C"])
    f.line(492, 232, 620, 232, INK, 2, arrows="end")
    f.text(556, 207, "collapse leaves", 19, MUTED, "middle")
    tx, ty, r = 828, 232, 93
    for j, (color, label) in enumerate(zip([TEAL, ORANGE, PURPLE], ["A", "B", "C"])):
        theta = j*2*pi/3
        ex, ey = tx+r*cos(theta), ty-r*sin(theta)
        f.line(tx, ty, ex, ey, color, 4)
        f.text(tx+(r+24)*cos(theta), ty-(r+24)*sin(theta)+7, label, 23, color, "middle", math=True)
    f.circle(tx, ty, 6)
    f.text(828, 359, "Three distinct directions", 21, anchor="middle")

    f.line(36, 386, 1044, 386, LIGHT, 1)
    f.text(36, 432, "Double zero", 23, weight=500)
    f.text(36, 464, "q = z² dz²", 24, math=True)
    zero_source(f, 335, 525, 105, 4, [TEAL, ORANGE, TEAL, ORANGE], ["A", "B", "A", "B"])
    f.line(492, 525, 620, 525, INK, 2, arrows="end")
    f.text(556, 500, "collapse + fold", 19, MUTED, "middle")
    f.line(716, 525, 828, 525, ORANGE, 4)
    f.line(828, 525, 940, 525, TEAL, 4)
    f.circle(828, 525, 6)
    f.text(698, 533, "B", 23, ORANGE, "middle", math=True)
    f.text(958, 533, "A", 23, TEAL, "middle", math=True)
    f.text(828, 579, "u = Re(z²/2)", 25, anchor="middle", math=True)
    f.text(828, 618, "Opposite sectors may overlap.", 21, anchor="middle")
    f.save("02-zero-directions")


def offsets():
    f = Figure(1080, 490, "Rational translation, real endpoint positions", "In a common apartment coordinate, the origins are at zero and L. The critical points are at a and L minus b. Their distance is h equals L minus a minus b. The corrected gluing length L is rational, although the endpoint offsets may be irrational. The right apartment is reversed by t maps to L minus t.")
    f.text(36, 43, "Rational translation, real endpoint positions", 28, weight=500)
    f.text(36, 78, "One apartment after gluing; this drawing shows the case a > 0 and b > 0.", 20, MUTED)

    left, right, y = 110, 970, 215
    L = 4
    a = sqrt(2)/2
    b = sqrt(3)/2
    scale = (right-left)/L
    xa, xb = left+a*scale, right-b*scale
    f.line(66, y, 1010, y, LIGHT, 2, arrows="end")
    # Lattice ticks are standard tree vertices; selected points are inside edges.
    for j in range(9):
        x = left+j*(right-left)/8
        f.circle(x, y, 3.6, MUTED)
    f.line(xa, y, xb, y, BLUE, 6)
    f.circle(left, y, 7, "white", INK)
    f.circle(right, y, 7, "white", INK)
    f.circle(xa, y, 8, TEAL)
    f.circle(xb, y, 8, PURPLE)
    f.text(left, y+41, "0", 24, anchor="middle", math=True)
    f.text(xa, y+41, "a", 25, TEAL, "middle", math=True)
    f.text(xb, y+41, "L − b", 25, PURPLE, "middle", math=True)
    f.text(right, y+41, "L", 25, anchor="middle", math=True)
    f.text(left, 164, "left origin", 19, MUTED, "middle")
    f.text(right, 164, "right origin", 19, MUTED, "middle")
    f.text(xa, 286, "image of Γᵥ", 21, TEAL, "middle", math=True)
    f.text(xb, 286, "image of Γ𝓌", 21, PURPLE, "middle", math=True)
    dimension(f, left, xa, 120, "a")
    dimension(f, xb, right, 120, "b")
    dimension(f, xa, xb, 320, "h = L − a − b", above=False)

    f.text(36, 409, "Gₑ : t ↦ L − t", 27, math=True)
    f.text(36, 446, "Reversal + rational translation", 20, MUTED)
    f.text(625, 409, "L ∈ ℚ;   a, b ∈ ℝ", 27, math=True)
    f.text(625, 446, "The chosen points may lie inside edges.", 20, MUTED)
    f.save("03-apartment-offsets")


def critical_graph():
    f = Figure(1080, 665, "A critical graph on the surface", "The black theta graph has two vertices z1 and z2, which are simple zeros of q, joined by three saddle connections a, b and c. A pale pair-of-pants neighborhood surrounds it. Teal closed leaves lie in three adjacent cylinder ends. The white openings and the outside of the neighborhood continue into cylinders; they are not disks in the surface. This is a topological drawing, not a flat coordinate chart.")
    f.text(36, 43, "A critical graph on the surface", 28, weight=500)
    f.text(36, 78, "The black network is Γ. Its neighborhood has three boundary components.", 21, MUTED)

    def ellipse_path(cx, cy, rx, ry):
        return f"M {cx-rx} {cy} a {rx} {ry} 0 1 0 {2*rx} 0 a {rx} {ry} 0 1 0 {-2*rx} 0 Z"

    boundary = " ".join([ellipse_path(500, 335, 390, 210), ellipse_path(500, 250, 175, 30), ellipse_path(500, 420, 175, 30)])
    f.parts.append(f'<path d="{boundary}" fill="#f1f4f7" fill-rule="evenodd" stroke="{LIGHT}" stroke-width="1.5" stroke-dasharray="6 5"/>')

    # The regular leaves are disjoint loops in the three annular collars.
    for cy in (250, 420):
        for rx, ry in ((195, 43), (210, 53)):
            f.parts.append(f'<ellipse cx="500" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="{TEAL}" stroke-width="2"/>')
    for rx, ry in ((370, 190), (357, 180)):
        f.parts.append(f'<ellipse cx="500" cy="335" rx="{rx}" ry="{ry}" fill="none" stroke="{TEAL}" stroke-width="2"/>')

    def bezier(p0, p1, p2, p3):
        pts = []
        for i in range(151):
            t, s = i/150, 1-i/150
            pts.append(tuple(s**3*p0[j]+3*s*s*t*p1[j]+3*s*t*t*p2[j]+t**3*p3[j] for j in (0, 1)))
        return pts

    f.path(bezier((235,335), (130,125), (870,125), (765,335)), INK, 4)
    f.line(235,335,765,335,INK,4)
    f.path(bezier((235,335), (130,545), (870,545), (765,335)), INK, 4)
    for x in (235,765):
        f.circle(x,335,8)
    f.text(207,344,"z₁",25,anchor="end",math=True)
    f.text(792,344,"z₂",25,math=True)

    f.rect(487,163,26,29,"#f1f4f7")
    f.text(500,186,"a",26,anchor="middle",math=True)
    f.text(500,325,"b",26,anchor="middle",math=True)
    f.rect(487,480,26,29,"#f1f4f7")
    f.text(500,502,"c",26,anchor="middle",math=True)

    f.text(500,258,"continues into C₁",22,anchor="middle",math=True)
    f.text(500,428,"continues into C₂",22,anchor="middle",math=True)
    f.line(900,335,962,335,MUTED,1.8,arrows="end")
    f.text(954,300,"into C₃",22,anchor="middle",math=True)
    f.text(500,581,"a, b, c are vertical trajectories joining zeros",23,anchor="middle")

    f.circle(60,622,6)
    f.text(78,629,"zero of q",20)
    f.line(270,622,310,622,INK,4)
    f.text(324,629,"saddle connection",20)
    f.line(570,622,610,622,TEAL,2)
    f.text(624,629,"regular closed leaf",20)
    f.text(1035,629,"schematic",18,MUTED,"end")
    f.save("04-critical-graph")


if __name__ == "__main__":
    cylinder()
    zeros()
    offsets()
    critical_graph()
    print(f"Wrote four SVG diagrams to {OUT}")
