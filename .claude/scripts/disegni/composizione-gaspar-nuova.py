#!/usr/bin/env python3
"""Esercizio 5 di composizione (casa Gaspar di Campo Baeza): programma e proposte per la nuova
disposizione con lo studio/atelier di 27 m2 netti a un livello piu' alto.

Uso: python3 -I composizione-gaspar-nuova.py

Disegni:
  gaspar-nuova-v1-relazioni.svg     schema delle relazioni tra gli spazi
  gaspar-nuova-v1-forme-studio.svg  forme possibili dello studio da 27 m2
  gaspar-nuova-v1-scale.svg         scale per salire a +3,00 / +3,50 / +4,50
  gaspar-nuova-v1-proposta-N.svg    pianta piano terra, pianta del livello dello studio, sezione

COORDINATE in metri, orientate come la pianta quotata di composizione-gaspar.py:
x verso destra dal filo esterno sinistro (sud), y verso il basso dal filo esterno in alto (ovest).
In basso (est) ci sono la porta d'ingresso (8,54-9,45) e il cancello del garage (0,80-3,60):
il recinto non si tocca, quindi restano dove sono.

REGOLE DEI CONTI (lezione del 1 dicembre)
- quadrato 18 x 18 = 324 m2; pieno (impronta coperta, ai fili esterni, compreso il pezzo di muro
  di cinta che fa da muro della casa, come nella casa originale) = 108 m2; vuoto scoperto = 216 m2.
- se lo studio sporge fuori dal pieno, la parte che sporge copre il vuoto e va contata nel pieno;
  un portico coperto conta come pieno.
- scala e vasca non contano.
- studio: 27 m2 netti (da muro a muro), senza contare il vano della scala.
"""
import math

OUT = "/Users/nadia/Documents/GitHub/nadia-secondbrain/anno-1/semestre-1/composizione-architettonica/bozze/img/"
VER = "v2"          # Obsidian non ricarica un SVG rifatto con lo stesso nome: a ogni modifica alzare
PRE = "gaspar-nuova-%s-" % VER

NERO, BLU, ROSSO, GRIGIO, VERDE, ARANCIO = "#1f1f1f", "#1f5fae", "#c62828", "#8a8a8a", "#2e7d32", "#d9822b"
MURO = "#4a4a4a"
VUOTO = "#f3efe4"
PIENO_CHIARO = "#e2e2e2"
STUDIO_COL = "#fde7cf"
FONT = "Helvetica, Arial, sans-serif"

L = 18.0
TP = 0.27
PORTA = (8.54, 9.45)
CANCELLO = (0.80, 3.60)
PEDATA = 0.28
ALZATA_MAX = 0.18


def num(v, dec=2):
    return ("%.*f" % (dec, v)).replace(".", ",")


def area(r):
    return (r[2] - r[0]) * (r[3] - r[1])


def dentro(r, b, tol=1e-6):
    return r[0] >= b[0] - tol and r[1] >= b[1] - tol and r[2] <= b[2] + tol and r[3] <= b[3] + tol


def sovrapposti(a, b, tol=1e-6):
    return a[0] < b[2] - tol and b[0] < a[2] - tol and a[1] < b[3] - tol and b[1] < a[3] - tol


def scala(h):
    """numero di alzate, alzata, pedate, lunghezza in pianta di una rampa unica"""
    n = math.ceil(h / ALZATA_MAX - 1e-9)
    a = h / n
    return n, a, n - 1, (n - 1) * PEDATA


# ---------------------------------------------------------------------------------------------
# SVG di base
# ---------------------------------------------------------------------------------------------
class SVG:
    def __init__(self, W, H):
        self.W, self.H, self.el = W, H, []

    def add(self, s):
        self.el.append(s)

    def line(self, x1, y1, x2, y2, col=NERO, w=1, dash=None):
        d = ' stroke-dasharray="%s"' % dash if dash else ""
        self.add('<line x1="%.2f" y1="%.2f" x2="%.2f" y2="%.2f" stroke="%s" stroke-width="%.2f"%s/>'
                 % (x1, y1, x2, y2, col, w, d))

    def rect(self, x, y, w, h, fill="none", col="none", sw=0, dash=None, extra=""):
        d = ' stroke-dasharray="%s"' % dash if dash else ""
        self.add('<rect x="%.2f" y="%.2f" width="%.2f" height="%.2f" fill="%s" stroke="%s" stroke-width="%.2f"%s %s/>'
                 % (x, y, w, h, fill, col, sw, d, extra))

    def poly(self, pts, fill="none", col="none", sw=0):
        self.add('<polygon points="%s" fill="%s" stroke="%s" stroke-width="%.2f"/>'
                 % (" ".join("%.2f,%.2f" % p for p in pts), fill, col, sw))

    def polyline(self, pts, col=NERO, w=1, dash=None):
        d = ' stroke-dasharray="%s"' % dash if dash else ""
        self.add('<polyline points="%s" fill="none" stroke="%s" stroke-width="%.2f"%s/>'
                 % (" ".join("%.2f,%.2f" % p for p in pts), col, w, d))

    def text(self, x, y, s, size, col=NERO, anchor="middle", weight="normal", halo=False, rot=0):
        h = ' stroke="white" stroke-width="%.2f" paint-order="stroke"' % (size * 0.3) if halo else ""
        tr = ' transform="rotate(%.1f %.2f %.2f)"' % (rot, x, y) if rot else ""
        self.add('<text x="%.2f" y="%.2f" font-family="%s" font-size="%.2f" fill="%s" text-anchor="%s" font-weight="%s"%s%s>%s</text>'
                 % (x, y, FONT, size, col, anchor, weight, h, tr, s))

    def arrow(self, x1, y1, x2, y2, col=NERO, w=1.4, head=7):
        self.line(x1, y1, x2, y2, col=col, w=w)
        a = math.atan2(y2 - y1, x2 - x1)
        p1 = (x2 - head * math.cos(a - 0.4), y2 - head * math.sin(a - 0.4))
        p2 = (x2 - head * math.cos(a + 0.4), y2 - head * math.sin(a + 0.4))
        self.poly([(x2, y2), p1, p2], fill=col)

    def save(self, nome):
        path = OUT + PRE + nome + ".svg"
        with open(path, "w") as f:
            f.write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %.0f %.0f" width="%.0f" height="%.0f">\n'
                    % (self.W, self.H, self.W, self.H))
            f.write('<defs><pattern id="tratt" width="6" height="6" patternUnits="userSpaceOnUse" '
                    'patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="6" stroke="#9a9a9a" '
                    'stroke-width="1"/></pattern></defs>\n')
            f.write('<rect x="0" y="0" width="%.0f" height="%.0f" fill="white"/>\n' % (self.W, self.H))
            f.write("\n".join(self.el))
            f.write("\n</svg>\n")
        print("scritto", path)


class Pianta:
    """disegno in metri: origine (ox, oy), k pixel per metro"""

    def __init__(self, s, ox, oy, k):
        self.s, self.ox, self.oy, self.k = s, ox, oy, k

    def X(self, x):
        return self.ox + x * self.k

    def Y(self, y):
        return self.oy + y * self.k

    def rect(self, r, **kw):
        self.s.rect(self.X(r[0]), self.Y(r[1]), (r[2] - r[0]) * self.k, (r[3] - r[1]) * self.k, **kw)

    def line(self, x1, y1, x2, y2, **kw):
        self.s.line(self.X(x1), self.Y(y1), self.X(x2), self.Y(y2), **kw)

    def text(self, x, y, t, size, **kw):
        self.s.text(self.X(x), self.Y(y), t, size, **kw)

    def catena(self, punti, pos, vert=False, col=NERO, size=10.5):
        """catena di quote: punti ordinati lungo x (vert=False, alla quota y=pos) o lungo y"""
        k = self.k
        for i, t in enumerate(punti):
            if not vert:
                self.line(t, pos - 0.12, t, pos + 0.12, col=col, w=0.8)
            else:
                self.line(pos - 0.12, t, pos + 0.12, t, col=col, w=0.8)
        for a, b in zip(punti, punti[1:]):
            if not vert:
                self.line(a, pos, b, pos, col=col, w=0.8)
                self.s.line(self.X(a) - 3, self.Y(pos) + 3, self.X(a) + 3, self.Y(pos) - 3, col=col, w=1.4)
                self.s.line(self.X(b) - 3, self.Y(pos) + 3, self.X(b) + 3, self.Y(pos) - 3, col=col, w=1.4)
                if (b - a) * k > 22:
                    self.text((a + b) / 2, pos - 0.15, num(b - a), size, col=col, halo=True)
            else:
                self.line(pos, a, pos, b, col=col, w=0.8)
                self.s.line(self.X(pos) - 3, self.Y(a) + 3, self.X(pos) + 3, self.Y(a) - 3, col=col, w=1.4)
                self.s.line(self.X(pos) - 3, self.Y(b) + 3, self.X(pos) + 3, self.Y(b) - 3, col=col, w=1.4)
                if (b - a) * k > 22:
                    x, y = self.X(pos) - 5, (self.Y(a) + self.Y(b)) / 2
                    self.s.text(x, y, num(b - a), size, col=col, halo=True, rot=-90)


# ---------------------------------------------------------------------------------------------
# LE PROPOSTE
# ---------------------------------------------------------------------------------------------
# Muri bassi della casa originale (asse x 4,23-4,50 e 13,50-13,77): muro 0,27 lungo 4,93 + risvolto
def muretto_orig(lato, pos):
    """lato 's' (x 4,23) o 'n' (x 13,50); pos 'alto' (ovest) o 'basso' (est). Restituisce 2 rettangoli."""
    xw = 4.23 if lato == "s" else 13.50
    xr = (3.60, 4.50) if lato == "s" else (13.50, 14.40)
    if pos == "alto":
        return [(xw, 1.07, xw + 0.27, 6.00), (xr[0], 1.07, xr[1], 1.34)]
    return [(xw, 12.00, xw + 0.27, 16.93), (xr[0], 16.66, xr[1], 16.93)]


VASCA_ORIG = (7.50, 0.82, 10.50, 2.02)

P1 = dict(
    n=1,
    titolo="Proposta 1 · La casa sul lato nord e lo studio-torre sopra le camere",
    # volumi chiusi a terra: (rettangolo lordo, quota del tetto)
    blocchi=[((12.00, 0.00, 18.00, 18.00), None)],
    coperti=[],
    zone_tetto=[((12.00, 0.00, 18.00, 6.57), "+3,00"), ((12.00, 6.57, 18.00, 14.76), "+4,50"),
                ((12.00, 14.76, 18.00, 18.00), "+3,00")],
    stanze=[
        ("Camera 1", [(12.30, 0.27, 15.50, 3.45)]),
        ("Camera 2", [(12.30, 3.57, 15.50, 6.27)]),
        ("Bagno", [(15.62, 0.27, 17.73, 2.27)]),
        ("Disimp.", [(15.62, 2.39, 16.82, 6.27)]),
        ("Armadi", [(16.94, 2.39, 17.73, 6.27)]),
        ("Soggiorno-pranzo", [(12.30, 6.57, 17.73, 14.70)]),
        ("Cucina", [(12.30, 14.82, 15.70, 17.73)]),
        ("Ingr./guard.", [(15.82, 14.82, 17.73, 16.22)]),
        ("Wc", [(15.82, 16.34, 17.73, 17.73)]),
    ],
    porte=[(12.00, 12.60, 12.30, 13.51, "ingresso"), (12.00, 9.20, 12.30, 11.30, "patio"),
           (12.00, 1.20, 12.30, 2.00, ""), (12.00, 4.40, 12.30, 5.20, ""),
           (15.50, 2.70, 15.62, 3.30, ""), (15.50, 4.60, 15.62, 5.20, ""), (15.80, 2.27, 16.60, 2.39, ""),
           (15.80, 6.27, 16.60, 6.57, ""), (16.20, 14.70, 17.00, 14.82, ""), (16.40, 16.22, 17.20, 16.34, ""),
           (12.00, 15.60, 12.30, 16.70, "")],
    aperto=[(12.40, 14.70, 15.60, 14.82)],     # cucina aperta sul pranzo
    muretti=muretto_orig("s", "alto") + muretto_orig("s", "basso") + [(4.50, 11.73, 11.20, 12.00)],
    vasca=(7.20, 7.40, 8.40, 10.40),
    vuoti=[("Patio privato", 8.2, 4.4), ("con la vasca", 8.2, 5.0), ("Patio d'ingresso", 8.2, 15.0),
           ("Garage", 2.2, 14.9), ("a cielo aperto", 2.2, 15.5), ("Stenditoio", 2.2, 3.4),
           ("Giardino", 2.2, 9.0)],
    scale=[dict(r=(6.42, 0.27, 10.90, 1.37), verso="x+", n=17, pian=(10.90, 0.27, 12.00, 1.37))],
    studio=dict(box=(12.93, 0.00, 18.00, 6.57), netto=[(13.23, 0.27, 17.73, 6.27)], vano=None,
                terrazze=[(12.00, 0.27, 12.93, 6.27)], quota="+3,00", porta=(12.93, 2.60, 13.23, 3.50)),
    sez=("A", "y", 14.0),       # sezione: lettera, asse lungo cui corre, coordinata fissa
)

P2 = dict(
    n=2,
    titolo="Proposta 2 · La casa a L e lo studio sopra il soggiorno",
    blocchi=[((4.50, 6.00, 13.50, 12.00), None), ((13.50, 0.00, 18.00, 12.00), None)],
    coperti=[],
    zone_tetto=[((4.50, 6.00, 13.50, 12.00), "+4,50"), ((13.50, 0.00, 18.00, 12.00), "+3,00")],
    stanze=[
        ("Soggiorno-pranzo", [(4.80, 6.30, 13.20, 11.70)]),
        ("Camera 1", [(13.50, 0.27, 16.61, 3.53)]),
        ("Camera 2", [(13.50, 3.65, 16.61, 6.45)]),
        ("Corridoio", [(16.73, 0.27, 17.73, 6.45), (13.50, 6.57, 17.73, 7.67)]),
        ("Cucina", [(13.50, 7.79, 15.50, 11.70)]),
        ("Bagno", [(15.62, 7.79, 17.73, 9.79)]),
        ("Wc", [(15.62, 9.91, 17.73, 11.70)]),
    ],
    porte=[(8.55, 11.70, 9.45, 12.00, "ingresso"), (8.55, 6.00, 9.45, 6.30, "patio"),
           (13.20, 6.75, 13.50, 7.55, ""), (16.61, 1.60, 16.73, 2.40, ""), (16.61, 4.60, 16.73, 5.40, ""),
           (16.00, 7.67, 16.80, 7.79, ""), (15.50, 10.40, 15.62, 11.20, ""),
           (13.20, 8.40, 13.50, 11.20, ""), (13.50, 1.20, 13.80, 2.40, ""), (13.50, 4.40, 13.80, 5.60, ""),
           (14.00, 11.70, 15.10, 12.00, ""), (4.50, 8.40, 4.80, 9.60, "")],
    aperto=[],
    muretti=muretto_orig("s", "alto") + muretto_orig("s", "basso") + muretto_orig("n", "basso"),
    vasca=VASCA_ORIG,
    vuoti=[("Patio privato con la vasca", 9.0, 4.0), ("Patio d'ingresso", 9.0, 15.0),
           ("Garage", 2.2, 14.9), ("a cielo aperto", 2.2, 15.5), ("Stenditoio", 15.8, 14.6),
           ("Patio", 2.2, 3.4), ("Giardino", 2.2, 9.0)],
    scale=[dict(r=(5.48, 6.30, 12.20, 7.20), verso="x+", n=25, pian=(12.20, 6.30, 13.20, 7.20))],
    studio=dict(box=(6.90, 6.00, 13.50, 12.00), netto=[(7.20, 7.20, 13.20, 11.70)],
                vano=(8.56, 6.30, 12.20, 7.20), passaggi=[(7.20, 6.30, 8.56, 7.20), (12.20, 6.30, 13.20, 7.20)],
                terrazze=[(4.80, 6.30, 6.90, 11.70)], quota="+4,50",
                porta=(6.90, 9.00, 7.20, 9.90)),
    sez=("B", "x", 6.75),
)

P3 = dict(
    n=3,
    titolo="Proposta 3 · Due volumi e lo studio-ponte sopra il portico d'ingresso",
    blocchi=[((0.00, 6.00, 9.30, 12.00), None), ((11.40, 6.00, 18.00, 12.00), None)],
    coperti=[(9.30, 6.00, 11.40, 12.00)],          # portico: coperto dallo studio, conta nel pieno
    zone_tetto=[((0.00, 6.00, 9.30, 12.00), "+4,50"), ((11.40, 6.00, 18.00, 12.00), "+3,00")],
    stanze=[
        ("Soggiorno-pranzo", [(3.51, 6.30, 9.00, 8.82), (0.27, 8.82, 9.00, 10.08), (1.89, 10.08, 9.00, 11.70)]),
        ("Cucina", [(0.27, 6.30, 3.39, 8.70)]),
        ("Wc", [(0.27, 10.20, 1.77, 11.70)]),
        ("Camera 1", [(11.70, 6.30, 14.80, 9.55)]),
        ("Camera 2", [(14.92, 6.30, 17.73, 9.40)]),
        ("Corridoio", [(11.70, 9.67, 15.80, 10.67)]),
        ("Armadi", [(11.70, 10.79, 15.80, 11.70)]),
        ("Bagno", [(15.92, 9.52, 17.73, 11.70)]),
    ],
    porte=[(9.00, 9.40, 9.30, 10.60, "ingresso"), (6.00, 11.70, 7.40, 12.00, "patio"),
           (6.00, 6.00, 7.40, 6.30, "patio"), (11.40, 9.77, 11.70, 10.57, ""),
           (12.80, 9.55, 13.60, 9.67, ""), (15.00, 9.40, 15.70, 9.67, ""), (15.80, 9.80, 15.92, 10.55, ""),
           (12.40, 6.00, 14.00, 6.30, ""), (15.60, 6.00, 17.00, 6.30, ""), (1.77, 10.50, 1.89, 11.20, ""),
           (0.80, 6.00, 2.20, 6.30, "")],
    aperto=[(3.39, 6.40, 3.51, 8.70)],
    muretti=muretto_orig("n", "alto") + muretto_orig("s", "basso") + muretto_orig("n", "basso"),
    vasca=VASCA_ORIG,
    vuoti=[("Patio privato con la vasca", 9.0, 3.4), ("Patio d'ingresso", 9.0, 15.0),
           ("Garage", 2.2, 14.9), ("a cielo aperto", 2.2, 15.5), ("Stenditoio", 15.8, 3.4),
           ("Patio delle camere", 15.8, 14.9)],
    scale=[dict(r=(4.82, 4.90, 9.30, 6.00), verso="x+", n=17, pian=(9.30, 5.00, 10.40, 6.00))],
    studio=dict(box=(9.30, 6.00, 14.90, 12.00), netto=[(9.60, 6.30, 14.60, 11.70)], vano=None,
                terrazze=[(14.90, 6.30, 17.73, 11.70)], quota="+3,00", porta=(9.70, 6.00, 10.40, 6.30),
                lab_dy=-1.8),
    sez=("C", "x", 9.0),
)

PROPOSTE = [P1, P2, P3]


def conti(P):
    """controlli e numeri della proposta"""
    pieno = sum(area(b[0]) for b in P["blocchi"]) + sum(area(c) for c in P["coperti"])
    # parti dello studio che sporgono fuori dal pieno a terra
    base = [b[0] for b in P["blocchi"]] + P["coperti"]
    box = P["studio"]["box"]
    sporgenza = area(box)
    for b in base:
        ix = max(0, min(box[2], b[2]) - max(box[0], b[0]))
        iy = max(0, min(box[3], b[3]) - max(box[1], b[1]))
        sporgenza -= ix * iy
    coperto = pieno + sporgenza
    vuoto = L * L - coperto
    studio = sum(area(r) for r in P["studio"]["netto"])
    stanze = {n: sum(area(r) for r in rr) for n, rr in P["stanze"]}
    # controlli
    assert abs(coperto - 108.0) < 0.01, (P["n"], coperto)
    assert abs(vuoto - 216.0) < 0.01, (P["n"], vuoto)
    assert abs(studio - 27.0) < 0.01, (P["n"], studio)
    tutte = [(n, r) for n, rr in P["stanze"] for r in rr]
    for i, (n1, a) in enumerate(tutte):
        assert any(dentro(a, b[0]) for b in P["blocchi"]), (P["n"], n1, "fuori dai volumi")
        for n2, b in tutte[i + 1:]:
            assert not sovrapposti(a, b), (P["n"], n1, n2)
    for b1 in base:
        for b2 in base:
            if b1 is not b2:
                assert not sovrapposti(b1, b2)
    for r in P["studio"]["netto"]:
        assert dentro(r, box)
    for m in P["muretti"]:
        for b in base:
            assert not sovrapposti(m, b), (P["n"], "muretto dentro la casa", m)
    for sc in P["scale"]:
        for b in base:
            if P["n"] != 2:      # nella proposta 2 la scala e' dentro il soggiorno
                assert not sovrapposti(sc["r"], b), (P["n"], "scala esterna dentro la casa")
    return dict(pieno=pieno, sporgenza=sporgenza, coperto=coperto, vuoto=vuoto, studio=studio,
                stanze=stanze, netto_casa=sum(stanze.values()))


# ---------------------------------------------------------------------------------------------
# DISEGNO DELLE PIANTE
# ---------------------------------------------------------------------------------------------
def recinto(f, col=NERO, fill=NERO, porta=True):
    """muri di cinta 0,27 con la porta e il cancello (in basso)"""
    f.rect((0, 0, L, TP), fill=fill)
    f.rect((0, TP, TP, L - TP), fill=fill)
    f.rect((L - TP, TP, L, L - TP), fill=fill)
    pezzi = [(0, CANCELLO[0]), (CANCELLO[1], PORTA[0]), (PORTA[1], L)] if porta else [(0, L)]
    for a, b in pezzi:
        f.rect((a, L - TP, b, L), fill=fill)


def scala_pianta(f, sc, col=NERO, alza=True):
    r = sc["r"]
    f.rect(r, fill="white", col=col, sw=0.9)
    n = sc["n"]
    if sc["verso"] in ("x+", "x-"):
        p = (r[2] - r[0]) / (n - 1)
        for i in range(1, n - 1):
            x = r[0] + i * p
            f.line(x, r[1], x, r[3], col=col, w=0.6)
        y = (r[1] + r[3]) / 2
        a, b = (r[0] + 0.15, r[2] - 0.05) if sc["verso"] == "x+" else (r[2] - 0.15, r[0] + 0.05)
        f.s.arrow(f.X(a), f.Y(y), f.X(b), f.Y(y), col=col, w=1.1, head=6)
        f.s.rect(f.X(a) - 2.5, f.Y(y) - 2.5, 5, 5, fill="white", col=col, sw=1)
    if sc.get("pian"):
        f.rect(sc["pian"], fill="white", col=col, sw=0.9)


def etichetta_stanza(f, nome, rr, a):
    big = max(rr, key=area)
    cx, cy = (big[0] + big[2]) / 2, (big[1] + big[3]) / 2
    w, h = (big[2] - big[0]) * f.k, (big[3] - big[1]) * f.k
    if min(w, h) < 26:
        size = 7.5
    elif min(w, h) < 45:
        size = 8.5
    else:
        size = 10
    if w < h and w < 40:     # stanza stretta: testo ruotato
        f.s.text(f.X(cx) - 1, f.Y(cy), "%s %s" % (nome, num(a, 1)), size, rot=-90)
        return
    f.text(cx, cy - 0.05, nome, size, weight="bold" if size >= 10 else "normal")
    f.s.text(f.X(cx), f.Y(cy) + size + 1, num(a, 2) + " m²", size - 0.5, col=BLU)


def pianta_terra(s, P, C, ox, oy, k):
    f = Pianta(s, ox, oy, k)
    f.rect((0, 0, L, L), fill=VUOTO)
    # portico coperto
    for c in P["coperti"]:
        f.rect(c, fill="url(#tratt)", col=GRIGIO, sw=0.6)
    # volumi: muri (pieno grigio scuro), poi le stanze bianche
    for b, _ in P["blocchi"]:
        f.rect(b, fill=MURO)
    for nome, rr in P["stanze"]:
        for r in rr:
            f.rect(r, fill="white", col="white", sw=0.6)
    for r in P["aperto"]:
        f.rect(r, fill="white", col="white", sw=0.6)
        if r[2] - r[0] > r[3] - r[1]:
            f.line(r[0], (r[1] + r[3]) / 2, r[2], (r[1] + r[3]) / 2, col=GRIGIO, w=0.7, dash="3,3")
        else:
            f.line((r[0] + r[2]) / 2, r[1], (r[0] + r[2]) / 2, r[3], col=GRIGIO, w=0.7, dash="3,3")
    for p in P["porte"]:
        f.rect(p[:4], fill="white")
    recinto(f)
    for m in P["muretti"]:
        f.rect(m, fill=GRIGIO)
    if P["vasca"]:
        f.rect(P["vasca"], fill="#cfe3f5", col=BLU, sw=0.8)
    for sc in P["scale"]:
        scala_pianta(f, sc)
    # proiezione dello studio (tratteggio)
    f.rect(P["studio"]["box"], col=ARANCIO, sw=1.3, dash="6,4")
    for nome, rr in P["stanze"]:
        etichetta_stanza(f, nome, rr, C["stanze"][nome])
    for t, x, y in P["vuoti"]:
        f.text(x, y, t, 9.5, col="#6b5d3f", halo=True)
    # ingresso
    f.s.arrow(f.X(9.0), f.Y(L) + 26, f.X(9.0), f.Y(L) + 4, col=ROSSO, w=1.6)
    f.text(9.0, L + 1.75, "ingresso", 9.5, col=ROSSO)
    f.s.arrow(f.X(2.2), f.Y(L) + 26, f.X(2.2), f.Y(L) + 4, col=GRIGIO, w=1.4)
    f.text(2.2, L + 1.75, "cancello", 9, col=GRIGIO)
    # quote esterne (ai fili esterni dei volumi)
    xs = sorted({0.0, L} | {v for b, _ in P["blocchi"] for v in (b[0], b[2])} | {v for c in P["coperti"] for v in (c[0], c[2])})
    ys = sorted({0.0, L} | {v for b, _ in P["blocchi"] for v in (b[1], b[3])})
    f.catena(xs, -0.75)
    f.catena(ys, -0.75, vert=True)
    sezione_traccia(f, P)
    return f


def sezione_traccia(f, P):
    let, asse, c = P["sez"]
    if asse == "y":
        f.line(c, -0.35, c, L + 0.35, col=ROSSO, w=1.2, dash="10,3,2,3")
        for y in (-0.35, L + 0.35):
            f.s.text(f.X(c) + 9, f.Y(y) + 4, let, 11, col=ROSSO, weight="bold")
    else:
        f.line(-0.35, c, L + 0.35, c, col=ROSSO, w=1.2, dash="10,3,2,3")
        for x in (-0.35, L + 0.35):
            f.s.text(f.X(x), f.Y(c) - 5, let, 11, col=ROSSO, weight="bold")


def pianta_studio(s, P, C, ox, oy, k):
    f = Pianta(s, ox, oy, k)
    f.rect((0, 0, L, L), fill="white")
    for b, _ in P["blocchi"]:
        f.rect(b, fill=PIENO_CHIARO)
    for c in P["coperti"]:
        f.rect(c, fill=PIENO_CHIARO)
    for r, q in P["zone_tetto"]:
        f.rect(r, col="#b0b0b0", sw=0.6)
    recinto(f, fill="#7a7a7a")
    for m in P["muretti"]:
        f.rect(m, fill="#c4c4c4")
    st = P["studio"]
    for t in st["terrazze"]:
        f.rect(t, fill="#f4f0d8", col="#b8a96a", sw=0.6)
    f.rect(st["box"], fill=MURO)
    for r in st["netto"]:
        f.rect(r, fill=STUDIO_COL)
    for r in st.get("passaggi", []):
        f.rect(r, fill="white", col="white", sw=0.6)
    if st["vano"]:
        f.rect(st["vano"], fill="white")
    if st.get("porta"):
        f.rect(st["porta"], fill=STUDIO_COL)
    for sc in P["scale"]:
        if st["vano"]:
            # al livello dello studio si vede solo il pezzo di scala dentro il vano
            r, v = sc["r"], st["vano"]
            p = (r[2] - r[0]) / (sc["n"] - 1)
            x1, x2 = max(r[0], v[0]), min(r[2], v[2])
            sc = dict(sc, r=(x1, r[1], x2, r[3]), n=int(round((x2 - x1) / p)) + 1)
        scala_pianta(f, sc, col=ARANCIO)
    # quote del tetto
    for r, q in P["zone_tetto"]:
        # se lo studio copre quasi tutta la zona, la quota va nell'angolo libero
        cx, cy = (r[0] + r[2]) / 2, (r[1] + r[3]) / 2
        bx = st["box"]
        if bx[0] <= cx <= bx[2] and bx[1] <= cy <= bx[3]:
            # cerca un punto libero dentro r ma fuori dallo studio
            cand = [((r[0] + bx[0]) / 2, cy), ((r[2] + bx[2]) / 2, cy), (cx, (r[1] + bx[1]) / 2), (cx, (r[3] + bx[3]) / 2)]
            cand = [p for p in cand if r[0] < p[0] < r[2] and r[1] < p[1] < r[3] and not (bx[0] <= p[0] <= bx[2] and bx[1] <= p[1] <= bx[3])]
            if not cand:
                continue
            cx, cy = cand[0]
        if any(t[0] <= cx <= t[2] and t[1] <= cy <= t[3] for t in st["terrazze"]):
            continue
        f.text(cx, cy + 0.35, "tetto " + q, 8.5, col="#555", halo=True)
    r = max(st["netto"], key=area)
    cx, cy = (r[0] + r[2]) / 2, (r[1] + r[3]) / 2 + st.get("lab_dy", 0)
    f.text(cx, cy - 0.45, "STUDIO", 11, weight="bold", col="#8a4a0f")
    f.text(cx, cy + 0.25, "%s × %s" % (num(r[2] - r[0]), num(r[3] - r[1])), 9.5, col="#8a4a0f")
    f.text(cx, cy + 0.85, "%s m² netti" % num(C["studio"]), 9.5, col=BLU)
    f.text(cx, cy + 1.45, "pavimento " + st["quota"], 8.5, col="#555")
    for t in st["terrazze"]:
        tx, ty = (t[0] + t[2]) / 2, (t[1] + t[3]) / 2
        q = [z for r, z in P["zone_tetto"] if r[0] <= tx <= r[2] and r[1] <= ty <= r[3]][0]
        if (t[2] - t[0]) < (t[3] - t[1]):
            f.s.text(f.X(tx) + 3, f.Y(ty), "terrazza " + q, 8.5, col="#7a6a2a", rot=-90)
        else:
            f.text(tx, ty + 0.1, "terrazza " + q, 8.5, col="#7a6a2a")
    if st["vano"]:
        v = st["vano"]
        f.s.text(f.X((v[0] + v[2]) / 2), f.Y(v[3]) + 11, "vano della scala (non conta nei 27 m²)", 8, col="#8a4a0f", halo=True)
    # quote dello studio (netto)
    f.catena([r[0], r[2]], r[3] + 0.85, col=BLU, size=9.5)
    sezione_traccia(f, P)
    return f


# ---------------------------------------------------------------------------------------------
# SEZIONI (disegnate a mano per ogni proposta: z verso l'alto)
# ---------------------------------------------------------------------------------------------
class Sezione:
    def __init__(self, s, ox, oy, k):
        self.s, self.ox, self.oy, self.k = s, ox, oy, k     # oy = pixel della quota 0

    def X(self, x):
        return self.ox + x * self.k

    def Z(self, z):
        return self.oy - z * self.k

    def pezzo(self, a, b, z1, z2, fill=NERO, col="none", sw=0):
        self.s.rect(self.X(a), self.Z(z2), (b - a) * self.k, (z2 - z1) * self.k, fill=fill, col=col, sw=sw)

    def muro(self, a, b, z1, z2):
        self.pezzo(a, b, z1, z2, fill=NERO)

    def solaio(self, a, b, ztop, sp=0.30):
        self.pezzo(a, b, ztop - sp, ztop, fill=NERO)

    def visto(self, a, b, z1, z2, fill="none"):
        self.pezzo(a, b, z1, z2, fill=fill, col="#9a9a9a", sw=0.8)

    def testo(self, x, z, t, size=9.5, col=NERO, **kw):
        self.s.text(self.X(x), self.Z(z), t, size, col=col, **kw)

    def terreno(self):
        self.s.line(self.X(-0.8), self.Z(-0.15), self.X(L + 0.8), self.Z(-0.15), col=NERO, w=1.6)
        self.s.line(self.X(0), self.Z(0), self.X(L), self.Z(0), col="#777", w=0.6)

    def scala(self, a, b, z0, z1, n):
        pts = []
        p = (b - a) / (n - 1)
        h = (z1 - z0) / n
        x, z = a, z0
        pts.append((self.X(x), self.Z(z)))
        for i in range(n - 1):
            z += h
            pts.append((self.X(x), self.Z(z)))
            x += p
            pts.append((self.X(x), self.Z(z)))
        z += h
        pts.append((self.X(x), self.Z(z)))
        self.s.polyline(pts, col=ARANCIO, w=1.6)

    def quote(self, x, zs, side=1):
        """quote di livello a destra (side=1) o a sinistra"""
        for z in zs:
            X, Y = self.X(x), self.Z(z)
            self.s.poly([(X, Y), (X - 4, Y - 6), (X + 4, Y - 6)], fill="white", col=NERO, sw=0.9)
            self.s.line(X - 9, Y, X + 9, Y, col=NERO, w=0.8)
            lab = "±0,00" if abs(z) < 1e-9 else ("+%s" % num(z) if z > 0 else num(z))
            self.s.text(X + 12 * side, Y + 3.5, lab, 9.5, anchor="start" if side > 0 else "end")


def sezione_P1(s, ox, oy, k):
    S = Sezione(s, ox, oy, k)
    # s = y (da ovest a est), taglio a x = 14,00 guardando verso il patio privato
    S.visto(0.27, 11.73, 0, 2.10 if False else 0)       # niente
    # muro di cinta ovest = muro della casa, che sale con lo studio
    S.muro(0, 0.27, 0, 6.00)
    S.solaio(0.27, 6.27, 3.00)                 # solaio delle camere = pavimento dello studio
    S.solaio(0.27, 6.27, 6.00)                 # tetto dello studio
    S.muro(3.45, 3.57, 0, 2.70)                # tramezzo tra le camere
    S.muro(6.27, 6.57, 0, 6.00)                # muro tra notte e soggiorno, sopra muro dello studio
    S.solaio(6.57, 14.70, 4.50)                # tetto del soggiorno
    S.muro(14.70, 14.82, 0, 4.50)
    S.solaio(14.82, 17.73, 3.00)
    S.muro(14.82, 15.00, 3.00, 3.50)           # parapetto del tetto basso
    S.muro(17.73, 18.00, 0, 3.50)              # cinta est
    S.muro(6.27, 6.57, 0, 6.00)
    S.terreno()
    S.testo(1.86, 1.2, "camera 1")
    S.testo(4.92, 1.2, "camera 2")
    S.pezzo(0.27, 6.27, 3.00, 5.70, fill=STUDIO_COL)
    S.testo(3.27, 4.25, "STUDIO", 11, col="#8a4a0f", weight="bold")
    S.testo(3.27, 3.55, "interno 2,70", 9, col="#8a4a0f")
    S.testo(10.6, 1.9, "soggiorno-pranzo", 10)
    S.testo(10.6, 1.25, "alto 4,20 dentro", 9, col="#555")
    S.testo(16.27, 1.2, "cucina", 9.5)
    S.quote(18.9, [0, 3.00, 3.50, 4.50, 6.00])
    S.testo(0.13, -0.85, "ovest", 9, col="#555")
    S.testo(17.87, -0.85, "est (ingresso)", 9, col="#555")
    return S


def sezione_P2(s, ox, oy, k):
    S = Sezione(s, ox, oy, k)
    # s = x (da sud a nord), taglio a y = 6,75 lungo la scala, guardando verso est
    S.muro(0, 0.27, 0, 3.50)                   # cinta sud
    S.visto(4.23, 4.50, 0, 2.00, fill="#d6d6d6")   # muretto basso visto (dietro)
    S.muro(4.50, 4.80, 0, 4.50)                # testata del soggiorno
    S.solaio(4.80, 6.90, 4.50)                 # terrazza sopra il soggiorno
    S.muro(4.80, 5.00, 4.50, 5.50)             # parapetto della terrazza
    S.solaio(6.90, 8.56, 4.50)                 # solaio sotto lo studio, fino al buco della scala
    S.solaio(12.20, 13.20, 4.50)               # pianerottolo d'arrivo
    S.muro(6.90, 7.20, 4.50, 7.50)             # muro dello studio
    S.solaio(7.20, 13.20, 7.50)                # tetto dello studio
    S.muro(13.20, 13.50, 0, 7.50)              # muro soggiorno/ala, che sale con lo studio
    S.pezzo(7.20, 13.20, 4.50, 7.20, fill=STUDIO_COL)
    S.scala(5.48, 12.20, 0, 4.50, 25)
    S.solaio(13.50, 17.73, 3.00)               # corridoio dell'ala bassa
    S.muro(17.73, 18.00, 0, 3.50)              # cinta nord
    S.terreno()
    S.testo(2.4, 1.2, "giardino", 9.5, col="#6b5d3f")
    S.testo(8.0, 3.45, "soggiorno (4,20)", 9.5, halo=True)
    S.testo(10.2, 6.25, "STUDIO", 11, col="#8a4a0f", weight="bold")
    S.testo(10.2, 5.55, "interno 2,70", 9, col="#8a4a0f")
    S.testo(5.85, 4.85, "terrazza", 9, col="#7a6a2a")
    S.testo(10.0, 1.25, "scala: 25 alzate da 18 cm", 9, col="#8a4a0f", halo=True)
    S.testo(15.6, 1.2, "corridoio", 9.5)
    S.quote(18.9, [0, 3.00, 3.50, 4.50, 7.50])
    S.testo(0.13, -0.85, "sud", 9, col="#555")
    S.testo(17.87, -0.85, "nord", 9, col="#555")
    return S


def sezione_P3(s, ox, oy, k):
    S = Sezione(s, ox, oy, k)
    # s = x (da sud a nord), taglio a y = 9,00, guardando verso est (l'ingresso)
    S.muro(0, 0.27, 0, 4.50)                   # cinta sud = testata del soggiorno, alta 4,50
    S.solaio(0.27, 9.00, 4.50)
    S.muro(9.00, 9.30, 0, 4.50)                # muro del soggiorno sul portico
    S.solaio(9.30, 14.90, 3.00)                # pavimento dello studio (sopra il portico e la notte)
    S.muro(9.30, 9.60, 3.00, 6.00)             # muri dello studio
    S.muro(14.60, 14.90, 3.00, 6.00)
    S.solaio(9.60, 14.60, 6.00)
    S.pezzo(9.60, 14.60, 3.00, 5.70, fill=STUDIO_COL)
    S.muro(11.40, 11.70, 0, 3.00)              # muro della notte sul portico
    S.muro(14.80, 14.92, 0, 2.70)              # tramezzo tra le camere
    S.solaio(14.90, 17.73, 3.00)
    S.muro(14.90, 15.10, 3.00, 4.00)           # parapetto della terrazza
    S.muro(17.73, 18.00, 0, 3.50)              # cinta nord
    S.terreno()
    S.testo(4.6, 1.9, "soggiorno-pranzo", 10)
    S.testo(4.6, 1.25, "alto 4,20 dentro", 9, col="#555")
    S.testo(10.35, 1.6, "portico", 9.5, col="#555")
    S.testo(10.35, 1.0, "2,70", 9, col="#555")
    S.testo(13.25, 1.2, "camera 1", 9.5)
    S.testo(16.3, 1.2, "camera 2", 9.5)
    S.testo(12.1, 4.75, "STUDIO", 11, col="#8a4a0f", weight="bold")
    S.testo(12.1, 4.05, "interno 2,70", 9, col="#8a4a0f")
    S.testo(16.3, 3.35, "terrazza", 9, col="#7a6a2a")
    S.quote(18.9, [0, 3.00, 3.50, 4.50, 6.00])
    S.testo(0.13, -0.85, "sud", 9, col="#555")
    S.testo(17.87, -0.85, "nord", 9, col="#555")
    return S


SEZIONI = {1: sezione_P1, 2: sezione_P2, 3: sezione_P3}


def fig_proposta(P):
    C = conti(P)
    k = 22.0
    W = 1260
    s = SVG(W, 1100)
    s.text(30, 30, P["titolo"], 17, anchor="start", weight="bold")
    s.text(30, 52, "pieno %s m² (%s)  ·  vuoto scoperto %s m²  ·  studio %s m² netti  ·  ambienti della casa %s m² netti"
           % (num(C["coperto"]), "volumi chiusi + portico" if P["coperti"] else "volumi chiusi",
              num(C["vuoto"]), num(C["studio"]), num(C["netto_casa"], 1)), 12, anchor="start", col=BLU)
    ox1, oy = 80, 140
    s.text(ox1 + 9 * k, 88, "Piano terra (±0,00)", 13, weight="bold")
    pianta_terra(s, P, C, ox1, oy, k)
    ox2 = ox1 + L * k + 120
    s.text(ox2 + 9 * k, 88, "Livello dello studio (%s)" % P["studio"]["quota"], 13, weight="bold")
    pianta_studio(s, P, C, ox2, oy, k)
    # legenda
    lx, ly = 30, oy + L * k + 62
    items = [(MURO, "muri della casa"), (NERO, "muri di cinta 3,50"), (GRIGIO, "muretti bassi 2,00"),
             (VUOTO, "vuoto scoperto"), (STUDIO_COL, "studio"), ("#cfe3f5", "vasca")]
    if P["coperti"]:
        items.append(("url(#tratt)", "portico coperto"))
    x = lx
    for col, t in items:
        s.rect(x, ly - 10, 16, 12, fill=col, col="#777", sw=0.6)
        s.text(x + 22, ly, t, 10.5, anchor="start")
        x += 30 + len(t) * 6.0
    s.line(x, ly - 4, x + 22, ly - 4, col=ARANCIO, w=1.3, dash="6,4")
    s.text(x + 28, ly, "studio sopra (proiezione)", 10.5, anchor="start")
    # sezione
    let = P["sez"][0]
    ks = 30.0
    zs = {1: 6.0, 2: 7.5, 3: 6.0}[P["n"]] + 0.6
    oys = ly + 40 + zs * ks
    s.text(30, ly + 34, "Sezione %s-%s" % (let, let), 13, anchor="start", weight="bold")
    SEZIONI[P["n"]](s, 90, oys, ks)
    # scala grafica
    sx, sy = ox2 + 18 * k - 5 * k, ly + 26
    for i in range(5):
        s.rect(sx + i * k, sy, k, 5, fill=NERO if i % 2 == 0 else "white", col=NERO, sw=0.6)
    s.text(sx, sy - 4, "0", 9)
    s.text(sx + 5 * k, sy - 4, "5 m", 9)
    s.H = oys + 55
    s.save("proposta-%d" % P["n"])
    return C


# ---------------------------------------------------------------------------------------------
# SCHEMA DELLE RELAZIONI
# ---------------------------------------------------------------------------------------------
def fig_relazioni():
    s = SVG(1100, 600)
    s.text(30, 32, "Le relazioni tra gli spazi: chi deve stare vicino a chi", 17, anchor="start", weight="bold")
    s.text(30, 54, "frecce piene: collegamento diretto (porta o apertura) · tratteggio: vista o vicinanza · arancio: livello dello studio",
           11.5, anchor="start", col="#555")
    box = {}

    def B(key, x, y, w, h, t1, t2, fill, col="#555"):
        s.rect(x, y, w, h, fill=fill, col=col, sw=1.2, extra='rx="4"')
        s.text(x + w / 2, y + h / 2 - 2, t1, 12, weight="bold")
        if t2:
            s.text(x + w / 2, y + h / 2 + 14, t2, 10.5, col=BLU)
        box[key] = (x, y, w, h)

    V, G, N, S_ = "#efe9d6", "#fff3e3", "#e6eef8", STUDIO_COL
    B("strada", 30, 300, 110, 50, "strada", "fuori dal recinto", "white", col="#aaa")
    B("garage", 190, 450, 160, 60, "garage", "a cielo aperto", V)
    B("pingr", 190, 290, 160, 70, "patio d'ingresso", "vuoto", V)
    B("ingr", 400, 300, 120, 50, "ingresso", "3-5 m²", G)
    B("sogg", 570, 280, 190, 90, "soggiorno-pranzo", "40-46 m²", G)
    B("cuc", 570, 450, 190, 60, "cucina", "6-10 m²", G)
    B("wc", 400, 450, 120, 60, "wc", "1,5-3 m²", G)
    B("stend", 810, 450, 150, 60, "stenditoio", "vuoto di servizio", V)
    B("pprivato", 570, 120, 190, 70, "patio privato", "vuoto, con la vasca", V)
    B("dis", 810, 300, 120, 50, "disimpegno", "", N)
    B("cam1", 970, 220, 110, 50, "camera 1", "~10 m²", N)
    B("cam2", 970, 300, 110, 50, "camera 2", "~9 m²", N)
    B("bagno", 970, 380, 110, 50, "bagno + armadi", "~4 + 2-4 m²", N)
    B("scala", 380, 140, 130, 50, "scala", "esterna o interna", S_, col=ARANCIO)
    B("studio", 340, 70, 210, 50, "STUDIO", "27 m² netti, più in alto", S_, col=ARANCIO)

    def bordo(k, lato):
        x, y, w, h = box[k]
        return {"r": (x + w, y + h / 2), "l": (x, y + h / 2), "t": (x + w / 2, y), "b": (x + w / 2, y + h)}[lato]

    def F(a, la, b, lb, col=NERO, dash=False, both=False):
        p, q = bordo(a, la), bordo(b, lb)
        if dash:
            s.line(p[0], p[1], q[0], q[1], col=col, w=1.3, dash="5,4")
        else:
            s.arrow(p[0], p[1], q[0], q[1], col=col)
            if both:
                s.arrow(q[0], q[1], p[0], p[1], col=col)

    F("strada", "r", "pingr", "l")
    s.text(165, 318, "porta", 9.5, col=ROSSO)
    p, q = bordo("strada", "b"), bordo("garage", "l")
    s.polyline([p, (p[0], q[1])], col=NERO, w=1.4)
    s.arrow(p[0], q[1], q[0], q[1])
    s.text(112, 495, "cancello", 9.5, col=ROSSO)
    F("pingr", "r", "ingr", "l")
    F("ingr", "r", "sogg", "l")
    F("ingr", "b", "wc", "t")
    F("sogg", "b", "cuc", "t", both=True)
    F("cuc", "r", "stend", "l")
    F("sogg", "t", "pprivato", "b", both=True)
    F("sogg", "r", "dis", "l")
    for c in ("cam1", "cam2", "bagno"):
        F("dis", "r", c, "l")
    F("pingr", "b", "garage", "t", dash=True)
    F("sogg", "l", "scala", "b", col=ARANCIO)
    F("scala", "t", "studio", "b", col=ARANCIO)
    F("studio", "r", "pprivato", "l", dash=True, col=ARANCIO)
    # zone
    s.rect(380, 265, 400, 260, col="#d9822b", sw=1, dash="4,4")
    s.text(580, 545, "ZONA GIORNO: vicina all'ingresso", 11, col="#b06a1f", weight="bold")
    s.rect(795, 205, 295, 240, col=BLU, sw=1, dash="4,4")
    s.text(942, 462 + 0, "", 1)
    s.text(942, 198, "ZONA NOTTE: la più lontana", 11, col=BLU, weight="bold")
    s.text(560, 590, "Più a destra = più lontano dall'ingresso e più privato.", 11, col="#555")
    s.save("relazioni")


# ---------------------------------------------------------------------------------------------
# FORME DELLO STUDIO
# ---------------------------------------------------------------------------------------------
def fig_forme():
    k = 30.0
    s = SVG(1180, 560)
    s.text(30, 32, "Forme possibili per lo studio: tutte fanno 27 m² netti (misure da muro a muro)", 17, anchor="start", weight="bold")
    s.text(30, 54, "quadretti di 1 m · arancio = superficie netta · grigio = muri spessi 0,30 · lo studio costruito occupa la misura lorda",
           11.5, anchor="start", col="#555")
    forme = [
        ("A · 6,00 × 4,50", [(0, 0, 6.0, 4.5)], "il 27 legato al 6 (come la casa: fascia di 6 e parte A di 4,50)"),
        ("B · 3,00 × 9,00", [(0, 0, 9.0, 3.0)], "lungo e stretto: una galleria, come la parte 2A"),
        ("C · 5,00 × 5,40", [(0, 0, 5.0, 5.4)], "entra in una fascia di 6 m (5,40 netti)"),
        ("D · 6,75 × 4,00", [(0, 0, 6.75, 4.0)], "6,75 = 4,50 × 1,5"),
        ("E · due pezzi 4,50 × 3,00", [(0, 0, 4.5, 3.0), (5.1, 0, 9.6, 3.0)], "13,5 + 13,5: studio diviso, per esempio ai due lati"),
        ("F · a L: 6,00 × 3,00 + 3,00 × 3,00", [(0, 0, 6.0, 3.0), (0, 3.0, 3.0, 6.0)], "18 + 9: lascia un angolo per la terrazza"),
    ]
    pos = [(50, 110), (330, 110), (680, 110), (930, 110), (50, 360), (430, 360)]
    for (tit, rr, nota), (x0, y0) in zip(forme, pos):
        a = sum(area(r) for r in rr)
        assert abs(a - 27.0) < 1e-9, tit
        for r in rr:
            # muri
            s.rect(x0 + (r[0] - 0.3) * k, y0 + (r[1] - 0.3) * k, (r[2] - r[0] + 0.6) * k, (r[3] - r[1] + 0.6) * k, fill="#9a9a9a")
        for r in rr:
            s.rect(x0 + r[0] * k, y0 + r[1] * k, (r[2] - r[0]) * k, (r[3] - r[1]) * k, fill=STUDIO_COL)
            for i in range(1, int(math.ceil(r[2] - r[0]))):
                if r[0] + i < r[2]:
                    s.line(x0 + (r[0] + i) * k, y0 + r[1] * k, x0 + (r[0] + i) * k, y0 + r[3] * k, col="#e8c79f", w=0.6)
            for j in range(1, int(math.ceil(r[3] - r[1]))):
                if r[1] + j < r[3]:
                    s.line(x0 + r[0] * k, y0 + (r[1] + j) * k, x0 + r[2] * k, y0 + (r[1] + j) * k, col="#e8c79f", w=0.6)
        if len(rr) == 2 and rr[1][1] == 0:     # due pezzi uguali
            s.text(x0 + 2.25 * k, y0 + 1.6 * k, "13,5 m²", 10.5, col=BLU)
            s.text(x0 + 7.35 * k, y0 + 1.6 * k, "13,5 m²", 10.5, col=BLU)
        xs = max(r[2] for r in rr)
        ys = max(r[3] for r in rr)
        s.text(x0 - 9, y0 - 22, tit, 13, anchor="start", weight="bold")
        s.text(x0 - 9, y0 + ys * k + 30, nota, 10.5, anchor="start", col="#555")
        s.text(x0 - 9, y0 + ys * k + 46, "lordo con i muri: %s × %s" % (num(xs + 0.6), num(ys + 0.6))
               if len(rr) == 1 else "", 10.5, anchor="start", col=BLU)
    s.save("forme-studio")


# ---------------------------------------------------------------------------------------------
# SCALE
# ---------------------------------------------------------------------------------------------
def fig_scale():
    k = 40.0
    s = SVG(1200, 840)
    s.text(30, 32, "La scala: quanti gradini e quanto spazio serve per salire allo studio", 17, anchor="start", weight="bold")
    s.text(30, 54, "alzata (altezza del gradino) al massimo 18 cm · pedata (dove appoggi il piede) 28 cm · controllo: 2 alzate + 1 pedata = 62-64 cm",
           11.5, anchor="start", col="#555")
    y = 120
    for h in (3.00, 3.50, 4.50):
        n, a, p, lung = scala(h)
        assert 0.62 <= 2 * a + PEDATA <= 0.645, h
        ox, oz = 60, y + h * k
        # profilo
        pts = [(ox, oz)]
        x, z = 0.0, 0.0
        for i in range(n - 1):
            z += a
            pts.append((ox + x * k, oz - z * k))
            x += PEDATA
            pts.append((ox + x * k, oz - z * k))
        z += a
        pts.append((ox + x * k, oz - z * k))
        pts.append((ox + (x + 1.0) * k, oz - z * k))
        s.polyline(pts, col=ARANCIO, w=2)
        s.line(ox - 10, oz, ox + (lung + 1.4) * k, oz, col=NERO, w=1.2)
        s.line(ox + x * k, oz - z * k, ox + (x + 1.0) * k, oz - z * k, col=NERO, w=3)
        s.text(ox + (x + 0.5) * k, oz - z * k - 8, "pianerottolo 1,00", 9.5, col="#555")
        # quote
        s.line(ox, oz + 16, ox + lung * k, oz + 16, col=NERO, w=0.8)
        for t in (ox, ox + lung * k):
            s.line(t - 3, oz + 19, t + 3, oz + 13, col=NERO, w=1.3)
        s.text(ox + lung * k / 2, oz + 30, "%d pedate × 0,28 = %s m" % (p, num(lung)), 10.5, halo=True)
        s.line(ox - 22, oz, ox - 22, oz - h * k, col=NERO, w=0.8)
        for t in (oz, oz - h * k):
            s.line(ox - 25, t + 3, ox - 19, t - 3, col=NERO, w=1.3)
        s.text(ox - 28, oz - h * k / 2, "+" + num(h), 11, rot=-90, weight="bold")
        tx = ox + (lung + 1.6) * k
        s.text(tx, oz - h * k + 14, "Salire a +%s" % num(h), 13, anchor="start", weight="bold")
        s.text(tx, oz - h * k + 32, "%d alzate da %s cm" % (n, num(a * 100, 1)), 11, anchor="start")
        s.text(tx, oz - h * k + 48, "%d pedate da 28 cm" % p, 11, anchor="start")
        s.text(tx, oz - h * k + 64, "una rampa: %s m + pianerottolo" % num(lung), 11, anchor="start")
        y = oz + 70
    # tipi di scala in pianta (per +3,00 e +4,50)
    kp = 30.0
    x0, y0 = 760, 120
    s.text(x0, y0 - 18, "In pianta (larghezza 0,90-1,00)", 13, anchor="start", weight="bold")

    def gradini(x, yy, lx, ly, n, vert=False, col=ARANCIO):
        s.rect(x, yy, lx * kp, ly * kp, fill="white", col=col, sw=1.2)
        if not vert:
            p = lx / n
            for i in range(1, n):
                s.line(x + i * p * kp, yy, x + i * p * kp, yy + ly * kp, col=col, w=0.6)
        else:
            p = ly / n
            for i in range(1, n):
                s.line(x, yy + i * p * kp, x + lx * kp, yy + i * p * kp, col=col, w=0.6)

    n3, a3, p3, l3 = scala(3.00)
    # una rampa
    gradini(x0, y0 + 10, l3, 1.0, p3)
    s.rect(x0 + l3 * kp, y0 + 10, 1.0 * kp, 1.0 * kp, fill="#eee", col=ARANCIO, sw=1.2)
    s.text(x0, y0 + 62, "una rampa a +3,00: %s × 1,00 (+ pianerottolo 1,00)" % num(l3), 10.5, anchor="start")
    # due rampe (a U)
    r1 = 8 * PEDATA      # 9 alzate, 8 pedate
    yb = y0 + 110
    gradini(x0, yb, r1, 0.95, 8)
    gradini(x0, yb + 1.05 * kp, r1, 0.95, 7)
    s.rect(x0 + r1 * kp, yb, 1.0 * kp, 2.0 * kp, fill="#eee", col=ARANCIO, sw=1.2)
    s.text(x0, yb + 2.0 * kp + 18, "due rampe (a U) a +3,00: %s × 2,00" % num(r1 + 1.0), 10.5, anchor="start")
    s.text(x0, yb + 2.0 * kp + 33, "9 + 8 alzate, il pianerottolo a metà altezza", 10.5, anchor="start", col="#555")
    # a L
    yl = yb + 150
    gradini(x0, yl, 8 * PEDATA, 1.0, 8)
    s.rect(x0 + 8 * PEDATA * kp, yl, 1.0 * kp, 1.0 * kp, fill="#eee", col=ARANCIO, sw=1.2)
    gradini(x0 + 8 * PEDATA * kp, yl + 1.0 * kp, 1.0, 7 * PEDATA, 7, vert=True)
    s.text(x0, yl + (1.0 + 7 * PEDATA) * kp + 18, "a L a +3,00: %s × %s" % (num(8 * PEDATA + 1.0), num(1.0 + 7 * PEDATA)), 10.5, anchor="start")
    # due rampe a +4,50
    n4, a4, p4, l4 = scala(4.50)
    r2 = 12 * PEDATA      # 13 + 12 alzate
    yu = yl + 160
    gradini(x0, yu, r2, 0.95, 12)
    gradini(x0, yu + 1.05 * kp, r2, 0.95, 11)
    s.rect(x0 + r2 * kp, yu, 1.0 * kp, 2.0 * kp, fill="#eee", col=ARANCIO, sw=1.2)
    s.text(x0, yu + 2.0 * kp + 18, "due rampe a +4,50: %s × 2,00 (13 + 12 alzate)" % num(r2 + 1.0), 10.5, anchor="start")
    # avviso testa
    s.text(30, 820, "Sopra ogni gradino servono almeno 2,10 m liberi: dove la scala arriva sotto un solaio, nel solaio va lasciato il buco (il vano della scala).",
           11.5, anchor="start", col=ROSSO)
    s.save("scale")


if __name__ == "__main__":
    for P in PROPOSTE:
        C = fig_proposta(P)
        print("Proposta %d: pieno %.2f (sporgenza studio %.2f) vuoto %.2f studio %.2f casa netta %.2f"
              % (P["n"], C["coperto"], C["sporgenza"], C["vuoto"], C["studio"], C["netto_casa"]))
        for n, a in C["stanze"].items():
            print("   %-18s %6.2f" % (n, a))
    fig_relazioni()
    fig_forme()
    fig_scale()
    for h in (3.0, 3.5, 4.5):
        print("scala a +%.2f:" % h, scala(h))
