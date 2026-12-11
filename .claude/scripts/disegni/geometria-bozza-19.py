"""Schemi per la bozza di geometria descrittiva del 10 dicembre (19-...).

Gli schemi della sbobina (geometria-19.py) si riusano cosi' come sono; qui ci sono:
- b19-spazio-ribaltamento-di-o: nello spazio, perche' O* sta sulla semicirconferenza di diametro Fz-H e
  perche' O0O* e' la distanza principale d (il triangolo O-H-Fz, retto in O, ribaltato sul quadro intorno a Fz-H);
- b19-cavaliera-militare-direzione-di-affinita: l'errore dell'esonero. Nella cavaliera militare ogni piano
  ribaltato (xz oppure yz) ha la sua direzione di affinita', trovata con l'uguaglianza U*z = U (unita' vera).

Quadro inclinato: X a destra, Y profondita', Z quota; occhio E, quadro per G0 inclinato di t (come
geometria-18.py). Ogni punto e' calcolato in 3D; le proprieta' usate nel testo sono controllate con assert.

Ogni volta che si cambia un disegno alzare VER (Obsidian non ricarica le immagini con lo stesso nome),
cancellare i vecchi SVG e aggiornare gli embed nella bozza.
Usa disegni_monge.py senza modificarlo.
"""
import math
import sys

sys.path.insert(0, "/Users/nadia/Documents/GitHub/nadia-secondbrain/.claude/scripts")
from disegni_monge import Figura, interseca, COLORI

OUT = "/Users/nadia/Documents/GitHub/nadia-secondbrain/anno-1/semestre-1/geometria-descrittiva/bozze/img/"
VER = ""


def nome(n):
    return OUT + n + VER + ".svg"


def poligono(f, punti, colore, opacita=0.15, bordo=None, spessore=1.2):
    pts = " ".join("{:.1f},{:.1f}".format(*f._s(p)) for p in punti)
    c = COLORI.get(colore, colore)
    b = f' stroke="{COLORI.get(bordo, bordo)}" stroke-width="{spessore}"' if bordo else ' stroke="none"'
    f.parti.append(f'<polygon points="{pts}" fill="{c}" fill-opacity="{opacita}"{b}/>')


def arco(f, c, r, a0, a1, colore="grigio", spessore=1, tratteggio="4,3", n=80):
    pts = []
    for i in range(n + 1):
        a = math.radians(a0 + (a1 - a0) * i / n)
        pts.append(f._s((c[0] + r * math.cos(a), c[1] + r * math.sin(a))))
    dd = "M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    dash = f' stroke-dasharray="{tratteggio}"' if tratteggio else ""
    f.parti.append(f'<path d="{dd}" fill="none" stroke="{COLORI.get(colore, colore)}" '
                   f'stroke-width="{spessore}"{dash}/>')


def sub(a, b): return tuple(x - y for x, y in zip(a, b))
def add(a, b): return tuple(x + y for x, y in zip(a, b))
def mul(a, k): return tuple(x * k for x in a)
def dot(a, b): return sum(x * y for x, y in zip(a, b))
def cross(a, b): return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])
def unit(a): return mul(a, 1 / math.sqrt(dot(a, a)))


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

    def polilinea(self, punti, colore="nero", spessore=1.2, tratteggio=None):
        for a, b in zip(punti, punti[1:]):
            self.linea(a, b, colore, spessore, tratteggio)


# =============================================================================================
# 1. Nello spazio: il triangolo O-H-Fz, retto in O, ribaltato sul quadro intorno a Fz-H
# =============================================================================================
hE, Dq, t = 150.0, 100.0, math.radians(40)
E = (0.0, 0.0, hE)
G0 = (0.0, Dq, 0.0)
ex = (1.0, 0.0, 0.0)
w = (0.0, math.sin(t), math.cos(t))            # "su" del quadro: la parte alta si allontana
nq = cross(ex, w)
Q = lambda x, b: add(G0, add(mul(ex, x), mul(w, b)))


def sul_quadro(P, v):
    lam = dot(nq, sub(G0, P)) / dot(nq, v)
    return add(P, mul(v, lam))


Fz3 = sul_quadro(E, (0, 0, -1))                 # la verticale per O incontra il quadro sotto il geometrale
H3 = sul_quadro(E, (0, 1, 0))                   # l'orizzontale per O, nel piano verticale di O0: H sull'orizzonte
O03 = sub(E, mul(nq, dot(sub(E, G0), nq)))     # piede della perpendicolare da O al quadro
d = math.dist(E, O03)
assert abs(dot(sub(Fz3, E), sub(H3, E))) < 1e-9          # angolo retto in O
assert abs(math.dist(O03, Fz3) + math.dist(O03, H3) - math.dist(Fz3, H3)) < 1e-6   # O0 sta su Fz-H
Os3 = add(O03, mul(ex, -d))                     # O* (ribaltato a sinistra, come nella sbobina)
assert abs(math.dist(Os3, Fz3) - math.dist(E, Fz3)) < 1e-9 and abs(math.dist(Os3, H3) - math.dist(E, H3)) < 1e-9
yo = dot(sub(H3, G0), w)                        # quota dell'orizzonte sul quadro
bz = dot(sub(Fz3, G0), w)

f = Figura(800, 600, 330, "Nello spazio: il triangolo O H Fz, retto in O, si ribalta sul quadro intorno a FzH", x0=470)
Sp = Spazio(f, (-0.8, -1.0, 0.45), 1.25)
xa, xb = -175, 120
Sp.poligono([(xa, -30, 0), (xb, -30, 0), (xb, 230, 0), (xa, 230, 0)], "#c9b98f", 0.16, "#b5a77f")
Sp.testo((xb, -30, 0), "geometrale", dx=-70, dy=18, colore="#8a7a4f", dimensione=13, corsivo=False)
Sp.poligono([Q(xa, 0), Q(xb, 0), Q(xb, yo + 30), Q(xa, yo + 30)], "#7fa6c9", 0.2, "#5d88b0", 1.2)
Sp.poligono([Q(xa, bz - 15), Q(xb, bz - 15), Q(xb, 0), Q(xa, 0)], "#7fa6c9", 0.07, "#5d88b0", 0.8)
Sp.testo(Q(xb, yo + 30), "quadro inclinato", dx=-40, dy=-8, colore="#3f6b94", dimensione=13, corsivo=False)
Sp.linea(Q(xa, 0), Q(xb, 0), "nero", 2)
Sp.testo(Q(xb, 0), "fondamentale", dx=8, dy=4, dimensione=12, corsivo=False)
Sp.linea(Q(xa, yo), Q(xb, yo), "nero", 2)
Sp.testo(Q(xb, yo), "orizzonte", dx=8, dy=4, dimensione=12, corsivo=False)
# la retta Fz-H sul quadro (la "mezzeria")
Sp.linea(Fz3, H3, "blu", 1.4)
# il triangolo nello spazio, nel piano verticale per O
Sp.poligono([E, H3, Fz3], "verde", 0.10, "verde", 1.6)
Sp.linea(E, O03, "nero", 1.2, "6,4")
Sp.linea((0, 0, 0), E, "grigio", 2.5)
# il triangolo ribaltato sul quadro
Sp.poligono([Os3, H3, Fz3], "arancio", 0.14, "arancio", 1.6)
Sp.linea(O03, Os3, "arancio", 2.6)
# l'arco descritto da O intorno all'asse Fz-H (centro O0, raggio d)
pts = [add(O03, add(mul(sub(E, O03), math.cos(math.radians(a))), mul(ex, -d * math.sin(math.radians(a)))))
       for a in range(0, 91, 3)]
Sp.polilinea(pts, "arancio", 1.2, "5,3")
Sp.punto(E, "O", dx=-6, dy=-10)
Sp.punto(H3, "H", dx=8, dy=-6, colore="blu")
Sp.punto(Fz3, "F_z", dx=8, dy=10, colore="viola")
Sp.punto(O03, "O_0", dx=8, dy=14, colore="blu")
Sp.punto(Os3, "O*", dx=-30, dy=-6, colore="arancio")
Sp.testo(mul(add(O03, Os3), 0.5), "d", dx=-4, dy=18, colore="arancio")
Sp.testo(mul(add(E, O03), 0.5), "d", dx=6, dy=0, colore="nero")
f.nota(16, 560, "O H è orizzontale e O Fz è verticale: l'angolo in O è retto. Ruotando il triangolo intorno a FzH fino al quadro,", 13)
f.nota(16, 578, "O va in O*: l'angolo resta retto (O* sta sulla semicirconferenza di diametro FzH) e O₀O* = O₀O = d.", 13)
f.salva(nome("b19-spazio-ribaltamento-di-o"))

# =============================================================================================
# 2. Cavaliera militare: ogni piano ribaltato ha la sua direzione di affinita'
# =============================================================================================
u = 70.0                                        # unita' vera (la pianta e' in vera forma)
ax = math.radians(-30)                          # asse x
ay = math.radians(-120)                         # asse y (perpendicolare a x)
vx, vy = (math.cos(ax), math.sin(ax)), (math.cos(ay), math.sin(ay))
vz = (0.0, 1.0)                                 # asse z' (dato)
uz = 0.8 * u                                    # unita' sull'asse z' (data)
O = (0.0, 0.0)
Ux = mul(vx, u)
Uy = mul(vy, u)
Uzp = mul(vz, uz)
# piano xz ribaltato intorno a x: z* perpendicolare a x, dalla parte opposta alla pianta
zs = (-vx[1], vx[0])
if zs[1] < 0:
    zs = mul(zs, -1)
Uzs = mul(zs, u)                                # U*z = U: l'uguaglianza che determina la direzione
dir_xz = unit(sub(Uzp, Uzs))
# piano yz ribaltato intorno a y
zss = (vy[1], -vy[0])
if zss[1] < 0:
    zss = mul(zss, -1)
Uzss = mul(zss, u)
dir_yz = unit(sub(Uzp, Uzss))
assert abs(dir_xz[0] * dir_yz[1] - dir_xz[1] * dir_yz[0]) > 0.1    # le due direzioni sono diverse


def immagine(P_star, asse_v, zrib, direzione):
    """Punto del prospetto ribaltato -> punto assonometrico: piede sull'asse fisso, poi parallela a z' e alla direzione."""
    k = dot(P_star, asse_v)                     # coordinata lungo l'asse (x o y)
    piede = mul(asse_v, k)
    return interseca(piede, add(piede, vz), P_star, add(P_star, direzione))


# un prospetto rettangolare sul piano xz: larghezza 2,5 u lungo x, altezza 1,6 u
Ws, Hs = 2.5 * u, 1.6 * u
Pr = [mul(vx, 0), mul(vx, Ws), add(mul(vx, Ws), mul(zs, Hs)), mul(zs, Hs)]
Pa = [immagine(p, vx, zs, dir_xz) for p in Pr]
# controllo: l'immagine e' quella giusta (altezza sull'asse z' = Hs * uz / u)
assert abs(math.dist(Pa[3], O) - Hs * uz / u) < 1e-6 and abs(math.dist(Pa[2], Pa[1]) - Hs * uz / u) < 1e-6
# l'errore: lo stesso prospetto del piano yz costruito con la direzione del piano xz
Pr2 = [mul(vy, 0), mul(vy, 1.6 * u), add(mul(vy, 1.6 * u), mul(zss, Hs)), mul(zss, Hs)]
Pa2 = [immagine(p, vy, zss, dir_yz) for p in Pr2]
Pa2_err = [immagine(p, vy, zss, dir_xz) for p in Pr2]
assert abs(math.dist(Pa2[3], O) - Hs * uz / u) < 1e-6
assert abs(math.dist(Pa2_err[3], O) - Hs * uz / u) > 5         # con la direzione sbagliata l'altezza non torna

f = Figura(820, 600, 330, "Cavaliera militare: ogni piano ribaltato ha la sua direzione di affinità", x0=420)
# assi
f._linea(O, mul(vx, 330), "nero", 1.4)
f._linea(O, mul(vy, 200), "nero", 1.4)
f._linea(O, mul(vz, 230), "nero", 1.4)
f.testo(mul(vx, 330), "x′", dx=6, dy=4)
f.testo(mul(vy, 200), "y′", dx=-16, dy=12)
f.testo(mul(vz, 230), "z′", dx=6, dy=0)
# pianta (vera forma) solo accennata
poligono(f, [O, mul(vx, Ws), add(mul(vx, Ws), mul(vy, 1.6 * u)), mul(vy, 1.6 * u)], "blu", 0.06, "blu", 0.8)
# z* e z** ribaltati
f._linea(O, mul(zs, 260), "verde", 1.2, "6,4")
f._linea(O, mul(zss, 260), "arancio", 1.2, "6,4")
f.testo(mul(zs, 260), "z* (piano xz ribaltato)", dx=6, dy=0, colore="verde", dimensione=12, corsivo=False)
f.testo(mul(zss, 260), "z** (piano yz ribaltato)", dx=-150, dy=0, colore="arancio", dimensione=12, corsivo=False)
# unita' e uguaglianze (archi di centro O)
f.punto(Ux, "U_x", dx=4, dy=16)
f.punto(Uy, "U_y", dx=-26, dy=6)
f.punto(Uzp, "U′_z", dx=-34, dy=-8)
arco(f, O, u, math.degrees(ax), math.degrees(math.atan2(zs[1], zs[0])), "verde", 1.0, "3,3")
arco(f, O, u, math.degrees(math.atan2(zss[1], zss[0])), math.degrees(ay) + 360, "arancio", 1.0, "3,3")
f.punto(Uzs, "U*_z", dx=10, dy=6, colore="verde")
f.punto(Uzss, "U**_z", dx=-46, dy=-6, colore="arancio")
f._linea(Uzs, Uzp, "verde", 2.2)
f._linea(Uzss, Uzp, "arancio", 2.2)
# prospetto ribaltato e prospetto assonometrico (piano xz)
poligono(f, Pr, "verde", 0.10, "verde", 1.4)
poligono(f, Pa, "rosso", 0.14, "rosso", 2)
for a, b in zip(Pr[2:], Pa[2:]):
    f._linea(a, b, "verde", 1, "4,3")
f.testo(Pr[2], "prospetto ribaltato", dx=6, dy=-4, colore="verde", dimensione=12, corsivo=False)
f.testo(Pa[2], "prospetto in assonometria", dx=8, dy=14, colore="rosso", dimensione=12, corsivo=False)
f.nota(14, 575, "Uguaglianza: U*z = Ux (arco di centro O), perché nello spazio le unità sono uguali sui tre assi. U*z U′z è la direzione", 13)
f.nota(14, 593, "di affinità del piano xz. Per il piano yz si ribalta z dall'altra parte (U**z) e si trova un'altra direzione: non si scambiano.", 13)
f.salva(nome("b19-cavaliera-militare-direzione-di-affinita"))
print("ok", d)
