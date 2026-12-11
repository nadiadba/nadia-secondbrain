"""Schemi per la sbobina di geometria descrittiva del 10 dicembre (19-...):
la prospettiva a quadro inclinato dall'alto con il metodo diretto, passo per passo,
sull'esercizio della docente «PRO_q inclinato_alto_parallelepipedo2_base».

19a. Il triangolo delle fughe, l'ortocentro O0, la semicirconferenza su Fz-H, O* e il cerchio di distanza.
19b. I punti di misura Mx e My: la perpendicolare a Fx-O0 (Fy-O0) per O0 fino al cerchio di distanza,
     poi l'arco di centro Fx (Fy) fino all'orizzonte.
19c. La pianta con le misure raddoppiate: Tx, Ax, Dx -> D'; Ty, Ay, By -> B'; C' con le fughe.
19d. Le altezze: Mz sulla fuga del piano di sinistra alfa (Fx-Fz), la traccia di alfa per Tx,
     A' da Mz sulla traccia (Az), si stacca l'altezza (Ez), si riproietta da Mz sulla retta A'Fz (E').

Il triangolo delle fughe e A' sono presi dalla scheda della docente (Fx, Fy, Fz, A' e la fondamentale
nelle stesse posizioni, in scala). Il modello 3D si ricava dal triangolo: O0 e' l'ortocentro,
d^2 = -(Fx-O0).(Fy-O0), l'occhio sta a distanza d dal quadro sopra O0. Ogni punto del solido e'
calcolato in 3D e proiettato; ogni costruzione grafica e' controllata con assert.
Coordinate di disegno: orizzonte a y = 0, Fz sull'asse x = 0, y verso l'alto.

Ogni volta che si cambia un disegno alzare VER (Obsidian non ricarica le immagini con lo stesso nome).
Usa disegni_monge.py senza modificarlo.
"""
import math
import sys

sys.path.insert(0, "/Users/nadia/Documents/GitHub/nadia-secondbrain/.claude/scripts")
from disegni_monge import Figura, interseca, COLORI

OUT = "/Users/nadia/Documents/GitHub/nadia-secondbrain/anno-1/semestre-1/geometria-descrittiva/sbobine/img/"
VER = ""


def nome(n):
    return OUT + n + VER + ".svg"


def vicino(p, q, tol=0.05):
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


def gradi(c, p):
    return math.degrees(math.atan2(p[1] - c[1], p[0] - c[0]))


def arco_tra(f, c, P, Q, colore="verde", spessore=1.2, tratteggio="5,3"):
    """Arco di centro c da P a Q, per la via piu' corta."""
    a0, a1 = gradi(c, P), gradi(c, Q)
    while a1 - a0 > 180:
        a1 -= 360
    while a1 - a0 < -180:
        a1 += 360
    arco(f, c, math.dist(c, P), a0, a1, colore, spessore, tratteggio)


def poligono(f, punti, colore, opacita=0.15):
    pts = " ".join("{:.1f},{:.1f}".format(*f._s(p)) for p in punti)
    c = COLORI.get(colore, colore)
    f.parti.append(f'<polygon points="{pts}" fill="{c}" fill-opacity="{opacita}" stroke="none"/>')


def ang_retto(f, V, P, Q, lato=10):
    u = ((P[0] - V[0]) / math.dist(P, V), (P[1] - V[1]) / math.dist(P, V))
    w = ((Q[0] - V[0]) / math.dist(Q, V), (Q[1] - V[1]) / math.dist(Q, V))
    f.angolo_retto(V, u, w, lato)


def sub(a, b): return tuple(x - y for x, y in zip(a, b))
def add(a, b): return tuple(x + y for x, y in zip(a, b))
def mul(a, k): return tuple(x * k for x in a)
def dot(a, b): return sum(x * y for x, y in zip(a, b))
def unit(a): return mul(a, 1 / math.sqrt(dot(a, a)))


# ---------- i dati della scheda (in scala) ----------
Fx, Fy, Fz = (-296.0, 0.0), (296.0, 0.0), (0.0, -603.0)
YF = -378.0                                   # fondamentale
Ap = (30.0, -264.0)                           # A' dato
U = 36.0                                      # unita' dello schema
AD, AB, HH = 6.0 * U, 3.6 * U, 4.4 * U        # misure della pianta raddoppiate (6 e 3,6) e altezza

# ---------- O0, H, O*, d ----------
Hh = (Fz[0], 0.0)                             # piede dell'altezza da Fz sull'orizzonte
# ortocentro: sull'altezza da Fz (x = 0) e sull'altezza da Fx (perpendicolare a Fy-Fz)
u_ = sub(Fz, Fy)
O0 = (Fz[0], Fx[1] - (Fz[0] - Fx[0]) * u_[0] / u_[1])
assert abs(dot(sub(O0, Fy), sub(Fx, Fz))) < 1e-6          # anche l'altezza da Fy passa per O0
d = math.sqrt(-dot(sub(Fx, O0), sub(Fy, O0)))
# semicirconferenza di diametro Fz-H, perpendicolare a Fz-H per O0: O*
Cm = ((Fz[0] + Hh[0]) / 2, (Fz[1] + Hh[1]) / 2)
Rm = math.dist(Fz, Hh) / 2
Os = (O0[0] - math.sqrt(Rm ** 2 - (O0[1] - Cm[1]) ** 2), O0[1])
assert abs(math.dist(O0, Os) - d) < 1e-6                  # O0 O* = distanza principale = raggio del cerchio
print("O0", O0, "d", d, "O*", Os)

# ---------- modello 3D: quadro z = 0, occhio sopra O0 ----------
E = (O0[0], O0[1], d)
F3 = lambda P: (P[0], P[1], 0.0)
ex, ey, ez = unit(sub(F3(Fx), E)), unit(sub(F3(Fy), E)), unit(sub(F3(Fz), E))
assert abs(dot(ex, ey)) < 1e-9 and abs(dot(ex, ez)) < 1e-9 and abs(dot(ey, ez)) < 1e-9
G = (0.0, YF, 0.0)                            # un punto della fondamentale


def raggio_geometrale(P2):
    dn = sub(F3(P2), E)
    t = dot(sub(G, E), ez) / dot(dn, ez)
    return add(E, mul(dn, t))


def pr(X):
    t = E[2] / (E[2] - X[2])
    Y = add(E, mul(sub(X, E), t))
    return (Y[0], Y[1])


A3 = raggio_geometrale(Ap)
assert A3[2] < 0                              # A sta dietro il quadro
D3 = add(A3, mul(ex, AD))
B3 = add(A3, mul(ey, AB))
C3 = add(B3, mul(ex, AD))
su = lambda P: sub(P, mul(ez, HH))            # ez va verso il basso (verso Fz)
Dp, Bp, Cp = pr(D3), pr(B3), pr(C3)
Ep, Fp, Gp, Hp = pr(su(A3)), pr(su(B3)), pr(su(C3)), pr(su(D3))   # cime sopra A, B, C, D

# ---------- punti di misura ----------
def punto_di_misura_orizzontale(F, verso):
    """Perpendicolare a F-O0 per O0 fino al cerchio di distanza (punto P), arco di centro F fino all'orizzonte."""
    v = unit(sub(O0, F))
    n = (-v[1], v[0])
    if n[1] < 0:
        n = (-n[0], -n[1])                    # si prende l'incontro sopra l'orizzonte (quello sotto cade
                                              # quasi sul lato del triangolo e confonderebbe lo schema)
    P = (O0[0] + n[0] * d, O0[1] + n[1] * d)
    M = (F[0] + verso * math.dist(F, P), 0.0)
    return P, M


Px, Mx = punto_di_misura_orizzontale(Fx, +1)
Py, My = punto_di_misura_orizzontale(Fy, -1)
assert abs(math.dist(Fx, Mx) - math.dist(F3(Fx), E)) < 1e-6
assert abs(math.dist(Fy, My) - math.dist(F3(Fy), E)) < 1e-6
# Mz sulla fuga di alfa (Fx-Fz): centro Fz, raggio Fz-O* (= distanza vera occhio-Fz)
assert abs(math.dist(Fz, Os) - math.dist(F3(Fz), E)) < 1e-6
dfa = unit(sub(Fx, Fz))
Mz = (Fz[0] + dfa[0] * math.dist(Fz, Os), Fz[1] + dfa[1] * math.dist(Fz, Os))

# ---------- la pianta ----------
Tx = interseca(Fx, Ap, (-1, YF), (1, YF))
Ty = interseca(Fy, Ap, (-1, YF), (1, YF))
Ax = interseca(Mx, Ap, (-1, YF), (1, YF))
Ay = interseca(My, Ap, (-1, YF), (1, YF))
sx = 1 if Ax[0] > Tx[0] else -1
sy = 1 if Ay[0] > Ty[0] else -1
Dx = (Ax[0] + sx * AD, YF)
By = (Ay[0] + sy * AB, YF)
Dc = interseca(Mx, Dx, Tx, Fx)
Bc = interseca(My, By, Ty, Fy)
assert vicino(Dc, Dp) and vicino(Bc, Bp)
assert abs(math.dist(Tx, Ax) - math.dist(A3, F3(Tx))) < 1e-6      # sulla fondamentale la misura e' vera
Cc = interseca(Bp, Fx, Dp, Fy)
assert vicino(Cc, Cp)

# ---------- le altezze ----------
ta = dfa                                       # la traccia di alfa e' parallela alla fuga Fx-Fz
Az = interseca(Mz, Ap, Tx, add(Tx, ta))
scelta = None
for s in (1, -1):
    Ez = (Az[0] + s * ta[0] * HH, Az[1] + s * ta[1] * HH)
    if vicino(interseca(Mz, Ez, Ap, Fz), Ep):
        scelta = Ez
assert scelta
Ez = scelta
assert vicino(interseca(Ep, Fx, Dp, Fz), Hp)
assert vicino(interseca(Ep, Fy, Bp, Fz), Fp)
assert vicino(interseca(Hp, Fy, Fp, Fx), Gp)
print("Mx", Mx, "My", My, "Mz", Mz, "Tx", Tx, "Ty", Ty, "Ax", Ax, "Ay", Ay, "Dx", Dx, "By", By)
print("A'", Ap, "B'", Bp, "C'", Cp, "D'", Dp, "E'", Ep, "Az", Az, "Ez", Ez)


# ---------- disegno comune ----------
def base(f, fondamentale=True, triangolo=True, xl=-395, xr=395):
    f._linea((xl, 0), (xr, 0), "nero", 1.3)
    f.testo((xr, 0), "orizzonte", dx=-62, dy=-8, dimensione=12, corsivo=False)
    if fondamentale:
        f._linea((xl, YF), (xr, YF), "nero", 1.6)
        f.testo((xr, YF), "fondamentale", dx=-82, dy=16, dimensione=12, corsivo=False)
    if triangolo:
        f._linea(Fx, Fz, "nero", 1.3)
        f._linea(Fy, Fz, "nero", 1.3)
    f.punto(Fx, "F_x", dx=-6, dy=-10)
    f.punto(Fy, "F_y", dx=-6, dy=-10)
    f.punto(Fz, "F_z", dx=8, dy=12, colore="viola")


def solido(f, nascosti=True):
    for a, b in [(Ap, Ep), (Bp, Fp), (Dp, Hp), (Ep, Fp), (Fp, Gp), (Gp, Hp), (Hp, Ep), (Ap, Bp), (Ap, Dp)]:
        f._linea(a, b, "rosso", 2.2)
    if nascosti:
        for a, b in [(Cp, Gp), (Bp, Cp), (Cp, Dp)]:
            f._linea(a, b, "rosso", 1.1, "4,3")


# =====================================================================
# 19a. Ortocentro, semicirconferenza su Fz-H, O* e cerchio di distanza
# =====================================================================
f = Figura(820, 805, 130, "1 · Il triangolo delle fughe: ortocentro O₀, O* e il cerchio di distanza", x0=410)
base(f, fondamentale=False)
# le altezze del triangolo
f._linea(Fz, Hh, "blu", 1.3)
Kx = interseca(Fx, O0, Fy, Fz)
Ky = interseca(Fy, O0, Fx, Fz)
f._linea(Fx, Kx, "blu", 1.0, "6,4")
f._linea(Fy, Ky, "blu", 1.0, "6,4")
ang_retto(f, Hh, Fy, Fz)
ang_retto(f, Kx, Fz, Fx)
ang_retto(f, Ky, Fx, Fz)
f.punto(Hh, "H", dx=8, dy=-8)
# semicirconferenza di diametro Fz-H (a sinistra) e O*
arco(f, Cm, Rm, 90, 270, "verde", 1.4, None)
f._linea(O0, Os, "verde", 2.4)
ang_retto(f, Os, Hh, Fz, 12)
f.costruzione(Os, Hh)
f.costruzione(Os, Fz)
f.punto(Os, "O*", dx=-30, dy=-8, colore="verde")
f.testo(((O0[0] + Os[0]) / 2, O0[1]), "d", dx=-4, dy=-8, colore="verde")
# cerchio di distanza
arco(f, O0, d, 0, 360, "arancio", 1.6, None, 180)
f.testo((O0[0] + d * math.cos(math.radians(-40)), O0[1] + d * math.sin(math.radians(-40))),
        "cerchio di distanza", dx=8, dy=10, colore="arancio", dimensione=13, corsivo=False)
f.punto(O0, "O_0", dx=-30, dy=26, colore="blu")
f.testo((-400, -470), "semicirconferenza", dx=0, dy=0, colore="verde", dimensione=12, corsivo=False)
f.testo((-400, -470), "di diametro F_zH", dx=0, dy=16, colore="verde", dimensione=12, corsivo=False)
f.nota(14, 784, "Le altezze del triangolo si incontrano in O₀. Sulla semicirconferenza di diametro FzH, la perpendicolare per O₀", 13)
f.nota(14, 802, "dà O*: O₀O* = d è il raggio del cerchio di distanza.", 13)
f.salva(nome("19-quadro-inclinato-ortocentro-e-cerchio-di-distanza"))

# =====================================================================
# 19b. I punti di misura Mx e My
# =====================================================================
f = Figura(820, 840, 150, "2 · I punti di misura Mx e My sull'orizzonte", x0=410)
base(f, fondamentale=False)
arco(f, O0, d, 0, 360, "arancio", 1.0, "5,4", 180)
f.punto(O0, "O_0", dx=10, dy=20, colore="blu")
for F, P, M, nomeP, nomeM, dxP, dxM in ((Fx, Px, Mx, "(O)_x", "M_x", 8, 16), (Fy, Py, My, "(O)_y", "M_y", -40, 16)):
    f.costruzione(F, O0)
    f._linea(O0, P, "verde", 1.6)
    ang_retto(f, O0, F, P, 9)
    f.costruzione(F, P)
    arco_tra(f, F, P, M)
    f.punto(P, nomeP, dx=dxP, dy=-8, colore="verde")
    f.punto(M, nomeM, dx=-10, dy=dxM, colore="verde")
f.nota(14, 815, "Per O₀ la perpendicolare a FxO₀ fino al cerchio di distanza: (O)x. Arco di centro Fx e raggio Fx(O)x fino all'orizzonte: Mx.", 13)
f.nota(14, 833, "Lo stesso per y: perpendicolare a FyO₀, (O)y, arco di centro Fy fino all'orizzonte: My.", 13)
f.salva(nome("19-quadro-inclinato-punti-di-misura-mx-my"))

# =====================================================================
# 19c. La pianta con le misure raddoppiate
# =====================================================================
f = Figura(820, 710, 40, "3 · La pianta: A′ dai punti di misura sulla fondamentale, si staccano le misure raddoppiate", x0=410)
base(f)
f.punto(Mx, "M_x", dx=-10, dy=-10, colore="verde")
f.punto(My, "M_y", dx=-10, dy=-10, colore="verde")
# rette x e y per A' fino alla fondamentale (tracce)
f.retta(Tx, Fx, "blu", 1.2)
f.retta(Ty, Fy, "blu", 1.2)
f.punto(Tx, "T_x", dx=4, dy=18, colore="blu")
f.punto(Ty, "T_y", dx=-12, dy=18, colore="blu")
# proiezioni dai punti di misura
f.costruzione(Mx, Ax)
f.costruzione(Mx, Dx)
f.costruzione(My, Ay)
f.costruzione(My, By)
f._linea(Ax, Dx, "verde", 4)
f._linea(Ay, By, "arancio", 4)
f.punto(Ax, "A_x", dx=-8, dy=18, colore="verde")
f.punto(Dx, "D_x", dx=-10, dy=18, colore="verde")
f.punto(Ay, "A_y", dx=-6, dy=34, colore="arancio")
f.punto(By, "B_y", dx=-4, dy=34, colore="arancio")
f.testo(((Ax[0] + Dx[0]) / 2, YF), "6", dx=-4, dy=-8, colore="verde", corsivo=False)
f.testo(((Ay[0] + By[0]) / 2, YF), "3,6", dx=-10, dy=-8, colore="arancio", corsivo=False)
# chiusura con le fughe
f._linea(Bp, Fx, "grigio", 0.9, "2,3")
f._linea(Dp, Fy, "grigio", 0.9, "2,3")
f.figura([Ap, Bp, Cp, Dp], "blu")
f.punto(Ap, "A′", dx=-4, dy=18, colore="rosso")
f.punto(Bp, "B′", dx=8, dy=6, colore="blu")
f.punto(Cp, "C′", dx=-6, dy=-10, colore="blu")
f.punto(Dp, "D′", dx=-24, dy=6, colore="blu")
f.nota(14, 690, "x: A′Fx fino alla fondamentale (Tx); A′ da Mx sulla fondamentale (Ax); si stacca 6, si riproietta da Mx: D′.", 13)
f.nota(14, 708, "y: lo stesso con Ty, My e la misura 3,6: B′. C′ si trova con le fughe: B′Fx incontra D′Fy.", 13)
f.salva(nome("19-quadro-inclinato-pianta-misure-raddoppiate"))

# =====================================================================
# 19d. Le altezze con Mz sulla traccia del piano di sinistra
# =====================================================================
f = Figura(820, 710, 40, "4 · Le altezze: A′ da Mz sulla traccia di α, si stacca l'altezza, si riproietta sulla retta A′Fz", x0=410)
base(f)
f._linea(Fx, Fz, "viola", 2.0)
f.testo((Fz[0] + (Fx[0] - Fz[0]) * 0.55, Fz[1] + (Fx[1] - Fz[1]) * 0.55), "fuga di α", dx=-74, dy=4,
        colore="viola", dimensione=12, corsivo=False)
# Mz con l'arco di centro Fz e raggio FzO*
arco_tra(f, Fz, Os, Mz)
f.punto(Os, "O*", dx=-30, dy=20, colore="verde")
f.costruzione(Fz, Os)
f.punto(Mz, "M_z", dx=10, dy=-8, colore="verde")
# traccia di alfa per Tx, parallela alla fuga
L1, L2 = -60, 320
f._linea(add(Tx, mul(ta, L1)), add(Tx, mul(ta, L2)), "nero", 2.2)
f.testo(add(Tx, mul(ta, L2)), "traccia di α", dx=8, dy=0, dimensione=12, corsivo=False)
f.retta(Tx, Fx, "blu", 1.0)
f.punto(Tx, "T_x", dx=6, dy=18, colore="blu")
# verticali in prospettiva: vanno in Fz
for p in (Ap, Bp, Dp, Cp):
    f._linea(p, Fz, "grigio", 0.8, "2,4")
f.costruzione(Mz, Az)
f.costruzione(Mz, Ez)
f._linea(Az, Ez, "verde", 4)
f.punto(Az, "A_z", dx=10, dy=6, colore="verde")
f.punto(Ez, "E_z", dx=12, dy=12, colore="verde")
f.testo(((Az[0] + Ez[0]) / 2, (Az[1] + Ez[1]) / 2), "h", dx=8, dy=0, colore="verde")
f._linea(Ep, Fx, "grigio", 0.9, "2,3")
f._linea(Ep, Fy, "grigio", 0.9, "2,3")
poligono(f, [Ep, Fp, Gp, Hp], "rosso", 0.1)
solido(f)
f.punto(Ap, "A′", dx=-6, dy=18, colore="rosso")
f.punto(Ep, "E′", dx=-24, dy=-6, colore="rosso")
f.nota(14, 690, "Fuga di α = FxFz; Mz su di essa (arco di centro Fz e raggio FzO*). La traccia di α passa per Tx, parallela alla fuga.", 13)
f.nota(14, 708, "A′ da Mz sulla traccia: Az; si stacca l'altezza h (raddoppiata): Ez; da Mz su A′Fz: E′. Poi si chiude con le fughe.", 13)
f.salva(nome("19-quadro-inclinato-altezze-con-mz"))
