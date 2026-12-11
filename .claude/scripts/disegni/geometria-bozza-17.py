"""Schemi per la bozza di geometria descrittiva del 3 dicembre (17-prospettiva-a-quadro-inclinato-e-centrale).

Gli schemi della sbobina (geometria-17.py) si riusano cosi' come sono; qui ci sono:
- quadro inclinato: la vista nello spazio (perche' le verticali vanno in Fz) e i punti di misura Mx e Mz
  trovati sul foglio a partire dal triangolo delle fughe Fx, Fy, Fz;
- prospettiva centrale: la stanza nello spazio, perche' Ms misura la profondita' (in pianta),
  la stanza passo per passo (finestra, spessore del muro, porta);
- l'esercizio-tipo risolto: stanza con la porta al centro, la finestra a destra e una cassa per coordinate.

Quadro inclinato: stesso modello di geometria-17.py (occhio E, quadro per G0 inclinato di t), ogni punto e'
calcolato in 3D e proiettato; le costruzioni sul foglio sono controllate con assert.
Prospettiva centrale: X lungo il quadro, Y profondita' (Y < 0 = davanti al quadro, verso chi guarda),
Z quota. Occhio in (xe, -d, h). Il punto va in (xe + (X - xe) k, h + (Z - h) k) con k = d / (d + Y).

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


def ang_retto(f, V, P, Q, lato=11):
    u = ((P[0] - V[0]) / math.dist(P, V), (P[1] - V[1]) / math.dist(P, V))
    w = ((Q[0] - V[0]) / math.dist(Q, V), (Q[1] - V[1]) / math.dist(Q, V))
    f.angolo_retto(V, u, w, lato)


# ---------- vettori 3D ----------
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


# =============================================================================================
# QUADRO INCLINATO (stesso modello della sbobina, geometria-17.py)
# =============================================================================================
S = 1.2
hE, Dq, t = 150.0 * S, 100.0 * S, math.radians(40)
E = (0, 0, hE)
G0 = (0, Dq, 0.0)
ex = (1, 0, 0.0)
w = (0, math.sin(t), math.cos(t))
nq = cross(ex, w)


def q2(X):
    return (dot(sub(X, G0), ex), dot(sub(X, G0), w))


def fuga3(v):
    lam = dot(nq, sub(G0, E)) / dot(nq, v)
    return add(E, mul(v, lam))


th = math.radians(42)
ux = (math.cos(th), math.sin(th), 0)
uy = (-math.sin(th), math.cos(th), 0)
Fx3, Fy3, Fz3 = fuga3(ux), fuga3(uy), fuga3((0, 0, 1))
Fx, Fy, Fz = q2(Fx3), q2(Fy3), q2(Fz3)
O03 = sub(E, mul(nq, dot(sub(E, G0), nq)))
O0 = q2(O03)
yo = Fx[1]

# O0 e' l'ortocentro del triangolo delle fughe
assert abs(dot(sub(O0, Fz), sub(Fx, Fy))) < 1e-6
assert abs((O0[0] - Fy[0]) * (Fx[0] - Fz[0]) + (O0[1] - Fy[1]) * (Fx[1] - Fz[1])) < 1e-6

# O* = O ribaltato intorno all'orizzonte (sulla verticale di O0, sotto l'orizzonte)
H03 = add(G0, mul(w, yo))                       # punto dell'orizzonte sotto/sopra O0 (x = 0)
Os = (0.0, yo - math.dist(E, H03))
# l'angolo Fx O* Fy e' retto: O* sta sulla semicirconferenza di diametro FxFy
assert abs((Fx[0] - Os[0]) * (Fy[0] - Os[0]) + (Fx[1] - Os[1]) * (Fy[1] - Os[1])) < 1e-6
# punto di misura di r (fuga Fx), Mr: centro Fx, raggio FxO*, sull'orizzonte verso Fy
Mx = (Fx[0] - math.dist(Fx, Os), yo)
assert abs(math.dist(Fx, Mx) - math.dist(Fx3, E)) < 1e-6

# (O)beta = O ribaltato intorno alla fuga di beta (retta FxFz): sta sulla perpendicolare da O0 a FxFz
dfz = unit((Fx[0] - Fz[0], Fx[1] - Fz[1], 0))[:2]
Kb = interseca(Fx, Fz, O0, (O0[0] - dfz[1], O0[1] + dfz[0]))   # piede da O0 su FxFz
K3 = add(G0, add(mul(ex, Kb[0]), mul(w, Kb[1])))
rb = math.dist(E, K3)
nb = (dfz[1], -dfz[0])                                          # perpendicolare a FxFz, verso l'esterno (destra)
if nb[0] < 0:
    nb = (-nb[0], -nb[1])
Ob = (Kb[0] + nb[0] * rb, Kb[1] + nb[1] * rb)
assert abs(math.dist(Ob, Fz) - math.dist(E, Fz3)) < 1e-6      # distanza vera occhio-Fz
assert abs((Fx[0] - Ob[0]) * (Fz[0] - Ob[0]) + (Fx[1] - Ob[1]) * (Fz[1] - Ob[1])) < 1e-6  # angolo retto in (O)
Mz = (Fz[0] + dfz[0] * math.dist(Ob, Fz), Fz[1] + dfz[1] * math.dist(Ob, Fz))
print("Mz", Mz, "Mx", Mx, "Os", Os, "Ob", Ob)

# --- 17.1 Nello spazio: il quadro inclinato, le verticali vanno in Fz --------------------------
f = Figura(800, 560, 300, "Nello spazio: con il quadro inclinato le verticali hanno la fuga in Fz", x0=300)
Sp = Spazio(f, (1.0, -0.42, 0.28), 1.0)
xa, xb = -150, 150
bmin, bmax = q2(Fz3)[1] - 12, yo + 40
Q = lambda x, b: add(G0, add(mul(ex, x), mul(w, b)))
# geometrale
Sp.poligono([(xa, -40, 0), (xb, -40, 0), (xb, 300, 0), (xa, 300, 0)], "#c9b98f", 0.18, "#b5a77f")
Sp.testo((xb, -40, 0), "geometrale", dx=-10, dy=18, colore="#8a7a4f", dimensione=13, corsivo=False)
# quadro: sopra e sotto il geometrale
Sp.poligono([Q(xa, 0), Q(xb, 0), Q(xb, bmax), Q(xa, bmax)], "#7fa6c9", 0.22, "#5d88b0", 1.2)
Sp.poligono([Q(xa, bmin), Q(xb, bmin), Q(xb, 0), Q(xa, 0)], "#7fa6c9", 0.08, "#5d88b0", 0.8)
Sp.testo(Q(xa, bmax), "quadro inclinato", dx=-60, dy=-8, colore="#3f6b94", dimensione=13, corsivo=False)
Sp.linea(Q(xa, 0), Q(xb, 0), "nero", 2.2)
Sp.testo(Q(xa, 0), "fondamentale", dx=-96, dy=6, dimensione=13, corsivo=False)
Sp.linea(Q(xa, yo), Q(xb, yo), "nero", 2.2)
Sp.testo(Q(xa, yo), "orizzonte", dx=-70, dy=4, dimensione=13, corsivo=False)
# il piano orizzontale per l'occhio (solo il contorno)
Sp.poligono([(xa, 0, hE), (xb, 0, hE), Q(xb, yo), Q(xa, yo)], "#d9a441", 0.07, "#d9a441")
# occhio, perpendicolare al quadro, verticale per l'occhio fino a Fz
Sp.punto(E, "O", dx=-20, dy=-6)
Sp.linea(E, O03, "nero", 1.2, "6,4")
Sp.punto(O03, "O_0", dx=6, dy=-6)
Sp.linea((0, 0, 0), E, "grigio", 3)
Sp.linea((0, 0, 0), Fz3, "viola", 1.6, "6,3")
Sp.punto(Fz3, "F_z", dx=8, dy=6, colore="viola")
Sp.testo((0, 0, -60), "verticale per O", dx=-112, dy=4, colore="viola", dimensione=12, corsivo=False)
# un solido dietro il quadro: lo spigolo verticale e il suo prolungamento verso il quadro
bx = [(-40, 200, 0), (70, 200, 0), (70, 260, 0), (-40, 260, 0)]
Hs = 70
for i in range(4):
    a, b = bx[i], bx[(i + 1) % 4]
    Sp.linea(a, b, "rosso", 1.6)
    Sp.linea(add(a, (0, 0, Hs)), add(b, (0, 0, Hs)), "rosso", 1.6)
    Sp.linea(a, add(a, (0, 0, Hs)), "rosso", 1.6)
Sp.testo(bx[1], "solido", dx=8, dy=14, colore="rosso", dimensione=12, corsivo=False)
f.nota(16, 520, "La verticale per l'occhio O non è parallela al quadro: lo incontra in Fz, sotto la fondamentale. Tutte le verticali,", 13)
f.nota(16, 538, "parallele a lei, nel disegno vanno in Fz. L'orizzonte sta in alto, dove il piano orizzontale per O taglia il quadro.", 13)
f.salva(nome("b17-spazio-quadro-inclinato"))

# --- 17.2 Sul foglio: dalle tre fughe a O*, (O)beta, Mx e Mz -------------------------------------
KZ = 0.78                                   # riduzione del disegno sul foglio
z = lambda p: (p[0] * KZ, p[1] * KZ)
f = Figura(820, 520, 220, "Quadro inclinato: O* e il punto di misura Mᵣ, (O)β e il punto di misura Mz", x0=370)
f._linea(z((-460, yo)), z((560, yo)), "nero", 1.4)
f.testo(z((560, yo)), "orizzonte", dx=-62, dy=-8, dimensione=12, corsivo=False)
f._linea(z((-460, 0)), z((560, 0)), "nero", 1.0)
f.testo(z((-460, 0)), "fondamentale", dx=2, dy=16, dimensione=12, corsivo=False)
f._linea(z(Fx), z(Fz), "viola", 1.4)
f._linea(z(Fy), z(Fz), "grigio", 1.0)
f.testo(z((Fx[0] * 0.3 + Fz[0] * 0.7, Fx[1] * 0.3 + Fz[1] * 0.7)), "fuga di β", dx=10, dy=12, colore="viola",
        dimensione=12, corsivo=False)
# altezze del triangolo (O0 ortocentro)
f._linea(z(Fz), z((0, yo)), "grigio", 0.8, "3,3")
f._linea(z(Fy), z(Kb), "grigio", 0.8, "3,3")
f.punto(z(O0), "O_0", dx=-24, dy=-6)
# semicirconferenza su FxFy e O*
c1 = ((Fx[0] + Fy[0]) / 2, yo)
arco(f, z(c1), KZ * math.dist(Fx, Fy) / 2, 180, 360, "arancio", 1, "5,3")
f._linea(z(Fx), z(Os), "arancio", 1.2)
f._linea(z(Fy), z(Os), "arancio", 1.2)
ang_retto(f, z(Os), z(Fx), z(Fy))
f.punto(z(Os), "O*", dx=-30, dy=6, colore="arancio")
# Mx con il compasso: centro Fx, raggio FxO*, fino all'orizzonte
arco(f, z(Fx), KZ * math.dist(Fx, Os), gradi(Fx, Os), -180, "verde", 1.2, "5,3")
f.punto(z(Mx), "M_r", dx=-10, dy=-10, colore="verde")
# (O)beta: sulla semicirconferenza di diametro FxFz (se ne disegna un tratto) e sulla perpendicolare da O0
c2 = ((Fx[0] + Fz[0]) / 2, (Fx[1] + Fz[1]) / 2)
ab = gradi(c2, Ob)
arco(f, z(c2), KZ * math.dist(Fx, Fz) / 2, ab - 35, ab + 35, "arancio", 1, "5,3")
f._linea(z(O0), z(Ob), "grigio", 0.8, "3,3")
f._linea(z(Fx), z(Ob), "arancio", 1.2)
f._linea(z(Fz), z(Ob), "arancio", 1.2)
ang_retto(f, z(Ob), z(Fx), z(Fz))
f.punto(z(Ob), "(O)_β", dx=8, dy=14, colore="arancio")
# Mz con il compasso: centro Fz, raggio Fz(O)beta, sulla fuga di beta
arco(f, z(Fz), KZ * math.dist(Fz, Ob), gradi(Fz, Ob), gradi(Fz, Mz), "verde", 1.2, "5,3")
f.punto(z(Mz), "M_z", dx=-30, dy=0, colore="verde")
f.punto(z(Fx), "F_x", dx=-4, dy=-10)
f.punto(z(Fy), "F_y", dx=-6, dy=-10)
f.punto(z(Fz), "F_z", dx=10, dy=10, colore="viola")
f.nota(16, 484, "O₀ è l'ortocentro del triangolo FxFyFz. O* sta sulla semicirconferenza di diametro FxFy, sulla verticale di O₀: arco da Fx → Mᵣ.", 13)
f.nota(16, 502, "(O)β sta sulla semicirconferenza di diametro FxFz, sulla perpendicolare da O₀ a FxFz: arco da Fz → Mz, sulla fuga di β.", 13)
f.salva(nome("b17-quadro-inclinato-o-ribaltato-e-punti-di-misura"))


# =============================================================================================
# PROSPETTIVA CENTRALE: la stanza (stessi dati della sbobina)
# =============================================================================================
W, HR, L = 5.0, 3.0, 3.0
d, h, xe = 6.0, 1.5, 2.5
a1, a2 = 0.8, 2.0
dav, hf = 1.0, 2.2
x3, x4, hp = 1.3, 2.3, 2.4
sp = 0.4
spp = 0.8


def P(X, Y, Z=0.0):
    k = d / (d + Y)
    return (xe + (X - xe) * k, h + (Z - h) * k)


O0c = (xe, h)
Ms, Md = (xe - d, h), (xe + d, h)

# --- 17.3 Nello spazio: la stanza, il quadro sulla parete di fondo, l'occhio --------------------
s3 = 44.0
f = Figura(800, 470, 0, "Nello spazio: la stanza con il quadro sulla parete di fondo", x0=0)
Sp = Spazio(f, (0.42, -1.0, 0.62), s3)
# centra il disegno nel riquadro
_pts = [Sp.p(q) for q in [(-2.6, 0, -0.2), (W + 2.6, 0, HR + 0.8), (xe, -d, 0), (xe, -d, h), (-2.6, 0, HR + 0.8),
                          (W + 2.6, 0, -0.2), (0, -L, 0), (W, -L, 0)]]
_x0, _x1 = min(p[0] for p in _pts), max(p[0] for p in _pts)
_y0, _y1 = min(p[1] for p in _pts), max(p[1] for p in _pts)
f.x0 = 400 - (_x0 + _x1) / 2
f.y_lt = 215 + (_y0 + _y1) / 2
# quadro (piu' grande della parete)
Sp.poligono([(-2.6, 0, -0.2), (W + 2.6, 0, -0.2), (W + 2.6, 0, HR + 0.8), (-2.6, 0, HR + 0.8)],
            "#7fa6c9", 0.10, "#5d88b0", 1)
Sp.testo((W + 2.6, 0, HR + 0.8), "quadro π", dx=-60, dy=16, colore="#3f6b94", dimensione=13, corsivo=False)
# pavimento e pareti
Sp.poligono([(0, 0, 0), (W, 0, 0), (W, -L, 0), (0, -L, 0)], "#c9b98f", 0.25, "#b5a77f")
Sp.poligono([(0, 0, 0), (0, -L, 0), (0, -L, HR), (0, 0, HR)], "#d97706", 0.10, "#d97706")
Sp.poligono([(0, 0, 0), (W, 0, 0), (W, 0, HR), (0, 0, HR)], "#2563a8", 0.12, "#2563a8", 2)
Sp.linea((W, 0, 0), (W, -L, 0), "rosso", 1.2)
Sp.linea((W, 0, HR), (W, -L, HR), "rosso", 1.2, "4,3")
Sp.linea((0, 0, HR), (0, -L, HR), "rosso", 1.2)
Sp.linea((W, 0, HR), (W, 0, 0), "rosso", 1.2)
# finestra nella parete sinistra, porta nella parete di fondo
Sp.poligono([(0, -a1, dav), (0, -a2, dav), (0, -a2, hf), (0, -a1, hf)], "#ffffff", 0.9, "rosso", 1.6)
Sp.poligono([(x3, 0, 0), (x4, 0, 0), (x4, 0, hp), (x3, 0, hp)], "#ffffff", 0.9, "blu", 1.6)
Sp.testo((0, -a2, dav), "finestra", dx=-56, dy=14, colore="rosso", dimensione=12, corsivo=False)
Sp.testo((x3, 0, hp), "porta", dx=2, dy=-6, colore="blu", dimensione=12, corsivo=False)
Sp.testo((x4 + 0.3, 0, 0.5), "parete di fondo = quadro", dx=0, dy=0, colore="blu", dimensione=12, corsivo=False)
# fondamentale, orizzonte, traccia del piano alfa (parete sinistra)
Sp.linea((-2.6, 0, 0), (W + 2.6, 0, 0), "nero", 2)
Sp.testo((W + 2.6, 0, 0), "fondamentale", dx=6, dy=6, dimensione=12, corsivo=False)
Sp.linea((-2.6, 0, h), (W + 2.6, 0, h), "nero", 1.2)
Sp.testo((W + 2.6, 0, h), "orizzonte", dx=6, dy=4, dimensione=12, corsivo=False)
Sp.linea((0, 0, -0.2), (0, 0, HR + 0.8), "nero", 2.6)
Sp.testo((0, 0, HR + 0.8), "t_α", dx=-22, dy=4)
Sp.testo((0, -L, HR * 0.85), "α", dx=-22, dy=0, colore="arancio", dimensione=16)
# occhio e O0
Eo = (xe, -d, h)
Sp.linea((xe, -d, 0), Eo, "grigio", 3)
Sp.punto(Eo, "O", dx=-20, dy=-4)
Sp.linea(Eo, (xe, 0, h), "nero", 1.1, "6,4")
Sp.punto((xe, 0, h), "O_0", dx=6, dy=-6)
Sp.testo((xe, -d * 0.78, h), "d", dx=8, dy=0)
# la retta di base della parete sinistra, prolungata verso chi guarda, e la parallela per O (va in O0)
Sp.linea((0, -L, 0), (0, -d + 0.5, 0), "rosso", 1, "4,3")
f.nota(16, 434, "La parete di fondo sta sul quadro: è in vera grandezza. Gli spigoli della stanza sono perpendicolari al quadro, come OO₀:", 13)
f.nota(16, 452, "per questo nel disegno vanno tutti in O₀. La parete sinistra sta nel piano verticale α, che taglia il quadro lungo tα.", 13)
f.salva(nome("b17-spazio-stanza-quadro-sulla-parete-di-fondo"))

# --- 17.4 In pianta: perche' Ms misura la profondita' ------------------------------------------
s4 = 50.0
pp = lambda X, Y: (X * s4, Y * s4)
f = Figura(800, 450, 50, "In pianta: perché il punto di distanza Ms misura le profondità", x0=300)
f._linea(pp(-5.4, 0), pp(9.4, 0), "nero", 1.8)
f.testo(pp(9.4, 0), "quadro (in pianta)", dx=-126, dy=-8, dimensione=12, corsivo=False)
# pareti della stanza (filo interno)
f._linea(pp(0, 0), pp(0, -L), "rosso", 2.2)
f._linea(pp(W, 0), pp(W, -L), "rosso", 1.2)
f._linea(pp(0, 0), pp(W, 0), "blu", 3)
f.testo(pp(0, -L), "parete sinistra", dx=-50, dy=18, colore="rosso", dimensione=12, corsivo=False)
f.testo(pp(W / 2, 0), "parete di fondo", dx=-40, dy=-8, colore="blu", dimensione=12, corsivo=False)
Opl = pp(xe, -d)
f.punto(Opl, "O", dx=8, dy=4)
f.costruzione(Opl, pp(xe, 0))
f.testo(pp(xe, -d * 0.7), "d", dx=6, dy=4)
Msp = pp(xe - d, 0)
f._linea(Opl, Msp, "verde", 1.6)
f.punto(Msp, "M_s", dx=-10, dy=-10, colore="verde")
arco(f, Opl, 34, 90, 135, "nero", 1, None)
f.testo(Opl, "45°", dx=-30, dy=-38, dimensione=12, corsivo=False)
# i punti 1 e 2 sulla parete e le parallele a OMs: arrivano sul quadro alla distanza a e b dall'angolo
for (aa, nn, ll) in [(a1, "1", "a"), (a2, "2", "b")]:
    Pk, Tk = pp(0, -aa), pp(-aa, 0)
    assert abs((Pk[0] - Tk[0]) * (Opl[1] - Msp[1]) - (Pk[1] - Tk[1]) * (Opl[0] - Msp[0])) < 1e-6
    f._linea(Pk, Tk, "verde", 1.4, "6,3")
    f.punto(Pk, nn, dx=8, dy=6)
    f.punto(Tk, None, colore="verde")
    f.testo(Tk, ll, dx=-4, dy=-8, colore="verde")
f._linea(pp(-a2, 0), pp(0, 0), "verde", 4)
f.punto(pp(0, 0), "T", dx=4, dy=-8)
ang_retto(f, pp(0, 0), pp(0, -1), pp(-1, 0), 9)
f.nota(16, 400, "La retta OMs forma 45° con il quadro (Ms è il punto di distanza). Le parallele per i punti 1 e 2 formano con la parete", 13)
f.nota(16, 418, "e con il quadro triangoli rettangoli isosceli: arrivano sul quadro alle distanze a e b dall'angolo T, uguali alle profondità vere.", 13)
f.nota(16, 436, "Quindi sul foglio 1 sta sulla retta che va da Ms al punto a della fondamentale: Ms è il punto di misura di quelle rette.", 13)
f.salva(nome("b17-pianta-perche-ms-misura-la-profondita"))


# --- 17.5 La stanza passo per passo --------------------------------------------------------------
s = 48.0


def sc(p):
    return (p[0] * s, p[1] * s)


p1, p2 = P(0, -a1), P(0, -a2)
m1, m2 = (-a1, 0), (-a2, 0)
assert vicino(interseca(Ms, m1, (0, 0), O0c), p1, 1e-6) and vicino(interseca(Ms, m2, (0, 0), O0c), p2, 1e-6)
for z in (dav, hf):
    assert vicino(interseca(O0c, (0, z), p1, (p1[0], 0)), P(0, -a1, z), 1e-6)
q1 = P(-sp, -a1)
assert abs(q1[1] - p1[1]) < 1e-9
r3 = P(x3, spp)
assert vicino(interseca(Ms, (x3 + spp, 0), (x3, 0), O0c), r3, 1e-6)

passi = [
    "Passo 1 · la parete di fondo in vera grandezza, orizzonte, O₀, cerchio di distanza, Ms e Md",
    "Passo 2 · gli spigoli della stanza partono dagli angoli e vanno verso O₀ (si prolungano)",
    "Passo 3 · le profondità a e b sulla fondamentale, proiettate da Ms: i punti 1 e 2",
    "Passo 4 · le altezze vere sulla traccia tα, verso O₀: la sagoma della finestra",
    "Passo 5 · lo spessore del muro in pianta: filo esterno e parallela al quadro da 1",
    "Passo 6 · la spalla si porta su; davanzale e architrave verso O₀: l'imbotte",
    "Passo 7 · la porta: lo spessore con Ms, staccato a destra di 3; la spalla di sinistra",
]
didascalie = [
    ("La parete di fondo sta sul quadro: 5 × 3 in scala, con la porta. Orizzonte a 1,5 dalla fondamentale; O₀ al centro.",
     "Il cerchio di distanza ha centro O₀ e raggio d: dove taglia l'orizzonte ci sono Ms e Md."),
    ("Gli spigoli di pavimento e soffitto sono perpendicolari al quadro: stanno sulle rette che uniscono gli angoli con O₀.",
     "Si disegnano verso chi guarda e si prolungano anche oltre il cerchio di distanza: non è un limite fisico."),
    ("Dall'angolo T (traccia della base della parete sinistra) si staccano sulla fondamentale le profondità vere a e b.",
     "Si proiettano da Ms sulla base della parete: si trovano 1 e 2. Con Md si staccherebbero dall'altra parte."),
    ("La traccia tα della parete sinistra è la verticale per T. Su tα si misurano davanzale e cima, in vera grandezza.",
     "Da lì si va verso O₀; sulle verticali per 1 e 2 ci sono i quattro angoli della finestra: è solo la sagoma."),
    ("Il filo esterno del muro parte dalla fondamentale, spostato dello spessore, e va verso O₀.",
     "Dal punto 1 la parallela al quadro resta orizzontale fino al filo esterno: è la pianta della spalla."),
    ("La spalla si porta su in verticale fino al davanzale e alla cima; da lì le rette perpendicolari al quadro vanno verso O₀.",
     "Si vedono la spalla dalla parte di 1, il davanzale e l'architrave. La spalla dalla parte di 2 è coperta."),
    ("I punti 3 e 4 sono sulla fondamentale. Lo spessore del muro (esagerato) si stacca a destra di 3 e si proietta da Ms",
     "sulla retta 3-O₀. Poi si sale in verticale e si va verso O₀. La porta è a sinistra di O₀: si vede la spalla di sinistra."),
]


def base_stanza(f, spigoli=True):
    xmin, xmax = -4.0, 9.8
    f._linea(sc((xmin, 0)), sc((xmax, 0)), "nero", 1.4)
    f.testo(sc((xmax, 0)), "fondamentale", dx=-84, dy=16, dimensione=12, corsivo=False)
    f._linea(sc((xmin, h)), sc((xmax, h)), "nero", 1.0)
    f.testo(sc((xmax, h)), "orizzonte", dx=-60, dy=15, dimensione=12, corsivo=False)
    arco(f, sc(O0c), d * s, 0, 360)
    f.punto(sc(O0c), "O_0", dx=6, dy=-8)
    f.punto(sc(Ms), "M_s", dx=-26, dy=-8, colore="verde")
    f.punto(sc(Md), "M_d", dx=8, dy=-8, colore="verde")
    poligono(f, [sc(q) for q in [(0, 0), (W, 0), (W, HR), (0, HR)]], "blu", 0.08, "blu", 2)
    f.parti.append('<polyline points="' + " ".join("{:.1f},{:.1f}".format(*f._s(sc(q))) for q in
                   [(x3, 0), (x3, hp), (x4, hp), (x4, 0)]) + '" fill="none" stroke="#2563a8" stroke-width="1.6"/>')
    if spigoli:
        for q in [(0, 0), (W, 0), (W, HR), (0, HR)]:
            far = (O0c[0] + (q[0] - O0c[0]) * 2.25, O0c[1] + (q[1] - O0c[1]) * 2.25)
            f._linea(sc(q), sc(far), "rosso", 1.6)


for i, titolo in enumerate(passi):
    n = i + 1
    f = Figura(820, 640, 380, titolo, x0=230)
    base_stanza(f, spigoli=n >= 2)
    if n == 2:
        for q in [(0, 0), (W, 0), (W, HR), (0, HR)]:
            f._linea(sc(O0c), sc(q), "grigio", 0.8, "2,4")
    if n >= 3:
        f.punto(sc((0, 0)), "T", dx=4, dy=16)
    if n == 3:
        f._linea(sc(m2), sc((0, 0)), "verde", 3)
        f.punto(sc(m1), "a", dx=-4, dy=-8, colore="verde")
        f.punto(sc(m2), "b", dx=-4, dy=-8, colore="verde")
        f.costruzione(sc(Ms), sc(p1))
        f.costruzione(sc(Ms), sc(p2))
    if n >= 3:
        f.punto(sc(p1), "1", dx=6, dy=16)
        f.punto(sc(p2), "2", dx=6, dy=16)
    win = [P(0, -a1, dav), P(0, -a2, dav), P(0, -a2, hf), P(0, -a1, hf)]
    if n == 4:
        f._linea(sc((0, -0.5)), sc((0, HR + 0.9)), "nero", 2.2)
        f.testo(sc((0, HR + 0.9)), "t_α", dx=-22, dy=6)
        f._linea(sc((0, dav)), sc((0, hf)), "verde", 4)
        f.testo(sc((0, dav)), "davanzale", dx=6, dy=14, dimensione=11, colore="verde", corsivo=False)
        f.testo(sc((0, hf)), "cima", dx=6, dy=-5, dimensione=11, colore="verde", corsivo=False)
        for z in (dav, hf):
            f.costruzione(sc(O0c), sc(P(0, -a2, z)))
        for p, a in ((p1, a1), (p2, a2)):
            f.richiamo(sc(p)[0], sc(p)[1], sc(P(0, -a, hf))[1])
    if n >= 4:
        f.figura([sc(q) for q in win], "rosso")
    if n >= 5:
        f._linea(sc((-sp, 0)), sc(P(-sp, -a2 - 0.5)), "grigio", 1, "5,3")
        f.testo(sc(P(-sp, -a2 - 0.5)), "filo esterno", dx=-74, dy=8, dimensione=11, colore="grigio", corsivo=False)
        f._linea(sc(p1), sc(q1), "verde", 2.5)
    if n == 5:
        f.punto(sc((-sp, 0)), None, colore="grigio")
        f._linea(sc((-sp, 0)), sc((0, 0)), "verde", 3)
        f.testo(sc((-sp / 2, 0)), "sp", dx=-8, dy=-6, colore="verde", dimensione=11)
        f._linea(sc(p2), sc(P(-sp, -a2)), "grigio", 1, "3,3")
    if n >= 6:
        qa, qb = P(-sp, -a1, dav), P(-sp, -a1, hf)
        f.richiamo(sc(q1)[0], sc(q1)[1], sc(qa)[1])
        cd_ = interseca(qa, P(-sp, -a2, dav), p2, (p2[0], 1))
        ca_ = interseca(qb, P(-sp, -a2, hf), p2, (p2[0], 1))
        spalla = [P(0, -a1, dav), qa, qb, P(0, -a1, hf)]
        for poly, op in [(spalla, 0.3), ([P(0, -a1, dav), qa, cd_], 0.15), ([P(0, -a1, hf), qb, ca_], 0.15)]:
            poligono(f, [sc(q) for q in poly], "rosso", op)
        for a, b in [(P(0, -a1, dav), qa), (qa, qb), (qb, P(0, -a1, hf)), (qa, cd_), (qb, ca_)]:
            f._linea(sc(a), sc(b), "rosso", 1.6)
        if n == 6:
            f.costruzione(sc(qa), sc(O0c))
            f.costruzione(sc(qb), sc(O0c))
    if n == 7:
        f._linea(sc((x3, 0)), sc((x3 + spp, 0)), "verde", 3)
        f.punto(sc((x3 + spp, 0)), None, colore="verde")
        f.costruzione(sc(Ms), sc((x3 + spp, 0)))
        f.costruzione(sc((x3, 0)), sc(O0c))
        r3t = P(x3, spp, hp)
        r4t = interseca(r3t, P(x4, spp, hp), (x4, 0), (x4, 1))
        poligono(f, [sc(q) for q in [(x3, 0), r3, r3t, (x3, hp)]], "blu", 0.3)
        poligono(f, [sc(q) for q in [(x3, hp), r3t, r4t]], "blu", 0.15)
        for a, b in [((x3, 0), r3), (r3, r3t), ((x3, hp), r3t), (r3t, r4t)]:
            f._linea(sc(a), sc(b), "blu", 1.6)
        f.punto(sc((x3, 0)), "3", dx=-12, dy=16)
        f.punto(sc((x4, 0)), "4", dx=4, dy=16)
    r1, r2 = didascalie[i]
    f.nota(14, 612, r1, 13)
    f.nota(14, 630, r2, 13)
    f.salva(nome(f"b17-stanza-passo-{n}"))


# =============================================================================================
# ESERCIZIO-TIPO: stanza con la porta al centro, la finestra a destra, una cassa per coordinate
# =============================================================================================
W2, HR2, L2 = 6.0, 3.0, 4.0
d2, h2, xe2 = 7.0, 1.5, 3.0
xp3, xp4, hp2 = 2.3, 3.7, 2.2          # porta a due ante al centro della parete di fondo
spm = 0.4                              # spessore del muro
fa1, fa2, fdav, fcima = 1.0, 2.5, 0.9, 2.2   # finestra sulla parete destra
cx1, cx2, cy1, cy2, cH = 0.8, 1.8, 0.6, 1.4, 0.8   # cassa: X da 0,8 a 1,8; davanti al fondo da 0,6 a 1,4; alta 0,8


def P2(X, Y, Z=0.0):
    k = d2 / (d2 + Y)
    return (xe2 + (X - xe2) * k, h2 + (Z - h2) * k)


O0e = (xe2, h2)
Mse, Mde = (xe2 - d2, h2), (xe2 + d2, h2)
# controlli: finestra con Md (a destra dell'angolo destro), porta con Ms e Md, cassa con Ms
for a in (fa1, fa2):
    assert vicino(interseca(Mde, (W2 + a, 0), (W2, 0), O0e), P2(W2, -a), 1e-6)
for x in (xp3, xp4):
    assert vicino(interseca(Mse, (x + spm, 0), (x, 0), O0e), P2(x, spm), 1e-6)
assert vicino(interseca(Mde, (xp4 - spm, 0), (xp4, 0), O0e), P2(xp4, spm), 1e-6)
for x in (cx1, cx2):
    for y in (cy1, cy2):
        assert vicino(interseca(Mse, (x - y, 0), (x, 0), O0e), P2(x, -y), 1e-6)
for z in (fdav, fcima):
    assert vicino(interseca(O0e, (W2, z), P2(W2, -fa1), (P2(W2, -fa1)[0], 0)), P2(W2, -fa1, z), 1e-6)
assert vicino(interseca(O0e, (cx2, cH), P2(cx2, -cy2), (P2(cx2, -cy2)[0], 0)), P2(cx2, -cy2, cH), 1e-6)

se = 36.0
sce = lambda p: (p[0] * se, p[1] * se)
f = Figura(820, 975, 330, "Esercizio: la stanza con la porta al centro, la finestra a destra e la cassa", x0=300)
xmin, xmax = -7.2, 13.0
f._linea(sce((xmin, 0)), sce((xmax, 0)), "nero", 1.4)
f.testo(sce((xmin, 0)), "fondamentale", dx=2, dy=16, dimensione=12, corsivo=False)
f._linea(sce((xmin, h2)), sce((xmax, h2)), "nero", 1.0)
f.testo(sce((xmin, h2)), "orizzonte", dx=2, dy=-6, dimensione=12, corsivo=False)
arco(f, sce(O0e), d2 * se, 0, 360)
f.punto(sce(O0e), "O_0", dx=8, dy=18)
f.punto(sce(Mse), "M_s", dx=-8, dy=-10, colore="verde")
f.punto(sce(Mde), "M_d", dx=-14, dy=-10, colore="verde")
# parete di fondo e spigoli fino alla profondita' L2
poligono(f, [sce(q) for q in [(0, 0), (W2, 0), (W2, HR2), (0, HR2)]], "blu", 0.06, "blu", 2)
for X, Z in [(0, 0), (W2, 0), (W2, HR2), (0, HR2)]:
    f._linea(sce((X, Z)), sce(P2(X, -L2, Z)), "rosso", 1.6)
# porta al centro: tutte e due le spalle e l'imbotte superiore (anche ingrandita in basso)
pr3, pr4 = P2(xp3, spm), P2(xp4, spm)
pt3, pt4 = P2(xp3, spm, hp2), P2(xp4, spm, hp2)


def porta(tr, sp_=1.5):
    poligono(f, [tr(q) for q in [(xp3, 0), pr3, pt3, (xp3, hp2)]], "blu", 0.35)
    poligono(f, [tr(q) for q in [(xp4, 0), pr4, pt4, (xp4, hp2)]], "blu", 0.35)
    poligono(f, [tr(q) for q in [(xp3, hp2), (xp4, hp2), pt4, pt3]], "blu", 0.18)
    for a, b in [((xp3, 0), (xp3, hp2)), ((xp3, hp2), (xp4, hp2)), ((xp4, hp2), (xp4, 0)),
                 ((xp3, 0), pr3), ((xp4, 0), pr4), (pr3, pt3), (pr4, pt4), ((xp3, hp2), pt3), ((xp4, hp2), pt4),
                 (pt3, pt4), (pr3, pr4)]:
        f._linea(tr(a), tr(b), "blu", sp_)


porta(sce)
f._linea(sce((xp3, 0)), sce((xp3 + spm, 0)), "verde", 3)
f.costruzione(sce(Mse), sce(pr3))
f.punto(sce((xp3, 0)), "3", dx=-12, dy=16)
f.punto(sce((xp4, 0)), "4", dx=4, dy=16)
# riquadro: la porta ingrandita
ZI = 3.5 * se
ins = lambda p: ((p[0] - xe2) * ZI + 110, p[1] * ZI + 330 - 890)
poligono(f, [ins(q) for q in [(xp3 - 0.45, -0.12), (xp4 + 0.45, -0.12), (xp4 + 0.45, hp2 + 0.3), (xp3 - 0.45, hp2 + 0.3)]],
         "#ffffff", 1, "grigio", 1)
f._linea(ins((xp3 - 0.45, 0)), ins((xp4 + 0.45, 0)), "nero", 1.2)
porta(ins, 1.8)
for a in (xp3, xp4):
    f.costruzione(ins((a, 0)), ins(O0e))
    f.costruzione(ins((a, hp2)), ins(O0e))
f.punto(ins(O0e), "O_0", dx=8, dy=-6)
f.punto(ins((xp3, 0)), "3", dx=-12, dy=16)
f.punto(ins((xp4, 0)), "4", dx=4, dy=16)
f.testo(ins((xp3 - 0.45, hp2 + 0.3)), "La porta ingrandita (stessa costruzione)", dx=0, dy=-8, dimensione=12, corsivo=False)
# finestra sulla parete destra, con Md
w1, w2 = P2(W2, -fa1), P2(W2, -fa2)
f._linea(sce((W2, 0)), sce((W2 + fa2, 0)), "verde", 3)
f.punto(sce((W2 + fa1, 0)), None, colore="verde")
f.punto(sce((W2 + fa2, 0)), None, colore="verde")
f.costruzione(sce(Mde), sce(w1))
f.costruzione(sce(Mde), sce(w2))
f.punto(sce(w1), "5", dx=6, dy=16)
f.punto(sce(w2), "6", dx=6, dy=16)
f._linea(sce((W2, -0.3)), sce((W2, HR2 + 0.7)), "nero", 1.8)
f.testo(sce((W2, HR2 + 0.7)), "t_γ", dx=4, dy=6)
f._linea(sce((W2, fdav)), sce((W2, fcima)), "verde", 4)
for z in (fdav, fcima):
    f.costruzione(sce(O0e), sce(P2(W2, -fa2, z)))
fw = [P2(W2, -fa1, fdav), P2(W2, -fa2, fdav), P2(W2, -fa2, fcima), P2(W2, -fa1, fcima)]
# imbotte della finestra destra: spalla dalla parte di 5 (piu' vicina al quadro), davanzale e architrave
g1 = P2(W2 + spm, -fa1)
ga, gb = P2(W2 + spm, -fa1, fdav), P2(W2 + spm, -fa1, fcima)
gcd = interseca(ga, P2(W2 + spm, -fa2, fdav), w2, (w2[0], 1))
gca = interseca(gb, P2(W2 + spm, -fa2, fcima), w2, (w2[0], 1))
f._linea(sce((W2 + spm, 0)), sce(P2(W2 + spm, -fa2 - 0.4)), "grigio", 1, "5,3")
f._linea(sce(w1), sce(g1), "verde", 2.2)
f.richiamo(sce(g1)[0], sce(g1)[1], sce(ga)[1])
for poly, op in [([fw[0], ga, gb, fw[3]], 0.3), ([fw[0], ga, gcd], 0.15), ([fw[3], gb, gca], 0.15)]:
    poligono(f, [sce(q) for q in poly], "rosso", op)
f.figura([sce(q) for q in fw], "rosso")
for a, b in [(fw[0], ga), (ga, gb), (gb, fw[3]), (ga, gcd), (gb, gca)]:
    f._linea(sce(a), sce(b), "rosso", 1.5)
# cassa per coordinate: larghezza sulla fondamentale, profondita' con Ms, altezza sulla traccia del piano
for x in (cx1, cx2):
    f._linea(sce((x, 0)), sce(P2(x, -cy2)), "grigio", 0.9, "2,3")
for x, y in [(cx2, cy1), (cx2, cy2)]:
    f.costruzione(sce(Mse), sce(P2(x, -y)))
f._linea(sce((cx2 - cy2, 0)), sce((cx2, 0)), "verde", 2.2)
f.punto(sce((cx2 - cy1, 0)), None, colore="verde")
f.punto(sce((cx2 - cy2, 0)), None, colore="verde")
f._linea(sce((cx2, 0)), sce((cx2, cH)), "verde", 3)
f.costruzione(sce((cx2, cH)), sce(O0e))
f.punto(sce((cx1, 0)), None)
f.punto(sce((cx2, 0)), None)
# la cassa: visibili la faccia davanti, la faccia destra e la faccia di sopra
C = lambda x, y, z=0.0: P2(x, -y, z)
fr = [C(cx1, cy2), C(cx2, cy2), C(cx2, cy2, cH), C(cx1, cy2, cH)]
rt = [C(cx2, cy2), C(cx2, cy1), C(cx2, cy1, cH), C(cx2, cy2, cH)]
tp = [C(cx1, cy2, cH), C(cx2, cy2, cH), C(cx2, cy1, cH), C(cx1, cy1, cH)]
for poly, op in [(fr, 0.25), (rt, 0.15), (tp, 0.08)]:
    poligono(f, [sce(q) for q in poly], "arancio", op, "arancio", 1.8)
f._linea(sce(C(cx1, cy1)), sce(C(cx2, cy1)), "arancio", 1, "4,3")
f._linea(sce(C(cx1, cy1)), sce(C(cx1, cy2)), "arancio", 1, "4,3")
f._linea(sce(C(cx1, cy1)), sce(C(cx1, cy1, cH)), "arancio", 1, "4,3")
f.testo(sce(C(cx1, cy2, cH)), "cassa", dx=-8, dy=-8, colore="arancio", dimensione=12, corsivo=False)
f.nota(14, 940, "Porta al centro: si vedono tutte e due le spalle e l'imbotte superiore. Finestra a destra: profondità con Md, altezze su tγ.", 13)
f.nota(14, 958, "Cassa: larghezza vera sulla fondamentale, profondità con Ms, altezza vera sulla verticale per il suo spigolo sul quadro.", 13)
f.salva(nome("b17-esercizio-stanza-porta-al-centro"))
print("ok")
