"""Schemi per la sbobina di geometria descrittiva del 1 dicembre (17-prospettiva-quadro-orizzontale):
la prospettiva a quadro orizzontale.

Modello: il quadro e' orizzontale e coincide con il geometrale (z = 0); l'occhio O sta alla distanza d sopra
il quadro, sulla verticale di O0. Nel disegno si usano le coordinate (x, y) del quadro stesso (la pianta vista
dall'alto, in scala). Un punto P = (x, y, z) va in O0 + (P - O0) * d / (d - z): i punti a terra restano dove
sono, quelli in alto si allontanano da O0 (omotetia di centro O0).

17a. Nello spazio: la squadretta O O0 B in piedi sul quadro, con lo spigolo BL, e il suo ribaltamento.
17b. Sul foglio: il ribaltamento della squadretta (O*, L*) e il raggio O*L* che da' L'.
17c. La parete AB: L' con il ribaltamento, N' con l'omotetia (NL parallelo ad AB).
17d. La pianta rettangolare: il solido con l'omotetia di centro O0.

Le costruzioni grafiche sono controllate con assert sul calcolo esatto.
Usa disegni_monge.py senza modificarlo.
"""
import math
import sys

sys.path.insert(0, "/Users/nadia/Documents/GitHub/nadia-secondbrain/.claude/scripts")
from disegni_monge import Figura, interseca, COLORI

OUT = "/Users/nadia/Documents/GitHub/nadia-secondbrain/anno-1/semestre-1/geometria-descrittiva/sbobine/img/"


def vicino(p, q, tol=0.01):
    return math.dist(p, q) < tol


def arco(f, c, r, a0, a1, colore="grigio", spessore=1, tratteggio="4,3", n=80):
    pts = []
    for i in range(n + 1):
        a = math.radians(a0 + (a1 - a0) * i / n)
        pts.append(f._s((c[0] + r * math.cos(a), c[1] + r * math.sin(a))))
    dd = "M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    dash = f' stroke-dasharray="{tratteggio}"' if tratteggio else ""
    f.parti.append(f'<path d="{dd}" fill="none" stroke="{COLORI.get(colore, colore)}" '
                   f'stroke-width="{spessore}"{dash}/>')


def gradi(c, p):
    return math.degrees(math.atan2(p[1] - c[1], p[0] - c[0]))


def poligono(f, punti, colore, opacita=0.15, bordo=None, spessore=1.2):
    pts = " ".join("{:.1f},{:.1f}".format(*f._s(p)) for p in punti)
    c = COLORI.get(colore, colore)
    b = f' stroke="{COLORI.get(bordo, bordo)}" stroke-width="{spessore}"' if bordo else ' stroke="none"'
    f.parti.append(f'<polygon points="{pts}" fill="{c}" fill-opacity="{opacita}"{b}/>')


def ang_retto(f, V, P, Q, lato=10):
    u = ((P[0] - V[0]) / math.dist(P, V), (P[1] - V[1]) / math.dist(P, V))
    w = ((Q[0] - V[0]) / math.dist(Q, V), (Q[1] - V[1]) / math.dist(Q, V))
    f.angolo_retto(V, u, w, lato)


def sub(a, b): return tuple(x - y for x, y in zip(a, b))
def add(a, b): return tuple(x + y for x, y in zip(a, b))
def mul(a, k): return tuple(x * k for x in a)
def dot(a, b): return sum(x * y for x, y in zip(a, b))


class Spazio:
    """Proiezione ortogonale vista da una camera in direzione w (dalla scena verso chi guarda)."""

    def __init__(self, f, w, scala=1.0):
        n = math.sqrt(sum(c * c for c in w))
        fw = [-c / n for c in w]
        r = (fw[1], -fw[0], 0.0)
        rn = math.hypot(r[0], r[1])
        self.r = (r[0] / rn, r[1] / rn, 0.0)
        self.u = (self.r[1] * fw[2] - self.r[2] * fw[1], self.r[2] * fw[0] - self.r[0] * fw[2],
                  self.r[0] * fw[1] - self.r[1] * fw[0])
        self.f, self.k = f, scala

    def p(self, P):
        return (self.k * dot(P, self.r), self.k * dot(P, self.u))

    def linea(self, a, b, colore="nero", spessore=1.4, tratteggio=None):
        self.f._linea(self.p(a), self.p(b), colore, spessore, tratteggio)

    def poligono(self, punti, colore, opacita=0.12, bordo=None, spessore=1):
        poligono(self.f, [self.p(q) for q in punti], colore, opacita, bordo, spessore)

    def punto(self, P, etichetta=None, dx=6, dy=-6, colore="nero"):
        self.f.punto(self.p(P), etichetta, dx, dy, colore)

    def testo(self, P, t, dx=6, dy=-6, colore="nero", dimensione=14, corsivo=True):
        self.f.testo(self.p(P), t, dx, dy, colore, dimensione, corsivo)


def prosp(P, O0, d):
    """Prospettiva a quadro orizzontale: P = (x, y, z) -> punto del quadro."""
    k = d / (d - P[2])
    return (O0[0] + (P[0] - O0[0]) * k, O0[1] + (P[1] - O0[1]) * k)


def ribalta(O0, B, d, h, verso=1):
    """Ribaltamento della squadretta O O0 B (con lo spigolo BL alto h) sul quadro, intorno a O0B.
    Restituisce O*, L* e L' (incontro del raggio O*L* con la retta O0B)."""
    u = ((B[0] - O0[0]) / math.dist(O0, B), (B[1] - O0[1]) / math.dist(O0, B))
    n = (u[1] * verso, -u[0] * verso)
    Os = (O0[0] + n[0] * d, O0[1] + n[1] * d)
    Ls = (B[0] + n[0] * h, B[1] + n[1] * h)
    Lp = interseca(Os, Ls, O0, B)
    return Os, Ls, Lp


# =====================================================================
# 17a. Nello spazio: la squadretta in piedi sul quadro orizzontale
# =====================================================================
d3, h3 = 150.0, 60.0
O03 = (0.0, 0.0, 0.0)
E = (0.0, 0.0, d3)
B3 = (150.0, 40.0, 0.0)
L3 = (150.0, 40.0, h3)
Lp3 = (*prosp(L3, (0, 0), d3), 0.0)
# L' sta sulla retta O-L
t = d3 / (d3 - h3)
assert vicino(add(E, mul(sub(L3, E), t)), Lp3, 1e-6)
# ribaltamento intorno a O0B (verso il basso del foglio, cioe' verso y negativo)
u = (B3[0] / math.hypot(B3[0], B3[1]), B3[1] / math.hypot(B3[0], B3[1]))
nrib = (u[1], -u[0])
Os3 = (nrib[0] * d3, nrib[1] * d3, 0.0)
Ls3 = (B3[0] + nrib[0] * h3, B3[1] + nrib[1] * h3, 0.0)
assert vicino(interseca(Os3[:2], Ls3[:2], (0, 0), B3[:2]), Lp3[:2], 1e-6)

f = Figura(820, 420, 212, "Nello spazio: la squadretta O O₀ B in piedi sul quadro orizzontale", x0=330)
Sp = Spazio(f, (-0.55, -1.0, 0.62), 1.15)
xa, xb, ya, yb = -120, 290, -190, 150
Sp.poligono([(xa, ya, 0), (xb, ya, 0), (xb, yb, 0), (xa, yb, 0)], "#7fa6c9", 0.20, "#5d88b0", 1.2)
Sp.testo((xb, ya, 0), "quadro orizzontale = geometrale", dx=-250, dy=118, colore="#3f6b94", dimensione=13,
         corsivo=False)
# cerchio di distanza sul quadro (centro O0, raggio d)
pts = [(d3 * math.cos(math.radians(a)), d3 * math.sin(math.radians(a)), 0) for a in range(0, 361, 6)]
for a, b in zip(pts, pts[1:]):
    Sp.linea(a, b, "grigio", 0.9, "4,3")
# la squadretta in piedi: O, O0, B
Sp.poligono([E, O03, B3], "#d9a441", 0.30, "#b07d1a", 1.2)
Sp.linea(E, O03, "nero", 1.4)
Sp.testo((0, 0, d3 * 0.55), "d", dx=-16, dy=0)
Sp.linea(B3, L3, "rosso", 3)
Sp.testo((B3[0], B3[1], h3 * 0.5), "h", dx=8, dy=4, colore="rosso")
# raggio visivo da O per L fino al quadro
Sp.linea(E, Lp3, "verde", 1.4, "6,3")
Sp.linea(O03, Lp3, "nero", 1.0)
# la squadretta ribaltata sul quadro
Sp.poligono([Os3, O03, B3], "#d9a441", 0.12, "#b07d1a", 1.0)
Sp.linea(B3, Ls3, "rosso", 1.8, "5,3")
Sp.linea(Os3, Lp3, "verde", 1.0, "3,3")
# archi del ribaltamento (da O a O*, da L a L*)
for P, Q, R in ((E, Os3, d3), (L3, Ls3, h3)):
    c = O03 if P is E else B3
    arc = []
    for i in range(21):
        a = math.radians(90 * i / 20)
        arc.append(add(c, add(mul((0, 0, 1), R * math.cos(a)), mul((nrib[0], nrib[1], 0), R * math.sin(a)))))
    for a, b in zip(arc, arc[1:]):
        Sp.linea(a, b, "arancio", 1.0, "3,3")
Sp.punto(E, "O", dx=-20, dy=-4)
Sp.punto(O03, "O_0", dx=-26, dy=14)
Sp.punto(B3, "B", dx=6, dy=16)
Sp.punto(L3, "L", dx=8, dy=-4, colore="rosso")
Sp.punto(Lp3, "L′", dx=8, dy=-2, colore="verde")
Sp.punto(Os3, "O*", dx=-10, dy=18, colore="arancio")
Sp.punto(Ls3, "L*", dx=8, dy=14, colore="rosso")
f.nota(16, 384, "La squadretta O O₀ B è perpendicolare al quadro: un cateto è O₀B (sul quadro), l'altro è OO₀ (la distanza d). Contiene", 13)
f.nota(16, 402, "lo spigolo BL. Ribaltandola sul quadro intorno a O₀B, O va in O* e L in L*: il raggio O*L* incontra O₀B in L′.", 13)
f.salva(OUT + "17-quadro-orizzontale-spazio-squadretta.svg")

# =====================================================================
# 17b. Sul foglio: il ribaltamento della squadretta e L'
# =====================================================================
d, h = 170.0, 55.0
O0 = (0.0, 0.0)
B = (85.0, 52.0)
Os, Ls, Lp = ribalta(O0, B, d, h, 1)
assert vicino(Lp, prosp((B[0], B[1], h), O0, d), 1e-6)
assert math.dist(O0, Lp) < d                     # dentro il cerchio di distanza
print("17b", "O*", Os, "L*", Ls, "L'", Lp)

f = Figura(820, 470, 230, "Sul foglio: si ribalta la squadretta e si trova L′, la cima dello spigolo per B", x0=360)
arco(f, O0, d, 0, 360, "grigio", 1, "4,3")
f.testo((-d * 0.72, d * 0.72), "cerchio di distanza", dx=-120, dy=-4, colore="grigio", dimensione=12, corsivo=False)
# retta O0 B prolungata
f._linea(O0, (Lp[0] * 1.25, Lp[1] * 1.25), "nero", 1.0)
# la squadretta ribaltata
poligono(f, [O0, B, Os], "#d9a441", 0.18, "#b07d1a", 1.2)
ang_retto(f, O0, B, Os)
ang_retto(f, B, O0, Ls)
f._linea(B, Ls, "rosso", 2.4)
f.testo(((B[0] + Ls[0]) / 2, (B[1] + Ls[1]) / 2), "h", dx=8, dy=0, colore="rosso")
f.testo(((O0[0] + Os[0]) / 2, (O0[1] + Os[1]) / 2), "d", dx=-16, dy=4)
f._linea(Os, Lp, "verde", 1.4)
f.punto(O0, "O_0", dx=-28, dy=-4)
f.punto(B, "B", dx=-16, dy=-6)
f.punto(Os, "O*", dx=8, dy=12, colore="arancio")
f.punto(Ls, "L*", dx=8, dy=10, colore="rosso")
f.punto(Lp, "L′", dx=-26, dy=-6, colore="verde")
f.nota(16, 418, "1. Retta O₀B. 2. In O₀ la perpendicolare a O₀B, lunga d: O* (sta sul cerchio di distanza). 3. In B la perpendicolare,", 13)
f.nota(16, 436, "dalla stessa parte, lunga h: L*. 4. Il raggio O*L* incontra il prolungamento di O₀B in L′: la cima dello spigolo è più lontana da O₀.", 13)
f.salva(OUT + "17-quadro-orizzontale-ribaltamento-o-asterisco.svg")

# =====================================================================
# 17c. La parete AB: L' con il ribaltamento, N' con l'omotetia
# =====================================================================
A = (-70.0, 62.0)
Np = prosp((A[0], A[1], h), O0, d)
# costruzione: da L' la parallela ad AB, fino alla retta O0A
Np_c = interseca(Lp, (Lp[0] + B[0] - A[0], Lp[1] + B[1] - A[1]), O0, A)
assert vicino(Np, Np_c, 1e-6)
assert math.dist(O0, Np) < d

f = Figura(820, 470, 230, "La parete AB: L′ con il ribaltamento, N′ con l'omotetia di centro O₀", x0=380)
arco(f, O0, d, 0, 360, "grigio", 1, "4,3")
f._linea(O0, (Lp[0] * 1.2, Lp[1] * 1.2), "grigio", 0.9, "5,4")
f._linea(O0, (Np[0] * 1.2, Np[1] * 1.2), "grigio", 0.9, "5,4")
poligono(f, [O0, B, Os], "#d9a441", 0.10, "#b07d1a", 0.8)
f._linea(B, Ls, "rosso", 1.2, "4,3")
f._linea(Os, Lp, "verde", 1.0, "4,3")
# la parete in prospettiva: base AB (vera), cima N'L' (parallela), spigoli verticali verso O0
poligono(f, [A, B, Lp, Np], "#c0392b", 0.12, None)
f._linea(A, B, "nero", 2.4)
f._linea(Np, Lp, "rosso", 2.4)
f._linea(A, Np, "rosso", 2.0)
f._linea(B, Lp, "rosso", 2.0)
f.punto(O0, "O_0", dx=-28, dy=-4)
f.punto(Os, "O*", dx=8, dy=12, colore="arancio")
f.punto(Ls, "L*", dx=8, dy=10, colore="rosso")
f.punto(A, "A", dx=-6, dy=18)
f.punto(B, "B", dx=4, dy=18)
f.punto(Lp, "L′", dx=-4, dy=-12, colore="rosso")
f.punto(Np, "N′", dx=-26, dy=-6, colore="rosso")
f.nota(16, 418, "La base AB sta sul quadro: resta in vera grandezza. L′ si trova con il ribaltamento della squadretta. N′ no: è un'omotetia di", 13)
f.nota(16, 436, "centro O₀ e asse all'infinito, quindi N′L′ è parallelo ad AB. Da L′ la parallela ad AB fino alla retta O₀A: lì c'è N′.", 13)
f.salva(OUT + "17-quadro-orizzontale-parete-omotetia.svg")

# =====================================================================
# 17d. La pianta rettangolare e il solido
# =====================================================================
d, h = 170.0, 35.0
base = [(-105.0, -80.0), (-35.0, -80.0), (-35.0, -25.0), (-105.0, -25.0)]   # A B C D
top = [prosp((x, y, h), O0, d) for x, y in base]                             # E F G H
for p in top:
    assert math.dist(O0, p) < d
# controllo omotetia: i lati in alto sono paralleli a quelli in basso
for i in range(4):
    a, b = base[i], base[(i + 1) % 4]
    p, q = top[i], top[(i + 1) % 4]
    assert abs((b[0] - a[0]) * (q[1] - p[1]) - (b[1] - a[1]) * (q[0] - p[0])) < 1e-6
Os, Fs, Fp = ribalta(O0, base[1], d, h, -1)
assert vicino(Fp, top[1], 1e-6)


def faccia_vista(i):
    """La faccia laterale sul lato i-(i+1) si vede se O0 sta dalla parte esterna del lato."""
    a, b = base[i], base[(i + 1) % 4]
    c = (sum(p[0] for p in base) / 4, sum(p[1] for p in base) / 4)
    cr = lambda p: (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])
    return cr(O0) * cr(c) < 0


viste = [faccia_vista(i) for i in range(4)]
f = Figura(820, 470, 222, "La pianta rettangolare: il solido con un solo ribaltamento e l'omotetia di centro O₀", x0=400)
arco(f, O0, d, 0, 360, "grigio", 1, "4,3")
for p in top:
    f._linea(O0, p, "grigio", 0.8, "3,3")
poligono(f, [O0, base[1], Os], "#d9a441", 0.10, "#b07d1a", 0.8)
f._linea(base[1], Fs, "rosso", 1.2, "4,3")
f._linea(Os, Fp, "verde", 1.0, "4,3")
for i in range(4):
    a, b = base[i], base[(i + 1) % 4]
    p, q = top[i], top[(i + 1) % 4]
    if viste[i]:
        poligono(f, [a, b, q, p], "#c0392b", 0.10)
    f._linea(a, b, "nero", 2.0 if viste[i] else 1.2, None if viste[i] else "5,4")
    f._linea(p, q, "rosso", 2.2)
for i in range(4):
    vista = viste[i] or viste[i - 1]
    f._linea(base[i], top[i], "rosso", 2.0 if vista else 1.2, None if vista else "5,4")
def fuori(P, r, verso=1):
    ux, uy = (P[0] - O0[0]) / math.dist(P, O0), (P[1] - O0[1]) / math.dist(P, O0)
    return (verso * r * ux - 6, -verso * r * uy + 5)


for P, n in zip(base, "ABCD"):
    dx, dy = fuori(P, 14, -1)
    f.punto(P, n, dx=dx, dy=dy)
for P, n in zip(top, ("E′", "F′", "G′", "H′")):
    dx, dy = fuori(P, 16)
    f.punto(P, n, dx=dx, dy=dy, colore="rosso")
f.punto(O0, "O_0", dx=8, dy=-6)
f.punto(Os, "O*", dx=8, dy=14, colore="arancio")
f.punto(Fs, "F*", dx=6, dy=16, colore="rosso")
f.nota(16, 418, "La pianta ABCD è in scala, sul quadro. Il ribaltamento della squadretta O₀B dà F′; poi da F′ le parallele ai lati della pianta,", 13)
f.nota(16, 436, "fino alle rette che escono da O₀, danno E′, G′, H′. La faccia superiore è più grande: l'occhio guarda dall'alto e la vede tutta.", 13)
f.salva(OUT + "17-quadro-orizzontale-pianta-rettangolare.svg")
print("ok")
