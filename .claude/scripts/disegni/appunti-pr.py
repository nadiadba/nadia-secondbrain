"""Disegni nuovi per gli appunti di prospettiva (appunti/PR 1 ... PR 5) e per gli esercizi della sezione 5.

Le altre immagini degli appunti PR si riusano dalle bozze (b13-, b14-, b16-) e dalle sbobine (13-, 14-, 16-).
Qui ci sono solo quelle che mancavano:
- ap-pr-spazio-piano-proiettante: il punto C con il raggio e il piano proiettante, nello spazio;
- ap-pr-spazio-parallele-stessa-fuga: due rette parallele del geometrale hanno la stessa fuga;
- ap-pr-esercizio-quadrato-punto-di-distanza: prospettiva centrale di un quadrato (esercizio proposto);
- ap-pr-esercizio-triangolo-60: triangolo con un angolo di 60 gradi senza pianta (esercizio proposto).

Convenzioni come in geometria-bozze-prospettiva.py: sul foglio l'orizzonte e' a quota 0, la fondamentale
sotto a distanza h, O* sotto O0 a distanza d; un punto (X, Y) del geometrale (Y = profondita' oltre il quadro)
ha prospettiva (X d/(d+Y), -h d/(d+Y)). Ogni costruzione e' controllata con questi conti (assert).
Ogni volta che si cambia un disegno alzare VER e aggiornare gli embed.
"""
import math
import sys

sys.path.insert(0, "/Users/nadia/Documents/GitHub/nadia-secondbrain/.claude/scripts")
from disegni_monge import Figura, interseca, COLORI

OUT = "/Users/nadia/Documents/GitHub/nadia-secondbrain/anno-1/semestre-1/geometria-descrittiva/bozze/img/"
CAM = (1.0, -0.7, 1.2)
VER = ""


def nome(n):
    return OUT + n + VER + ".svg"


def arco(f, c, r, a0, a1, colore="grigio", spessore=1, tratteggio="4,3", n=60):
    pts = []
    for i in range(n + 1):
        a = math.radians(a0 + (a1 - a0) * i / n)
        pts.append(f._s((c[0] + r * math.cos(a), c[1] + r * math.sin(a))))
    dd = "M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    dash = f' stroke-dasharray="{tratteggio}"' if tratteggio else ""
    f.parti.append(f'<path d="{dd}" fill="none" stroke="{COLORI.get(colore, colore)}" '
                   f'stroke-width="{spessore}"{dash}/>')


def prosp(X, Y, d, h):
    k = d / (d + Y)
    return (X * k, -h * k)


def allineati(a, b, c, tol=0.05):
    return abs((b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])) / math.dist(a, b) < tol


class Spazio:
    def __init__(self, f, w=None):
        w = w or CAM
        n = math.sqrt(sum(c * c for c in w))
        fw = [-c / n for c in w]
        r = (fw[1], -fw[0], 0.0)
        rn = math.hypot(r[0], r[1])
        self.r = (r[0] / rn, r[1] / rn, 0.0)
        self.u = (self.r[1] * fw[2] - self.r[2] * fw[1], self.r[2] * fw[0] - self.r[0] * fw[2],
                  self.r[0] * fw[1] - self.r[1] * fw[0])
        self.f = f

    def p(self, P):
        return (sum(P[j] * self.r[j] for j in range(3)), sum(P[j] * self.u[j] for j in range(3)))

    def linea(self, a, b, colore="nero", spessore=1.4, tratteggio=None):
        self.f._linea(self.p(a), self.p(b), colore, spessore, tratteggio)

    def poligono(self, punti, colore, opacita=0.12, bordo=None, spessore=1):
        pts = " ".join("{:.1f},{:.1f}".format(*self.f._s(self.p(q))) for q in punti)
        c = COLORI.get(colore, colore)
        b = f' stroke="{COLORI.get(bordo, bordo)}" stroke-width="{spessore}"' if bordo else ' stroke="none"'
        self.f.parti.append(f'<polygon points="{pts}" fill="{c}" fill-opacity="{opacita}"{b}/>')

    def punto(self, P, etichetta=None, dx=6, dy=-6, colore="nero"):
        self.f.punto(self.p(P), etichetta, dx, dy, colore)

    def testo(self, P, t, dx=6, dy=-6, colore="nero", dimensione=14, corsivo=True):
        self.f.testo(self.p(P), t, dx, dy, colore, dimensione, corsivo)


def buca_quadro(O, P):
    t = -O[1] / (P[1] - O[1])
    return tuple(O[j] + t * (P[j] - O[j]) for j in range(3))


def scena(f, S, d, h, Xa, Xb, Yf=180, Zq=190):
    S.poligono([(Xa - 20, -d - 20, 0), (Xb, -d - 20, 0), (Xb, Yf, 0), (Xa - 20, Yf, 0)], "#c9b98f", 0.18, "#b5a77f")
    S.testo((Xb, Yf - 10, 0), "geometrale", dx=-90, dy=-4, colore="#8a7a4f", dimensione=13, corsivo=False)
    S.poligono([(Xa, 0, 0), (Xb, 0, 0), (Xb, 0, Zq), (Xa, 0, Zq)], "#7fa6c9", 0.22, "#5d88b0", 1.2)
    S.testo((Xa, 0, Zq), "quadro", dx=4, dy=16, colore="#3f6b94", dimensione=13, corsivo=False)
    S.linea((Xa, 0, 0), (Xb, 0, 0), "nero", 2.2)
    S.testo((Xb, 0, 0), "fondamentale", dx=6, dy=10, dimensione=13, corsivo=False)
    S.linea((Xa, 0, h), (Xb, 0, h), "nero", 2.2)
    S.testo((Xa, 0, h), "orizzonte", dx=-66, dy=4, dimensione=13, corsivo=False)
    O = (0, -d, h)
    S.linea((0, -d, 0), O, "grigio", 3)
    S.punto(O, "O", dx=-18, dy=-6)
    return O


# =============================================================================================
# 1. Nello spazio: il punto C con il raggio proiettante e il piano proiettante
# =============================================================================================
d, h = 170, 85
f = Figura(760, 560, 270, "Nello spazio: il punto C con il raggio e il piano proiettante", x0=330)
S = Spazio(f)
O = scena(f, S, d, h, -150, 230)
O0 = (0, 0, h)
S.punto(O0, "O_0", dx=-6, dy=-10)
A, B, C, D = (-20, 0, 0), (60, 0, 0), (60, 80, 0), (-20, 80, 0)
S.poligono([A, B, C, D], "blu", 0.18, "blu", 1.8)
S.punto(A, "A ≡ A′", dx=-62, dy=14, colore="blu")
S.punto(B, "B ≡ B′", dx=4, dy=16, colore="blu")
S.punto(C, "C", dx=6, dy=-4, colore="blu")
S.punto(D, "D", dx=-16, dy=-6, colore="blu")
# il piano proiettante: verticale, contiene O e C (dal piede di O fino oltre C)
piede = (0, -d, 0)
oltre = (60 + 60 * 25 / 250, 105, 0)
Ztop = h + 35
S.poligono([piede, oltre, (oltre[0], oltre[1], Ztop), (0, -d, Ztop)], "verde", 0.13, "verde", 1)
S.testo((0, -d, Ztop), "piano proiettante", dx=-40, dy=-8, colore="verde", dimensione=12, corsivo=False)
# la retta in cui il piano proiettante taglia il quadro: verticale
Xq = 60 * d / (d + 80)
S.linea((Xq, 0, 0), (Xq, 0, Ztop), "rosso", 1.6, "6,3")
# r' = B O0 (r e' perpendicolare al quadro)
S.linea(B, O0, "rosso", 2)
S.linea(B, C, "blu", 2.4)
S.testo(((B[0] + C[0]) / 2, 40, 0), "r", dx=14, dy=14, colore="blu")
# raggio proiettante
Cp = buca_quadro(O, C)
assert abs(Cp[0] - Xq) < 1e-9
s_ = (60 - Cp[0]) / 60
assert abs(Cp[2] - s_ * h) < 1e-9   # C' sta su r' = B O0
S.linea(O, C, "rosso", 1.2, "5,3")
S.punto(Cp, "C′", dx=8, dy=4, colore="rosso")
S.testo((60 - 0.75 * 60, 0, 0.75 * h), "r′", dx=6, dy=-2, colore="rosso")
f.nota(16, 520, "Il raggio OC buca il quadro in C′. Il piano proiettante (verticale, verde) taglia il quadro lungo la verticale rossa:", 13)
f.nota(16, 538, "C′ sta su questa verticale e sulla retta r′ = B′O₀. Dall'alto il piano e il raggio si vedono come una sola retta.", 13)
f.salva(nome("ap-pr-spazio-piano-proiettante"))

# =============================================================================================
# 2. Nello spazio: rette parallele del geometrale hanno la stessa fuga
# =============================================================================================
d, h = 170, 85
f = Figura(760, 560, 270, "Nello spazio: rette parallele hanno la stessa fuga", x0=300)
S = Spazio(f)
Xa, Xb = -150, 280
O = scena(f, S, d, h, Xa, Xb)
th = math.radians(40)
u = (math.cos(th), math.sin(th), 0)
Fr = (d / math.tan(th), 0, h)
for X0, lab in [(-90, "r"), (10, "s")]:
    T = (X0, 0, 0)
    L = 200
    E = (X0 + L * u[0], L * u[1], 0)
    S.linea(T, E, "blu", 2.4)
    S.testo(E, lab, dx=4, dy=-4, colore="blu")
    S.punto(T, "T_" + lab, dx=-22, dy=14, colore="blu")
    S.linea(T, Fr, "rosso", 2)
    # un punto della retta e la sua prospettiva sulla retta T-F
    P = (X0 + 120 * u[0], 120 * u[1], 0)
    Pp = buca_quadro(O, P)
    # P' sta su T F_r
    v1 = (Fr[0] - T[0], Fr[2] - T[2])
    v2 = (Pp[0] - T[0], Pp[2] - T[2])
    assert abs(v1[0] * v2[1] - v1[1] * v2[0]) < 1e-6
    S.linea(O, P, "grigio", 1, "4,3")
    S.punto(P, None, colore="blu")
    S.punto(Pp, None, colore="rosso")
    S.testo(((T[0] + Fr[0]) * 0.45, 0, h * 0.45), lab + "′", dx=-14, dy=-6, colore="rosso")
S.linea(O, Fr, "verde", 1.4, "6,3")
S.testo(((O[0] + Fr[0]) / 2, (O[1] + Fr[1]) / 2, h), "parallela a r e a s per O", dx=-60, dy=40, colore="verde",
        dimensione=12, corsivo=False)
S.punto(Fr, "F_r ≡ F_s", dx=6, dy=-8, colore="verde")
f.nota(16, 520, "r e s sono parallele: da O si conduce una sola parallela, che arriva sull'orizzonte in un solo punto.", 13)
f.nota(16, 538, "Quindi r′ e s′ partono da tracce diverse ma concorrono nella stessa fuga F_r ≡ F_s.".replace("F_r", "Fᵣ").replace("F_s", "Fₛ"), 13)
f.salva(nome("ap-pr-spazio-parallele-stessa-fuga"))

# =============================================================================================
# 3. Esercizio proposto: prospettiva centrale di un quadrato con il punto di distanza
# =============================================================================================
d, h = 150, 70
f = Figura(760, 330, 110, "Esercizio: il quadrato in prospettiva centrale con il punto di distanza", x0=380)
f._linea((-350, 0), (350, 0), "nero", 1.6)
f.testo((350, 0), "orizzonte", dx=-70, dy=-8, corsivo=False, dimensione=13)
f._linea((-350, -h), (350, -h), "nero", 1.6)
f.testo((-350, -h), "fondamentale", dx=2, dy=-8, corsivo=False, dimensione=13)
arco(f, (0, 0), d, 180, 360, "grigio", 1, "2,4")
f.testo((-d * 0.8, -d * 0.6), "cerchio di distanza", dx=-130, dy=4, colore="grigio", corsivo=False, dimensione=12)
f.punto((0, 0), "O_0", dx=-8, dy=-10)
f.punto((0, -d), "O*", dx=8, dy=4)
f._linea((0, 0), (0, -d), "grigio", 1, "4,3")
Dd, Ds = (d, 0), (-d, 0)
f.punto(Dd, "D_d", dx=4, dy=-10, colore="verde")
f.punto(Ds, "D_s", dx=-26, dy=-10, colore="verde")
L = 100
Ap, Bp = (-60, -h), (-60 + L, -h)
Cp = prosp(-60 + L, L, d, h)
Dp = prosp(-60, L, d, h)
# controlli
assert allineati(Bp, (0, 0), Cp) and allineati(Ap, (0, 0), Dp)
assert allineati(Ap, Dd, Cp)
assert abs(Cp[1] - Dp[1]) < 1e-9
# rette verso O0 (lati perpendicolari al quadro), costruzione
f._linea(Ap, (0, 0), "grigio", 1, "5,4")
f._linea(Bp, (0, 0), "grigio", 1, "5,4")
f._linea(Ap, Dd, "verde", 1.2, "6,3")
f._linea((0, -d), Dd, "verde", 1, "3,3")
f.figura([Ap, Bp, Cp, Dp], "rosso")
f.punto(Ap, "A′", dx=-20, dy=16, colore="rosso")
f.punto(Bp, "B′", dx=4, dy=16, colore="rosso")
f.punto(Cp, "C′", dx=6, dy=-4, colore="rosso")
f.punto(Dp, "D′", dx=-22, dy=-4, colore="rosso")
f.nota(16, 300, "AB sta sulla fondamentale. A′D′ e B′C′ vanno in O₀; la diagonale A′C′ va nel punto di distanza a destra e dà C′;", 13)
f.nota(16, 318, "D′C′ è parallelo alla fondamentale perché DC è parallelo al quadro.", 13)
f.salva(nome("ap-pr-esercizio-quadrato-punto-di-distanza"))

# =============================================================================================
# 4. Esercizio proposto: triangolo con un angolo di 60 gradi, senza pianta
# =============================================================================================
d, h = 200, 110
f = Figura(760, 430, 150, "Esercizio: un triangolo con l'angolo di 60° in A, senza pianta", x0=380)
al, be = math.radians(40), math.radians(100)
A = (-20.0, 70.0)
AB, AC = 150.0, 120.0
B = (A[0] + AB * math.cos(al), A[1] + AB * math.sin(al))
C = (A[0] + AC * math.cos(be), A[1] + AC * math.sin(be))
Fr, Fs = (d / math.tan(al), 0), (d / math.tan(be), 0)
Os = (0, -d)
# angolo in O*
a1 = math.degrees(math.atan2(Fr[1] - Os[1], Fr[0] - Os[0]))
a2 = math.degrees(math.atan2(Fs[1] - Os[1], Fs[0] - Os[0]))
assert abs(abs(a2 - a1) - 60) < 1e-6
Tr = (A[0] - A[1] / math.tan(al), -h)
Ts = (A[0] - A[1] / math.tan(be), -h)
lr, ls = math.dist(Fr, Os), math.dist(Fs, Os)
TA_r = A[1] / math.sin(al)
TA_s = A[1] / math.sin(be)
Ap, Bp, Cp = prosp(*A, d, h), prosp(*B, d, h), prosp(*C, d, h)
# punto di misura di r: dalla parte opposta alla fuga rispetto alle misure
Mr = (Fr[0] - lr, 0)
Ar = (Tr[0] + TA_r, -h)
Br = (Ar[0] + AB, -h)
assert allineati(Mr, Ar, Ap) and allineati(Mr, Br, Bp)
Ms = (Fs[0] + ls, 0)
As = (Ts[0] - TA_s, -h)
Cs = (As[0] - AC, -h)
assert allineati(Ms, As, Ap) and allineati(Ms, Cs, Cp)
assert allineati(Tr, Fr, Ap) and allineati(Ts, Fs, Ap)
# disegno
f._linea((-360, 0), (360, 0), "nero", 1.6)
f.testo((360, 0), "orizzonte", dx=-70, dy=-8, corsivo=False, dimensione=13)
f._linea((-360, -h), (360, -h), "nero", 1.6)
f.testo((-360, -h), "fondamentale", dx=2, dy=14, corsivo=False, dimensione=13)
f.punto((0, 0), "O_0", dx=-8, dy=-10)
f.punto(Os, "O*", dx=8, dy=4)
f._linea((0, 0), Os, "grigio", 1, "4,3")
f._linea(Os, Fr, "verde", 1.2)
f._linea(Os, Fs, "verde", 1.2)
arco(f, Os, 34, a1, a2, "verde", 1.4, None)
f.testo(Os, "60°", dx=-10, dy=-42, colore="verde", corsivo=False, dimensione=13)
f.punto(Fr, "F_r", dx=4, dy=-10, colore="verde")
f.punto(Fs, "F_s", dx=-24, dy=-10, colore="verde")
# archi dei punti di misura
arco(f, Fr, lr, math.degrees(math.atan2(-d, Os[0] - Fr[0])), -180, "arancio", 1, "3,3")
arco(f, Fs, ls, 0, math.degrees(math.atan2(-d, Os[0] - Fs[0])), "arancio", 1, "3,3")
f.punto(Mr, "M_r", dx=-12, dy=-10, colore="arancio")
f.punto(Ms, "M_s", dx=4, dy=-10, colore="arancio")
# rette r' e s'
f._linea(Tr, Fr, "rosso", 1.2)
f._linea(Ts, Fs, "rosso", 1.2)
f.punto(Tr, "T_r′", dx=-24, dy=18, colore="rosso")
f.punto(Ts, "T_s′", dx=-30, dy=18, colore="rosso")
# proiezioni dai punti di misura
for M, P, Q in [(Mr, Ar, Ap), (Mr, Br, Bp), (Ms, As, Ap), (Ms, Cs, Cp)]:
    f._linea(M, P, "arancio", 0.9, "5,3")
f.punto(Ar, "A_r", dx=4, dy=18, colore="arancio")
f.punto(Br, "B_r", dx=-6, dy=16, colore="arancio")
f.punto(As, "A_s", dx=-6, dy=16, colore="arancio")
f.punto(Cs, "C_s", dx=-6, dy=16, colore="arancio")
f.figura([Ap, Bp, Cp], "blu")
f.punto(Ap, "A′", dx=-24, dy=4, colore="blu")
f.punto(Bp, "B′", dx=6, dy=-4, colore="blu")
f.punto(Cp, "C′", dx=-22, dy=-4, colore="blu")
f.nota(16, 400, "AB sta su r (fuga Fᵣ), AC su s (fuga Fₛ): l'angolo FᵣO*Fₛ è l'angolo vero di 60°. AB si misura con Mᵣ, AC con Mₛ;", 13)
f.nota(16, 418, "il lato B′C′ si ottiene unendo i due punti trovati.", 13)
f.salva(nome("ap-pr-esercizio-triangolo-60"))
print("ok")
