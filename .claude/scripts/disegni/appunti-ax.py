"""Schemi nuovi per gli appunti di teoria sull'assonometria (AX 1 - AX 4).

- ap-ax-direzione-ortogonale-obliqua.svg: in sezione, lo stesso solido proiettato sul quadro
  con la direzione perpendicolare (assonometria ortogonale) e con una direzione obliqua.
- ap-ax-tre-assonometrie-cubo.svg: lo stesso cubo in assonometria ortogonale isometrica,
  in cavaliera militare e in cavaliera frontale, con la faccia che resta vera colorata.

Le assonometrie sono calcolate davvero: ogni punto (x, y, z) va sul foglio come
O' + x*ex + y*ey + z*ez, con ex, ey, ez i vettori degli assi assonometrici (unita' gia' ridotte).
Immagini in geometria-descrittiva/bozze/img/ con prefisso ap-ax-.
"""
import math

OUT = "/Users/nadia/Documents/GitHub/nadia-secondbrain/anno-1/semestre-1/geometria-descrittiva/bozze/img/"

NERO = "#222"
GRIGIO = "#999"
ROSSO = "#c0392b"
BLU = "#2e6da4"
VERDE = "#2e8b57"
F_PIANTA = "#d9d9d9"
F_PROSP = "#cfe3f5"
F_LATO = "#ffffff"


def svg(w, h, corpo):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'font-family="Helvetica, Arial, sans-serif">\n'
            f'<rect x="0" y="0" width="{w}" height="{h}" fill="#fff"/>\n' + "\n".join(corpo) + "\n</svg>\n")


def linea(a, b, col=NERO, w=1.6, tratt=None):
    d = f' stroke-dasharray="{tratt}"' if tratt else ""
    return (f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" '
            f'stroke="{col}" stroke-width="{w}"{d} stroke-linecap="round"/>')


def poligono(pts, fill, col=NERO, w=1.6):
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polygon points="{p}" fill="{fill}" stroke="{col}" stroke-width="{w}" stroke-linejoin="round"/>'


def testo(p, s, size=15, col=NERO, anchor="middle", peso="normal"):
    return (f'<text x="{p[0]:.1f}" y="{p[1]:.1f}" font-size="{size}" fill="{col}" '
            f'text-anchor="{anchor}" font-weight="{peso}">{s}</text>')


def freccia(a, b, col, w=1.4, tratt=None):
    ang = math.atan2(b[1] - a[1], b[0] - a[0])
    l = 9
    p1 = (b[0] - l * math.cos(ang - 0.4), b[1] - l * math.sin(ang - 0.4))
    p2 = (b[0] - l * math.cos(ang + 0.4), b[1] - l * math.sin(ang + 0.4))
    return linea(a, b, col, w, tratt) + "\n" + poligono([b, p1, p2], col, col, 1)


# ------------------------------------------------------------ 1. direzione ortogonale e obliqua

def direzione_ortogonale_obliqua():
    c = []
    W, H = 900, 400
    for k, (titolo, obl) in enumerate([("Assonometria ortogonale", 0.0), ("Assonometria obliqua", 0.6)]):
        ox = 40 + k * 450
        qy = 300  # il quadro, visto di taglio
        c.append(linea((ox, qy), (ox + 380, qy), BLU, 3))
        c.append(testo((ox + 372, qy + 22), "quadro", 14, BLU, "end"))
        # un solido in sezione (un rettangolo inclinato rispetto al quadro, cioe' in posizione generica)
        ang = math.radians(25)
        cx, cy = ox + 190, 140
        hw, hh = 60, 40
        pts = []
        for sx, sy in [(-1, -1), (1, -1), (1, 1), (-1, 1)]:
            x, y = sx * hw, sy * hh
            pts.append((cx + x * math.cos(ang) - y * math.sin(ang), cy + x * math.sin(ang) + y * math.cos(ang)))
        c.append(poligono(pts, F_PIANTA))
        # raggi proiettanti paralleli: direzione (obl, 1)
        dx = obl
        proj = []
        for p in pts:
            t = (qy - p[1])
            q = (p[0] + dx * t, qy)
            proj.append(q[0])
            c.append(freccia(p, (q[0], q[1] - 2), ROSSO, 1.3, "6 4"))
        c.append(linea((min(proj), qy), (max(proj), qy), NERO, 5))
        if obl == 0:
            # angolo retto tra raggio e quadro
            x0 = pts[2][0]
            c.append(f'<polyline points="{x0:.1f},{qy - 14} {x0 + 14:.1f},{qy - 14} {x0 + 14:.1f},{qy}" '
                     f'fill="none" stroke="{ROSSO}" stroke-width="1.3"/>')
            c.append(testo((ox + 190, 360), "raggi perpendicolari al quadro", 14, ROSSO))
        else:
            c.append(testo((ox + 190, 360), "raggi paralleli ma inclinati sul quadro", 14, ROSSO))
        c.append(testo((ox + 190, 40), titolo, 18, NERO, "middle", "bold"))
    open(OUT + "ap-ax-direzione-ortogonale-obliqua.svg", "w").write(svg(W, H, c))


# ------------------------------------------------------------ 2. lo stesso cubo in tre assonometrie

def cubo(O, ex, ey, ez, lato, c, fill_top, fill_front):
    def P(x, y, z):
        return (O[0] + x * ex[0] + y * ey[0] + z * ez[0], O[1] + x * ex[1] + y * ey[1] + z * ez[1])
    L = lato
    # facce visibili: x = L, y = L, z = L
    c.append(poligono([P(L, 0, 0), P(L, L, 0), P(L, L, L), P(L, 0, L)], F_LATO))
    c.append(poligono([P(0, L, 0), P(L, L, 0), P(L, L, L), P(0, L, L)], fill_front))
    c.append(poligono([P(0, 0, L), P(L, 0, L), P(L, L, L), P(0, L, L)], fill_top))
    # spigoli nascosti (tratteggiati, sopra le facce): quelli che partono dal vertice (0, 0, 0)
    for b in [(L, 0, 0), (0, L, 0), (0, 0, L)]:
        c.append(linea(P(0, 0, 0), P(*b), NERO, 1.2, "5 4"))
    return P


def assi(O, ex, ey, ez, lun, c, etichette=("x′", "y′", "z′")):
    for v, et in zip((ex, ey, ez), etichette):
        n = math.hypot(*v)
        e = (O[0] + v[0] / n * lun, O[1] + v[1] / n * lun)
        c.append(linea(O, e, GRIGIO, 1.2))
        c.append(testo((e[0] + v[0] / n * 14, e[1] + v[1] / n * 14 + 5), et, 15, GRIGIO))
    c.append(testo((O[0] + 10, O[1] - 6), "O′", 14, GRIGIO, "start"))


def tre_assonometrie():
    c = []
    W, H = 1060, 540
    u = 120  # lato vero del cubo
    pannelli = []
    # ortogonale isometrica: assi a 120 gradi, stesso accorciamento (circa 0,82)
    k = 0.816
    pannelli.append(("Ortogonale isometrica", "tutte le misure si accorciano",
                     "allo stesso modo", (190, 300),
                     (-k * math.cos(math.radians(30)), k * 0.5), (k * math.cos(math.radians(30)), k * 0.5), (0, -k),
                     F_LATO, F_LATO))
    # cavaliera militare: quadro = piano orizzontale; x' e y' ad angolo retto, z' verticale ridotto a 3/4
    a = math.radians(30)
    pannelli.append(("Cavaliera militare", "la pianta (in grigio) resta vera;",
                     "si riduce solo l'altezza", (530, 250),
                     (-math.cos(a), math.sin(a)), (math.sin(a), math.cos(a)), (0, -0.75),
                     F_PIANTA, F_LATO))
    # cavaliera frontale: quadro = piano verticale; x' orizzontale, z' verticale, y' a 45 gradi ridotto a 0,6
    b = math.radians(45)
    pannelli.append(("Cavaliera frontale", "il prospetto (in azzurro) resta vero;",
                     "si riduce solo la profondità", (920, 300),
                     (-1, 0), (0.6 * math.cos(b), 0.6 * math.sin(b)), (0, -1),
                     F_LATO, F_PROSP))
    for tit, r1, r2, O, ex, ey, ez, ftop, ffront in pannelli:
        assi(O, ex, ey, ez, u * 1.45, c)
        cubo(O, ex, ey, ez, u, c, ftop, ffront)
        cx = {190: 190, 530: 530, 920: 870}[O[0]]
        c.append(testo((cx, 36), tit, 18, NERO, "middle", "bold"))
        c.append(testo((cx, 495), r1, 14, NERO))
        c.append(testo((cx, 515), r2, 14, NERO))
    open(OUT + "ap-ax-tre-assonometrie-cubo.svg", "w").write(svg(W, H, c))


if __name__ == "__main__":
    direzione_ortogonale_obliqua()
    tre_assonometrie()
    print("ok")
