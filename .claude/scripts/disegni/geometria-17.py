"""Schemi per la sbobina di geometria descrittiva del 3 dicembre (17-...):
le altezze nella prospettiva a quadro inclinato e la prospettiva centrale di una stanza.

17a. Quadro inclinato: l'altezza di uno spigolo con il punto di misura Mz delle verticali del piano beta.
     Il quadro e' inclinato (guardo verso l'alto): le verticali concorrono in Fz. Ogni punto e' calcolato
     proiettando dal punto di vista sul quadro inclinato (coordinate vere sul quadro), e la costruzione
     grafica (Mz, traccia di beta) e' controllata con assert.
17b. La pianta della stanza con il quadro sulla parete di fondo e il punto di vista.
17c. La prospettiva centrale: parete di fondo in vera grandezza, O0, cerchio di distanza, Ms e Md,
     la profondita' della finestra (punti 1 e 2) e le altezze sulla traccia del piano della parete.
17d. Lo spessore del muro: l'imbotte della finestra e della porta.

Prospettiva centrale: X lungo il quadro, Y profondita' (Y < 0 = davanti al quadro, verso chi guarda),
Z quota. Occhio in (xe, -d, h). Il punto va in (xe + (X - xe) k, h + (Z - h) k) con k = d / (d + Y).

Usa disegni_monge.py senza modificarlo.
"""
import math
import sys

sys.path.insert(0, "/Users/nadia/Documents/GitHub/nadia-secondbrain/.claude/scripts")
from disegni_monge import Figura, interseca, COLORI

OUT = "/Users/nadia/Documents/GitHub/nadia-secondbrain/anno-1/semestre-1/geometria-descrittiva/sbobine/img/"


def arco(f, c, r, a0, a1, colore="grigio", spessore=1, tratteggio="4,3", n=80):
    pts = []
    for i in range(n + 1):
        a = math.radians(a0 + (a1 - a0) * i / n)
        pts.append(f._s((c[0] + r * math.cos(a), c[1] + r * math.sin(a))))
    d = "M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    dash = f' stroke-dasharray="{tratteggio}"' if tratteggio else ""
    f.parti.append(f'<path d="{d}" fill="none" stroke="{COLORI.get(colore, colore)}" '
                   f'stroke-width="{spessore}"{dash}/>')


def bianco(f, y):
    f.parti.append(f'<rect x="8" y="{y - 15}" width="804" height="22" fill="#ffffff"/>')


def vicino(p, q, tol=0.01):
    return math.dist(p, q) < tol


def poligono(f, punti, colore, opacita=0.15):
    pts = " ".join("{:.1f},{:.1f}".format(*f._s(p)) for p in punti)
    c = COLORI.get(colore, colore)
    f.parti.append(f'<polygon points="{pts}" fill="{c}" fill-opacity="{opacita}" stroke="none"/>')


# ---------- vettori 3D ----------
def sub(a, b): return tuple(x - y for x, y in zip(a, b))
def add(a, b): return tuple(x + y for x, y in zip(a, b))
def mul(a, k): return tuple(x * k for x in a)
def dot(a, b): return sum(x * y for x, y in zip(a, b))
def cross(a, b): return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


# =====================================================================
# 17a. Prospettiva a quadro inclinato dall'alto: l'altezza con Mz
# =====================================================================
# Come nell'esercizio della docente «PRO_q inclinato_alto_parallelepipedo2_base»: chi guarda sta in alto,
# il quadro e' inclinato (la parte alta si allontana), l'orizzonte sta in alto con le fughe Fx e Fy,
# le verticali concorrono in Fz, sotto la fondamentale.
S = 1.2                                    # scala del disegno
hE, Dq, t = 150.0 * S, 100.0 * S, math.radians(40)
E = (0, 0, hE)                             # occhio
G0 = (0, Dq, 0.0)                          # punto della fondamentale sotto O0
ex = (1, 0, 0.0)
w = (0, math.sin(t), math.cos(t))          # "su" del quadro
nq = cross(ex, w)


def q2(X):
    return (dot(sub(X, G0), ex), dot(sub(X, G0), w))


def pr(P):
    s = dot(nq, sub(G0, E)) / dot(nq, sub(P, E))
    return q2(add(E, mul(sub(P, E), s)))


def fuga3(v):
    lam = dot(nq, sub(G0, E)) / dot(nq, v)
    return add(E, mul(v, lam))


Fz3 = fuga3((0, 0, 1))
Fz = q2(Fz3)
assert Fz[1] < 0                            # Fz sotto la fondamentale
th = math.radians(42)
ux = (math.cos(th), math.sin(th), 0)        # retta r (lato AB): fuga Fx
uy = (-math.sin(th), math.cos(th), 0)       # lato AD: fuga Fy
Fx, Fy = q2(fuga3(ux)), q2(fuga3(uy))
yo = Fx[1]                                  # quota dell'orizzonte nel disegno
O0 = q2(sub(E, mul(nq, dot(sub(E, G0), nq))))
assert abs(Fy[1] - yo) < 1e-6 and abs(O0[0]) < 1e-9 and abs(Fz[0]) < 1e-9

# il parallelepipedo: base ABCD sul geometrale, dietro il quadro; altezza H
Tr3 = (-95.0 * S, Dq, 0)                    # traccia di r sulla fondamentale
A3 = add(Tr3, mul(ux, 40 * S))
B3 = add(A3, mul(ux, 100 * S))
D3 = add(A3, mul(uy, 60 * S))
C3 = add(B3, mul(uy, 60 * S))
H = 95.0 * S
Tr = q2(Tr3)
Ap, Bp, Cp, Dp = pr(A3), pr(B3), pr(C3), pr(D3)
up = lambda P: add(P, (0, 0, H))
At, Bt, Ct, Dt = pr(up(A3)), pr(up(B3)), pr(up(C3)), pr(up(D3))
# traccia del piano verticale beta (contiene r): parallela alla fuga Fx-Fz, per Tr
dbeta = (Fx[0] - Fz[0], Fx[1] - Fz[1])
lb = math.hypot(*dbeta)
dbeta = (dbeta[0] / lb, dbeta[1] / lb)      # verso l'alto (da Fz verso Fx)
s0 = -dot(nq, sub(A3, G0)) / dot(nq, (0, 0, 1))
TA = q2(add(A3, (0, 0, s0)))                # dove la verticale per A buca il quadro
assert abs((TA[0] - Tr[0]) * dbeta[1] - (TA[1] - Tr[1]) * dbeta[0]) < 1e-6
# Mz: sulla fuga di beta, a distanza |occhio-Fz| da Fz; si sceglie il verso che fa tornare la costruzione
dEF = math.dist(E, Fz3)
scelta = None
for sm in (-1, 1):
    Mz = (Fz[0] + sm * dbeta[0] * dEF, Fz[1] + sm * dbeta[1] * dEF)
    Ab = interseca(Mz, Ap, Tr, (Tr[0] + dbeta[0], Tr[1] + dbeta[1]))
    for sh in (1, -1):
        Hb = (Ab[0] + sh * dbeta[0] * H, Ab[1] + sh * dbeta[1] * H)
        if vicino(interseca(Mz, Hb, Ap, Fz), At, 0.05):
            scelta = (Mz, Ab, Hb)
assert scelta
Mz, Ab, Hb = scelta
assert vicino(interseca(At, Fx, Bp, Fz), Bt, 0.05)
assert vicino(interseca(Bt, Fy, Cp, Fz), Ct, 0.05)
assert vicino(interseca(At, Fy, Dp, Fz), Dt, 0.05)
print("17a", "Fz", Fz, "Fx", Fx, "Fy", Fy, "Mz", Mz, "Ab", Ab, "Hb", Hb, "At", At, "Tr", Tr)

xs = [Fx[0], Fy[0], Mz[0]]
f = Figura(820, 540, 290, "Quadro inclinato dall'alto: l'altezza dello spigolo per A′ con il punto di misura Mz", x0=410)
f._linea((-400, 0), (400, 0), "nero", 1.6)
f.testo((400, 0), "fondamentale", dx=-82, dy=16, dimensione=12, corsivo=False)
f._linea((-400, yo), (400, yo), "nero", 1.2)
f.testo((400, yo), "orizzonte", dx=-62, dy=-8, dimensione=12, corsivo=False)
f.punto(O0, "O_0", dx=-12, dy=18)
f.punto(Fz, "F_z", dx=10, dy=10, colore="viola")
f.punto(Fx, "F_x", dx=-4, dy=-10)
f.punto(Fy, "F_y", dx=-6, dy=-10)
# fuga del piano beta (Fx-Fz) e Mz
f._linea(Fx, Fz, "viola", 1, "6,4")
f.testo((Fz[0] + (Fx[0] - Fz[0]) * 0.18, Fz[1] + (Fx[1] - Fz[1]) * 0.18), "fuga di β", dx=10, dy=4,
        dimensione=12, colore="viola", corsivo=False)
f.punto(Mz, "M_z", dx=10, dy=4, colore="verde")
# traccia del piano beta: per Tr, parallela alla fuga
L1, L2 = -150, 150
f._linea((Tr[0] + dbeta[0] * L1, Tr[1] + dbeta[1] * L1), (Tr[0] + dbeta[0] * L2, Tr[1] + dbeta[1] * L2), "nero", 2)
tb = (Tr[0] + dbeta[0] * L1, Tr[1] + dbeta[1] * L1)
f.testo(tb, "traccia di β", dx=-84, dy=0, dimensione=12, corsivo=False)
f.punto(Tr, "T_r′", dx=-30, dy=16, colore="rosso")
# r' e la pianta
f.retta(Tr, Fx, "rosso", 1.3)
f.testo(((Tr[0] + Fx[0]) / 2, (Tr[1] + Fx[1]) / 2), "r′", dx=6, dy=14, colore="rosso")
f._linea(Ap, Fy, "grigio", 0.9, "2,3")
f._linea(Bp, Fy, "grigio", 0.9, "2,3")
f._linea(Dp, Fx, "grigio", 0.9, "2,3")
f.figura([Ap, Bp, Cp, Dp], "blu")
# le verticali vanno in Fz
for p in (Ap, Bp, Cp, Dp):
    f._linea(p, Fz, "grigio", 0.8, "2,4")
# costruzione dell'altezza
f.costruzione(Mz, Ab)
f.costruzione(Mz, Hb)
f._linea(Ab, Hb, "verde", 4)
f.punto(Ab, "A_β", dx=-30, dy=4, colore="verde")
f.punto(Hb, None, colore="verde")
f.testo(((Ab[0] + Hb[0]) / 2, (Ab[1] + Hb[1]) / 2), "H", dx=-22, dy=-2, colore="verde")
f.costruzione(At, Fx)
f._linea(Bt, Fy, "grigio", 0.9, "2,3")
f._linea(At, Fy, "grigio", 0.9, "2,3")
# il solido (visto dall'alto: si vede la faccia superiore; base nascosta dietro)
for a, b in [(Ap, At), (Bp, Bt), (Dp, Dt), (At, Bt), (Bt, Ct), (Ct, Dt), (Dt, At), (Ap, Bp), (Ap, Dp)]:
    f._linea(a, b, "rosso", 2)
f._linea(Cp, Ct, "rosso", 1.1, "4,3")
f._linea(Bp, Cp, "rosso", 1.1, "4,3")
f._linea(Cp, Dp, "rosso", 1.1, "4,3")
f.punto(Ap, "A′", 8, 16, "blu")
f.punto(Bp, "B′", 8, 14, "blu")
f.punto(At, None, colore="rosso")
f.nota(14, 532, "A′ da Mz sulla traccia di β (Aβ), si stacca H, si riproietta da Mz sulla retta A′Fz (la verticale per A).", 13)
f.salva(OUT + "17-quadro-inclinato-altezza-con-mz.svg")


# =====================================================================
# Dati comuni della stanza (in metri)
# =====================================================================
W, HR, L = 5.0, 3.0, 3.0           # larghezza, altezza, profondita' della stanza
d, h, xe = 6.0, 1.5, 2.5           # distanza, altezza dell'occhio, punto di vista al centro
a1, a2 = 0.8, 2.0                  # finestra sulla parete sinistra: punti 1 e 2 (distanza dalla parete di fondo)
dav, hf = 1.0, 2.2                 # davanzale e cima della finestra
x3, x4, hp = 1.3, 2.3, 2.4         # porta sulla parete di fondo: punti 3 e 4, altezza
sp = 0.4                           # spessore del muro (esagerato, come alla lavagna)
spp = 0.8                          # profondita' del muro della porta, ancora piu' esagerata per vederla


def P(X, Y, Z=0.0):
    k = d / (d + Y)
    return (xe + (X - xe) * k, h + (Z - h) * k)


O0c = (xe, h)
Ms, Md = (xe - d, h), (xe + d, h)
Osc = (xe, h - d)


# =====================================================================
# 17b. La pianta della stanza
# =====================================================================
s = 40.0
g = Figura(820, 330, 60, "La pianta della stanza: il quadro sulla parete di fondo", x0=310)


def pp(X, Y):            # pianta: la parete di fondo in alto, chi guarda in basso
    return (X * s, Y * s)


# muri (spessore sp) tratteggiati come alla lavagna, interno pieno
muro = [(-sp, sp), (W + sp, sp), (W + sp, -L), (W, -L), (W, 0), (0, 0), (0, -L), (-sp, -L)]
g.parti.append('<polygon points="' + " ".join("{:.1f},{:.1f}".format(*g._s(pp(*q))) for q in muro) +
               '" fill="#8a8a8a" fill-opacity="0.25" stroke="#1f1f1f" stroke-width="1.4"/>')
# vani di porta e finestra (bianchi)
for q in ([(x3, 0), (x4, 0), (x4, sp), (x3, sp)], [(-sp, -a1), (0, -a1), (0, -a2), (-sp, -a2)]):
    g.parti.append('<polygon points="' + " ".join("{:.1f},{:.1f}".format(*g._s(pp(*r))) for r in q) +
                   '" fill="#ffffff" stroke="#1f1f1f" stroke-width="1.2"/>')
g.testo(pp((x3 + x4) / 2, sp), "porta", dx=-14, dy=-8, dimensione=12, corsivo=False)
g.testo(pp(-sp, -(a1 + a2) / 2), "finestra", dx=-56, dy=4, dimensione=12, corsivo=False)
g.punto(pp(x3, 0), "3", dx=-4, dy=16)
g.punto(pp(x4, 0), "4", dx=-4, dy=16)
g.punto(pp(0, -a1), "1", dx=8, dy=5)
g.punto(pp(0, -a2), "2", dx=8, dy=5)
# il quadro sulla parete di fondo
g._linea(pp(-1.6, 0), pp(W + 1.6, 0), "blu", 2.2)
g.testo(pp(-1.6, 0), "quadro π", dx=-56, dy=4, dimensione=13, colore="blu", corsivo=False)
# punto di vista e raggi verso gli spigoli
Ov = pp(xe, -d)
g.punto(Ov, "O*", dx=8, dy=4)
for q in [(0, 0), (W, 0)]:
    g.costruzione(Ov, pp(*q))
g._linea(Ov, pp(xe, 0), "grigio", 0.9, "3,3")
g.testo(pp(xe, -d / 2), "d", dx=6, dy=0)
g.nota(14, 322, "Il quadro coincide con la parete di fondo; il punto di vista O* è al centro, alla distanza d.", 13)
g.salva(OUT + "17-prospettiva-centrale-pianta-stanza.svg")


# =====================================================================
# 17c. La prospettiva centrale: profondita' e altezze della finestra
# =====================================================================
s = 46.0


def sc(p):
    return (p[0] * s, p[1] * s)


# verifiche: Ms e Md sono i punti di misura delle rette perpendicolari al quadro
p1, p2 = P(0, -a1), P(0, -a2)
m1, m2 = (0 - a1, 0), (0 - a2, 0)        # misure staccate sulla fondamentale, verso sinistra
assert vicino(interseca(Ms, m1, (0, 0), O0c), p1, 1e-6)
assert vicino(interseca(Ms, m2, (0, 0), O0c), p2, 1e-6)
assert vicino(interseca(Md, (a1, 0), (0, 0), O0c), p1, 1e-6)    # con Md si stacca dall'altra parte
# altezze sulla traccia del piano alfa (parete sinistra): la verticale per l'angolo (0, 0)
for z in (dav, hf):
    assert vicino(interseca(O0c, (0, z), p1, (p1[0], 0)), P(0, -a1, z), 1e-6)
    assert vicino(interseca(O0c, (0, z), p2, (p2[0], 0)), P(0, -a2, z), 1e-6)


def stanza(f, xmin, xmax):
    """Parete di fondo in vera grandezza, spigoli verso O0, fondamentale, orizzonte, cerchio, Ms, Md."""
    f._linea(sc((xmin, 0)), sc((xmax, 0)), "nero", 1.4)
    f.testo(sc((xmin, 0)), "fondamentale", dx=2, dy=16, dimensione=12, corsivo=False)
    f._linea(sc((xmin, h)), sc((xmax, h)), "nero", 1.0)
    f.testo(sc((xmin, h)), "orizzonte", dx=2, dy=-6, dimensione=12, corsivo=False)
    arco(f, sc(O0c), d * s, 0, 360)
    f.punto(sc(O0c), "O_0", dx=6, dy=-8)
    f.punto(sc(Ms), "M_s", dx=-26, dy=-8, colore="verde")
    f.punto(sc(Md), "M_d", dx=8, dy=-8, colore="verde")
    # parete di fondo in vera grandezza
    f.parti.append('<polygon points="' + " ".join("{:.1f},{:.1f}".format(*f._s(sc(q))) for q in
                   [(0, 0), (W, 0), (W, HR), (0, HR)]) + '" fill="#2563a8" fill-opacity="0.08" '
                   'stroke="#2563a8" stroke-width="2"/>')
    # spigoli della stanza: dalla parete di fondo verso chi guarda (si allontanano da O0)
    for q in [(0, 0), (W, 0), (W, HR), (0, HR)]:
        far = (O0c[0] + (q[0] - O0c[0]) * 2.0, O0c[1] + (q[1] - O0c[1]) * 2.0)
        f._linea(sc(q), sc(far), "rosso", 1.6)
        f._linea(sc(O0c), sc(q), "grigio", 0.7, "2,4")


f = Figura(820, 520, 360, "La prospettiva centrale: la finestra con Ms e con la traccia del piano α", x0=300)
stanza(f, -5.6, 10.4)
# porta (solo sagoma) sulla parete di fondo
f.parti.append('<polyline points="' + " ".join("{:.1f},{:.1f}".format(*f._s(sc(q))) for q in
               [(x3, 0), (x3, hp), (x4, hp), (x4, 0)]) + '" fill="none" stroke="#2563a8" stroke-width="1.6"/>')
# profondita' dei punti 1 e 2 con Ms
f._linea(sc(m2), sc((0, 0)), "verde", 3)
f.punto(sc(m1), "a", dx=-4, dy=18, colore="verde")
f.punto(sc(m2), "b", dx=-4, dy=18, colore="verde")
for m, p in [(m1, p1), (m2, p2)]:
    f.costruzione(sc(Ms), sc(p))
f.punto(sc(p1), "1", dx=-8, dy=20)
f.punto(sc(p2), "2", dx=-6, dy=20)
# traccia del piano alfa (parete sinistra): la verticale per l'angolo, altezze vere
f._linea(sc((0, -0.6)), sc((0, HR + 0.9)), "nero", 2.2)
f.testo(sc((0, HR + 0.9)), "t_α", dx=-22, dy=6)
f._linea(sc((0, dav)), sc((0, hf)), "verde", 4)
f.testo(sc((0, dav)), "davanzale", dx=6, dy=14, dimensione=11, colore="verde", corsivo=False)
f.testo(sc((0, hf)), "cima", dx=6, dy=-5, dimensione=11, colore="verde", corsivo=False)
for z in (dav, hf):
    f.costruzione(sc(O0c), sc(P(0, -a2, z)))
for p in (p1, p2):
    f.richiamo(sc(p)[0], sc(p)[1], sc(P(0, -a1 if p is p1 else -a2, hf))[1])
win = [P(0, -a1, dav), P(0, -a2, dav), P(0, -a2, hf), P(0, -a1, hf)]
f.figura([sc(q) for q in win], "rosso")
f.testo(sc(win[2]), "finestra", dx=-6, dy=-8, dimensione=12, colore="rosso", corsivo=False)
bianco(f, 512)
f.nota(14, 512, "La profondità si stacca sulla fondamentale (a, b) e si proietta da Ms; le altezze si misurano su tα e vanno in O₀.", 13)
f.salva(OUT + "17-prospettiva-centrale-finestra-ms-altezze.svg")


# =====================================================================
# 17d. Lo spessore del muro: finestra e porta
# =====================================================================
# finestra: la parallela al quadro dal punto 1 (in pianta) fino al filo esterno del muro
q1 = P(-sp, -a1)
assert abs(q1[1] - p1[1]) < 1e-9                                # resta orizzontale (parallela al quadro)
assert vicino(interseca(p1, (p1[0] - 1, p1[1]), (-sp, 0), O0c), q1, 1e-6)
# porta: profondita' del muro (dietro il quadro) con Ms: la misura si stacca a destra del punto 3
r3 = P(x3, spp)
assert vicino(interseca(Ms, (x3 + spp, 0), (x3, 0), O0c), r3, 1e-6)

f = Figura(820, 520, 360, "Lo spessore del muro: l'imbotte della finestra e della porta", x0=300)
stanza(f, -5.6, 10.4)
# finestra: pianta del muro in prospettiva e imbotte
f._linea(sc((-sp, 0)), sc(P(-sp, -a2 - 0.6)), "grigio", 1, "5,3")   # filo esterno del muro, verso O0
f.testo(sc(P(-sp, -a2 - 0.6)), "filo esterno", dx=-70, dy=10, dimensione=11, colore="grigio", corsivo=False)
f._linea(sc(p1), sc(q1), "verde", 2.5)
f.punto(sc(p1), "1", dx=-8, dy=20)
f.punto(sc(p2), "2", dx=-6, dy=20)
f._linea(sc(p2), sc(P(-sp, -a2)), "grigio", 1, "3,3")
qa, qb = P(-sp, -a1, dav), P(-sp, -a1, hf)
f.richiamo(sc(q1)[0], sc(q1)[1], sc(qa)[1])
win = [P(0, -a1, dav), P(0, -a2, dav), P(0, -a2, hf), P(0, -a1, hf)]
# imbotte visibile: spalla dalla parte del punto 1, davanzale e architrave
spalla = [P(0, -a1, dav), P(-sp, -a1, dav), P(-sp, -a1, hf), P(0, -a1, hf)]
# oltre lo spigolo interno del punto 2 il davanzale e l'architrave sono nascosti dal muro
cd_ = interseca(P(-sp, -a1, dav), P(-sp, -a2, dav), p2, (p2[0], 1))
ca_ = interseca(P(-sp, -a1, hf), P(-sp, -a2, hf), p2, (p2[0], 1))
dav_ = [P(0, -a1, dav), P(-sp, -a1, dav), cd_]
arc_ = [P(0, -a1, hf), P(-sp, -a1, hf), ca_]
for poly, op in [(spalla, 0.3), (dav_, 0.15), (arc_, 0.15)]:
    poligono(f, [sc(q) for q in poly], "rosso", op)
f.figura([sc(q) for q in win], "rosso")
for a, b in [(P(0, -a1, dav), qa), (qa, qb), (qb, P(0, -a1, hf)), (qa, cd_), (qb, ca_)]:
    f._linea(sc(a), sc(b), "rosso", 1.6)
# porta: imbotte con la profondita' del muro dietro il quadro
f._linea(sc((x3, 0)), sc((x3 + spp, 0)), "verde", 3)
f.punto(sc((x3 + spp, 0)), None, colore="verde")
f.costruzione(sc(Ms), sc((x3 + spp, 0)))
r3t = P(x3, spp, hp)
r4t = P(x4, spp, hp)
# oltre la verticale per 4 il fondo del vano e' nascosto dal muro
r4t = interseca(r3t, r4t, (x4, 0), (x4, 1))
r4 = interseca(r3, P(x4, spp), (x4, 0), (x4, 1))
porta_spalla = [(x3, 0), r3, r3t, (x3, hp)]
porta_arch = [(x3, hp), r3t, r4t]
poligono(f, [sc(q) for q in porta_spalla], "blu", 0.3)
poligono(f, [sc(q) for q in porta_arch], "blu", 0.15)
for a, b in [((x3, 0), (x3, hp)), ((x3, hp), (x4, hp)), ((x4, hp), (x4, 0)),
             ((x3, 0), r3), (r3, r3t), ((x3, hp), r3t), (r3t, r4t)]:
    f._linea(sc(a), sc(b), "blu", 1.6)
f._linea(sc(r3), sc(r4), "blu", 1.2)
f.punto(sc((x3, 0)), "3", dx=-12, dy=16)
f.punto(sc((x4, 0)), "4", dx=4, dy=16)
f.punto(sc(r3), None, colore="blu")
bianco(f, 512)
f.nota(14, 512, "Rette parallele al quadro restano orizzontali; quelle perpendicolari vanno in O₀. Lo spessore della porta si misura con Ms.", 13)
f.salva(OUT + "17-prospettiva-centrale-spessore-muro.svg")
print("ok")
