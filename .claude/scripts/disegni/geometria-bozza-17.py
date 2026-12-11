"""Schemi per la bozza di geometria descrittiva del 1 dicembre (17-la-prospettiva-a-quadro-orizzontale).

Lo schema della squadretta nello spazio della sbobina (geometria-17.py) si riusa cosi' com'e'; qui ci sono:
- b17-spazio-solido-quadro-orizzontale: nello spazio, un parallelepipedo sul quadro orizzontale, i raggi
  visivi e la sua prospettiva sul quadro (le verticali vanno verso O0, la faccia in alto cresce);
- b17-di-lato-perche-cresce: la squadretta vista di lato, cioe' in vera forma (triangoli simili);
- b17-passo-1 ... b17-passo-4: la costruzione passo per passo (pianta e cerchio, O*, F*, omotetia);
- b17-esercizio-parallelepipedo: l'esercizio-tipo risolto, in centimetri (1 cm = 20 px).

Modello: il quadro e' orizzontale e coincide con il geometrale (z = 0); l'occhio sta alla distanza d sopra O0.
Un punto P = (x, y, z) va in O0 + (P - O0) * d / (d - z). Le costruzioni sono controllate con assert.

Ogni volta che si cambia un disegno alzare VER (Obsidian non ricarica le immagini con lo stesso nome),
cancellare i vecchi SVG e aggiornare gli embed nella bozza.

Usa disegni_monge.py senza modificarlo.
"""
import math
import sys

sys.path.insert(0, "/Users/nadia/Documents/GitHub/nadia-secondbrain/.claude/scripts")
from disegni_monge import Figura, interseca, COLORI

OUT = "/Users/nadia/Documents/GitHub/nadia-secondbrain/anno-1/semestre-1/geometria-descrittiva/bozze/img/"
VER = ""          # suffisso di versione per i nomi dei file (es. "-v2")


def nome(n):
    return OUT + n + VER + ".svg"


def vicino(p, q, tol=0.01):
    return math.dist(p, q) < tol


def arco(f, c, r, a0, a1, colore="grigio", spessore=1, tratteggio="4,3", n=90):
    pts = []
    for i in range(n + 1):
        a = math.radians(a0 + (a1 - a0) * i / n)
        pts.append(f._s((c[0] + r * math.cos(a), c[1] + r * math.sin(a))))
    dd = "M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    dash = f' stroke-dasharray="{tratteggio}"' if tratteggio else ""
    f.parti.append(f'<path d="{dd}" fill="none" stroke="{COLORI.get(colore, colore)}" '
                   f'stroke-width="{spessore}"{dash}/>')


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


O0 = (0.0, 0.0)


def prosp(P, d):
    k = d / (d - P[2])
    return (O0[0] + (P[0] - O0[0]) * k, O0[1] + (P[1] - O0[1]) * k)


def ribalta(B, d, h, verso=1):
    u = ((B[0] - O0[0]) / math.dist(O0, B), (B[1] - O0[1]) / math.dist(O0, B))
    n = (u[1] * verso, -u[0] * verso)
    Os = (O0[0] + n[0] * d, O0[1] + n[1] * d)
    Ls = (B[0] + n[0] * h, B[1] + n[1] * h)
    return Os, Ls, interseca(Os, Ls, O0, B)


def facce_viste(base):
    c = (sum(p[0] for p in base) / 4, sum(p[1] for p in base) / 4)
    out = []
    for i in range(4):
        a, b = base[i], base[(i + 1) % 4]
        cr = lambda p: (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])
        out.append(cr(O0) * cr(c) < 0)
    return out


def fuori(P, r, verso=1):
    ux, uy = (P[0] - O0[0]) / math.dist(P, O0), (P[1] - O0[1]) / math.dist(P, O0)
    return (verso * r * ux - 6, -verso * r * uy + 5)


# =====================================================================
# Nello spazio: il parallelepipedo sul quadro orizzontale e la sua prospettiva
# =====================================================================
d3, H3 = 200.0, 45.0
base3 = [(-110.0, -80.0), (-40.0, -80.0), (-40.0, -30.0), (-110.0, -30.0)]
top3 = [prosp((x, y, H3), d3) for x, y in base3]
E = (0.0, 0.0, d3)
for (x, y), q in zip(base3, top3):
    # il raggio visivo dall'occhio per la cima arriva proprio nel punto calcolato
    t = d3 / (d3 - H3)
    assert vicino(add(E, mul(sub((x, y, H3), E), t))[:2], q, 1e-6)

f = Figura(820, 440, 250, "Nello spazio: il solido sul quadro orizzontale e la sua prospettiva", x0=470)
Sp = Spazio(f, (0.42, -1.0, 0.85), 1.25)
xa, xb, ya, yb = -230, 90, -170, 80
Sp.poligono([(xa, ya, 0), (xb, ya, 0), (xb, yb, 0), (xa, yb, 0)], "#7fa6c9", 0.18, "#5d88b0", 1.2)
Sp.testo((xa, ya, 0), "quadro orizzontale = geometrale", dx=0, dy=22, colore="#3f6b94", dimensione=13,
         corsivo=False)
# la prospettiva sul quadro: base (coincide con la pianta), cima ingrandita, spigoli verso O0
viste3 = facce_viste(base3)
Q = lambda p: (p[0], p[1], 0.0)
for i in range(4):
    a, b = base3[i], base3[(i + 1) % 4]
    p, q = top3[i], top3[(i + 1) % 4]
    if viste3[i]:
        Sp.poligono([Q(a), Q(b), Q(q), Q(p)], "#c0392b", 0.18)
    Sp.linea(Q(p), Q(q), "rosso", 2.0)
for i in range(4):
    Sp.linea(Q(base3[i]), Q(top3[i]), "rosso", 1.6)
    Sp.linea(Q(O0), Q(base3[i]), "grigio", 0.8, "3,3")
# raggi visivi dall'occhio per le cime
for (x, y), q in zip(base3, top3):
    Sp.linea(E, Q(q), "verde", 0.9, "5,3")
# il solido vero
for i in range(4):
    a, b = base3[i], base3[(i + 1) % 4]
    Sp.linea((a[0], a[1], 0), (b[0], b[1], 0), "nero", 1.8)
    Sp.linea((a[0], a[1], H3), (b[0], b[1], H3), "nero", 1.8)
    Sp.linea((a[0], a[1], 0), (a[0], a[1], H3), "nero", 1.8)
Sp.poligono([(x, y, H3) for x, y in base3], "#555555", 0.10)
Sp.linea(E, Q(O0), "nero", 1.2, "6,4")
Sp.punto(E, "O", dx=8, dy=-4)
Sp.punto(Q(O0), "O_0", dx=8, dy=14)
Sp.testo((0, 0, d3 * 0.5), "d", dx=6, dy=0)
Sp.testo((base3[3][0], base3[3][1], H3), "solido", dx=-40, dy=-10, dimensione=12, corsivo=False)
Sp.testo(Q(top3[0]), "prospettiva", dx=-30, dy=20, colore="rosso", dimensione=12, corsivo=False)
f.nota(16, 404, "Il solido (nero) sta sul quadro. I raggi dall'occhio O per le cime arrivano sul quadro più lontano da O₀: la faccia in alto", 13)
f.nota(16, 422, "in prospettiva (rosso) è più grande della pianta, e gli spigoli verticali sono segmenti sulle rette che escono da O₀.", 13)
f.salva(nome("b17-spazio-solido-quadro-orizzontale"))

# =====================================================================
# Di lato: la squadretta in vera forma (perche' la cima cresce)
# =====================================================================
d, h, b = 210.0, 75.0, 190.0
Lp_x = b * d / (d - h)
f = Figura(820, 320, 240, "Di lato: la squadretta O O₀ B vista nel suo piano, cioè in vera forma", x0=150)
f._linea((-120, 0), (640, 0), "nero", 1.8)
f.testo((640, 0), "quadro (= geometrale)", dx=-150, dy=-8, dimensione=12, corsivo=False)
poligono(f, [(0, 0), (0, d), (b, 0)], "#d9a441", 0.18, "#b07d1a", 1.2)
f._linea((0, 0), (0, d), "nero", 1.6)
f._linea((b, 0), (b, h), "rosso", 3)
f._linea((0, d), (Lp_x, 0), "verde", 1.6)
ang_retto(f, (0, 0), (1, 0), (0, 1))
ang_retto(f, (b, 0), (0, 0), (b, 1))
f.punto((0, d), "O", dx=-20, dy=0)
f.punto((0, 0), "O_0", dx=-26, dy=18)
f.punto((b, 0), "B", dx=-6, dy=18)
f.punto((b, h), "L", dx=8, dy=-4, colore="rosso")
f.punto((Lp_x, 0), "L′", dx=-4, dy=18, colore="verde")
f.testo((0, d / 2), "d", dx=-16, dy=4)
f.testo((b, h / 2), "h", dx=8, dy=4, colore="rosso")
f.testo((b / 2, 0), "O₀B", dx=-14, dy=18, dimensione=13)
f.nota(16, 290, "Il raggio da O per L arriva sul quadro in L′, oltre B: la cima dello spigolo in prospettiva è più lontana da O₀ del piede.", 13)
f.nota(16, 308, "Ribaltare la squadretta sul foglio vuol dire disegnarla così, in vera forma: O diventa O*, L diventa L*.", 13)
f.salva(nome("b17-di-lato-perche-cresce"))

# =====================================================================
# Passo per passo
# =====================================================================
dP, hP = 170.0, 38.0
baseP = [(-105.0, -72.0), (-40.0, -72.0), (-40.0, -25.0), (-105.0, -25.0)]   # A B C D
topP = [prosp((x, y, hP), dP) for x, y in baseP]                            # E F G H
for p in topP:
    assert math.dist(O0, p) < dP
OsP, FsP, FpP = ribalta(baseP[1], dP, hP, -1)
assert vicino(FpP, topP[1], 1e-6)
# costruzione con le parallele
Ep = interseca(FpP, (FpP[0] + 1, FpP[1]), O0, baseP[0])
Gp = interseca(FpP, (FpP[0], FpP[1] + 1), O0, baseP[2])
Hp = interseca(Ep, (Ep[0], Ep[1] + 1), O0, baseP[3])
assert vicino(Ep, topP[0], 1e-6) and vicino(Gp, topP[2], 1e-6) and vicino(Hp, topP[3], 1e-6)
vistaP = facce_viste(baseP)

TITOLI = {
    1: "Passo 1 · La pianta in scala, O₀ e il cerchio di distanza",
    2: "Passo 2 · La squadretta ribaltata: O* sulla perpendicolare a O₀B",
    3: "Passo 3 · L'altezza ribaltata in B: F*, e il raggio O*F* che dà F′",
    4: "Passo 4 · L'omotetia di centro O₀: E′, G′, H′ con le parallele",
}
NOTE = {
    1: ("La pianta ABCD si disegna in scala, così com'è: sta sul quadro. Si fissa O₀, il piede della perpendicolare dall'occhio,",
        "e si traccia il cerchio di distanza, di centro O₀ e raggio d. Il disegno deve restare dentro il cerchio."),
    2: ("Si sceglie uno spigolo, quello per B, e si traccia la retta O₀B. In O₀ si manda la perpendicolare a O₀B e si stacca d:",
        "è O*, sul cerchio di distanza. Il triangolo O₀ B O* è la squadretta ribaltata sul foglio."),
    3: ("In B si manda la perpendicolare a O₀B, dalla stessa parte di O*, e si stacca l'altezza vera h: è F*. Il raggio O*F*",
        "incontra il prolungamento di O₀B in F′: è la cima dello spigolo per B in prospettiva."),
    4: ("Da F′ le parallele ad AB e a BC fino alle rette O₀A e O₀C: E′ e G′. Da E′ la parallela a BC fino a O₀D: H′.",
        "Si ripassano gli spigoli visti; quelli nascosti (dietro la faccia superiore) si tratteggiano."),
}
for passo in (1, 2, 3, 4):
    f = Figura(820, 450, 215, TITOLI[passo], x0=400)
    arco(f, O0, dP, 0, 360, "grigio", 1, "4,3")
    f.punto(O0, "O_0", dx=8, dy=-8)
    if passo == 1:
        f.testo((dP * 0.7, dP * 0.72), "cerchio di distanza", dx=6, dy=-4, colore="grigio", dimensione=12,
                corsivo=False)
        f._linea(O0, (dP, 0), "grigio", 0.9)
        f.testo((dP / 2, 0), "d", dx=-4, dy=-6)
    if passo >= 2:
        f._linea(O0, (FpP[0] * 1.15, FpP[1] * 1.15), "nero" if passo < 4 else "grigio", 1.0 if passo < 4 else 0.8,
                 None if passo < 4 else "3,3")
        poligono(f, [O0, baseP[1], OsP], "#d9a441", 0.20 if passo == 2 else 0.08, "#b07d1a", 1.2 if passo == 2 else 0.8)
        if passo == 2:
            ang_retto(f, O0, baseP[1], OsP)
            f.testo(((O0[0] + OsP[0]) / 2, (O0[1] + OsP[1]) / 2), "d", dx=-4, dy=-8)
        f.punto(OsP, "O*", dx=8, dy=14, colore="arancio")
    if passo >= 3:
        f._linea(baseP[1], FsP, "rosso", 2.4 if passo == 3 else 1.2, None if passo == 3 else "4,3")
        f._linea(OsP, FpP, "verde", 1.4 if passo == 3 else 1.0, None if passo == 3 else "4,3")
        if passo == 3:
            ang_retto(f, baseP[1], O0, FsP)
            f.testo(((baseP[1][0] + FsP[0]) / 2, (baseP[1][1] + FsP[1]) / 2), "h", dx=-2, dy=18, colore="rosso")
        f.punto(FsP, "F*", dx=6, dy=16, colore="rosso")
        dx, dy = fuori(FpP, 16)
        f.punto(FpP, "F′", dx=dx, dy=dy, colore="rosso")
    if passo == 4:
        for p in topP:
            f._linea(O0, p, "grigio", 0.8, "3,3")
        f._linea(FpP, Ep, "grigio", 0.8, "3,3")
        for i in range(4):
            a, bb = baseP[i], baseP[(i + 1) % 4]
            p, q = topP[i], topP[(i + 1) % 4]
            if vistaP[i]:
                poligono(f, [a, bb, q, p], "#c0392b", 0.12)
            f._linea(p, q, "rosso", 2.2)
        for i in range(4):
            v = vistaP[i] or vistaP[i - 1]
            f._linea(baseP[i], topP[i], "rosso", 2.0 if v else 1.2, None if v else "5,4")
        for P, n in zip(topP, ("E′", "F′", "G′", "H′")):
            if n != "F′":
                dx, dy = fuori(P, 16)
                f.punto(P, n, dx=dx, dy=dy, colore="rosso")
    for i in range(4):
        a, bb = baseP[i], baseP[(i + 1) % 4]
        if passo == 4 and not vistaP[i]:
            f._linea(a, bb, "nero", 1.2, "5,4")
        else:
            f._linea(a, bb, "nero", 2.0)
    for P, n in zip(baseP, "ABCD"):
        dx, dy = fuori(P, 14, -1)
        f.punto(P, n, dx=dx, dy=dy)
    f.nota(16, 414, NOTE[passo][0], 13)
    f.nota(16, 432, NOTE[passo][1], 13)
    f.salva(nome(f"b17-passo-{passo}"))

# =====================================================================
# Esercizio-tipo risolto (centimetri; 1 cm = 20 px)
# =====================================================================
K = 20.0
dE, hE = 10.0, 2.0
baseE = [(-6.0, -3.5), (-2.0, -3.5), (-2.0, -0.5), (-6.0, -0.5)]       # A B C D in cm, O0 nell'origine
topE = [prosp((x, y, hE), dE) for x, y in baseE]
k = dE / (dE - hE)
assert abs(k - 1.25) < 1e-9
assert abs(math.dist(topE[0], topE[1]) - 5.0) < 1e-9 and abs(math.dist(topE[1], topE[2]) - 3.75) < 1e-9
for p in topE:
    assert math.dist(O0, p) < dE
OsE, FsE, FpE = ribalta(baseE[1], dE, hE, -1)
assert vicino(FpE, topE[1], 1e-9)
print("esercizio: k", k, "F'", FpE, "E'F'", math.dist(topE[0], topE[1]), "F'G'", math.dist(topE[1], topE[2]),
      "O*", OsE)
s = lambda p: (p[0] * K, p[1] * K)
vistaE = facce_viste(baseE)
f = Figura(820, 480, 236, "Esercizio · Il parallelepipedo a quadro orizzontale (d = 10 cm, h = 2 cm)", x0=420)
arco(f, O0, dE * K, 0, 360, "grigio", 1, "4,3")
f._linea(O0, s((FpE[0] * 1.12, FpE[1] * 1.12)), "grigio", 0.9)
poligono(f, [O0, s(baseE[1]), s(OsE)], "#d9a441", 0.10, "#b07d1a", 0.8)
f._linea(s(baseE[1]), s(FsE), "rosso", 1.2, "4,3")
f._linea(s(OsE), s(FpE), "verde", 1.0, "4,3")
for p in topE:
    f._linea(O0, s(p), "grigio", 0.8, "3,3")
for i in range(4):
    a, bb = baseE[i], baseE[(i + 1) % 4]
    p, q = topE[i], topE[(i + 1) % 4]
    if vistaE[i]:
        poligono(f, [s(a), s(bb), s(q), s(p)], "#c0392b", 0.12)
    f._linea(s(a), s(bb), "nero", 2.0 if vistaE[i] else 1.2, None if vistaE[i] else "5,4")
    f._linea(s(p), s(q), "rosso", 2.2)
for i in range(4):
    v = vistaE[i] or vistaE[i - 1]
    f._linea(s(baseE[i]), s(topE[i]), "rosso", 2.0 if v else 1.2, None if v else "5,4")
for P, n in zip(baseE, "ABCD"):
    dx, dy = fuori(P, 14, -1)
    f.punto(s(P), n, dx=dx, dy=dy)
for P, n in zip(topE, ("E′", "F′", "G′", "H′")):
    dx, dy = fuori(P, 16)
    f.punto(s(P), n, dx=dx, dy=dy, colore="rosso")
f.punto(O0, "O_0", dx=8, dy=-8)
f.punto(s(OsE), "O*", dx=8, dy=14, colore="arancio")
f.punto(s(FsE), "F*", dx=6, dy=16, colore="rosso")
f.nota(16, 452, "Pianta ABCD 4 × 3 cm in scala; O₀ 2 cm a destra e 3,5 cm sopra B. Una sola squadretta (O₀, B, O*) dà F′; poi le parallele.", 13)
f.nota(16, 470, "La faccia superiore E′F′G′H′ misura 5 × 3,75 cm: è la pianta ingrandita di 1,25 = 10 / (10 − 2) a partire da O₀.", 13)
f.salva(nome("b17-esercizio-parallelepipedo"))
print("ok")
