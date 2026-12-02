#!/usr/bin/env python3
"""Casa Gaspar di Alberto Campo Baeza (Zahora, Vejer de la Frontera, Cadice, 1990-92),
esercizio 5 di composizione: pianta quotata, sezioni, matrici geometriche, pieni/vuoti,
vista 3D e pianta in scala 1:100 esatta per il PDF A4.

Uso: python3 -I composizione-gaspar.py

FONTI DELLE MISURE
- Nero: misure SCRITTE sui disegni del progetto dello studio (aprile 1990, pubblicati da
  Metalocus): «Planta acotada» E 1:50 (piano n. 1), «Secciones 1» e «Secciones 2» (piani 3 e 4),
  «Alzados» (piano 5); oppure date nel testo dell'esercizio (18 x 18, tre parti, A-2A-A).
- Blu: misurate sui disegni in scala (pianta e sezione del sito campobaeza.com, planta acotada
  dove manca il numero) o stimate dalle foto di Hisao Suzuki.

COORDINATE: in metri, orientate come la «Planta acotada» dello studio.
x verso destra dal filo esterno sinistro, y verso il basso dal filo esterno in alto, z dal
pavimento della casa (il pavimento di casa e patii e' a +0,15 sul terreno esterno).
Il nord e' a DESTRA (lo dice la freccia del nord sulla pianta del sito, che e' ruotata di 90°):
in alto = ovest (patio con la vasca), in basso = est (ingresso), sinistra = sud (bagno),
destra = nord (cucina).
"""
import math
import os

BASE = "/Users/nadia/Documents/GitHub/nadia-secondbrain/anno-1/semestre-1/composizione-architettonica/bozze/"
OUT = BASE + "img/"
# Obsidian non ricarica un SVG rifatto con lo stesso nome: a ogni modifica si alza la versione
VER = "v2"
PRE = "gaspar-%s-" % VER
# v1 = altezze dei disegni del progetto (aprile 1990); v2 = altezze date dal prof a lezione (1/12/2026):
# casa 4,50, muri di cinta 3,50, muretti bassi 2,00, aperture 2 x 2. In v2 si rifanno solo le figure che
# usano le altezze (pianta, sezioni, vista 3D); matrici, pieni/vuoti e PDF 1:100 restano quelli della v1.
PROF = VER != "v1"

NERO, BLU, ROSSO, GRIGIO, VERDE = "#1f1f1f", "#1f5fae", "#c62828", "#8a8a8a", "#2e7d32"
FONT = "Helvetica, Arial, sans-serif"

# ---------------------------------------------------------------------------------------------
# DATI (metri)
# ---------------------------------------------------------------------------------------------
L = 18.00
TP = 0.27          # muri di cinta dei patii
TL = 0.42          # muri lunghi del corpo coperto (doppia parete con intercapedine)
H_CINTA = 3.50 if PROF else 3.40     # muri di cinta e parapetto delle stanze basse (progetto: 3,55 dal terreno)
H_BASSO = 2.00 if PROF else 2.10     # muri bassi a L nei patii
H_AP = 2.00 if PROF else 2.10        # altezza di aperture vetrate e porte
H_ALTO = 4.50 if PROF else 4.70      # volume alto del salone (progetto: parapetto 4,85 dal terreno)
# intradosso dei solai: scritto nel progetto (2,50 e 3,50); in v2 ricavato tenendo uguale lo spessore
# di solaio + parapetto del progetto (0,90 e 1,20), quindi stimato (blu)
SOFF_BASSO = H_CINTA - 0.90
SOFF_ALTO = H_ALTO - 1.20
COL_SOFF = "#1f5fae" if PROF else "#1f1f1f"
LEG_PROF = ("Nero = altezze date dal prof a lezione (1/12): casa 4,50, muri di cinta 3,50, muri bassi e aperture 2,00 · "
            "Blu = stimato (soffitti e solai, dal progetto 1990) · Quote dal pavimento (±0,00).")
SOLAIO = 0.25      # spessore dei solai di copertura (misurato sulle sezioni, blu)
TERRENO = -0.15

# muri: (x1, y1, x2, y2, z1, z2)
MURI = []


def muro(x1, y1, x2, y2, z2, z1=0.0, tipo="muro"):
    MURI.append(dict(x1=x1, y1=y1, x2=x2, y2=y2, z1=z1, z2=z2, tipo=tipo))


# muri di cinta dei patii
muro(0, 0, L, TP, H_CINTA, tipo="cinta")
muro(0, TP, TP, 6.00, H_CINTA, tipo="cinta")
muro(L - TP, TP, L, 6.00, H_CINTA, tipo="cinta")
muro(0, 12.00, TP, L - TP, H_CINTA, tipo="cinta")
muro(L - TP, 12.00, L, L - TP, H_CINTA, tipo="cinta")
# muro in basso (est) con il cancello scorrevole (0,80-3,60) e la porta d'ingresso (8,54-9,45)
for a, b in ((0, 0.80), (3.60, 8.54), (9.45, L)):
    muro(a, L - TP, b, L, H_CINTA, tipo="cinta")
for a, b in ((0.80, 3.60), (8.54, 9.45)):
    muro(a, L - TP, b, L, H_CINTA, z1=H_AP, tipo="cinta")
# muri di testata del corpo coperto (42 nelle camere, 44 nel bagno e nella cucina)
muro(0, 6.00, 0.42, 9.74, H_CINTA, tipo="testata")
muro(0, 9.74, 0.44, 12.00, H_CINTA, tipo="testata")
muro(L - 0.42, 6.00, L, 9.13, H_CINTA, tipo="testata")
muro(L - 0.44, 9.13, L, 12.00, H_CINTA, tipo="testata")


def muro_lungo(y1, aperture):
    """aperture: lista (x1, x2, z1, z2) di buchi; il muro e' alto 3,40 nelle zone basse e
    4,70 tra 4,23 e 13,77 (volume alto)."""
    y2 = y1 + TL
    tratti = [(0.42 if y1 < 9 else 0.44, 4.23, H_CINTA), (4.23, 13.77, H_ALTO), (13.77, L - (0.42 if y1 < 9 else 0.44), H_CINTA)]
    for a, b, h in tratti:
        # spezza il tratto con le aperture
        cuts = sorted([(max(a, p[0]), min(b, p[1]), p[2], p[3]) for p in aperture if p[0] < b and p[1] > a])
        x = a
        for c1, c2, z1, z2 in cuts:
            if c1 > x:
                muro(x, y1, c1, y2, h, tipo="lungo")
            if z1 > 0:
                muro(c1, y1, c2, y2, z1, tipo="lungo")          # davanzale
            if z2 < h:
                muro(c1, y1, c2, y2, h, z1=z2, tipo="lungo")    # architrave
            x = c2
        if x < b:
            muro(x, y1, b, y2, h, tipo="lungo")


AP_ALTO = [(2.79, 3.60, 0, H_AP),      # porta camera sud -> patio
           (4.50, 6.60, 0, H_AP),      # apertura vetrata 2,10 x 2,10
           (8.54, 9.45, 0, H_AP),      # porta del salone (a bilico)
           (11.39, 13.50, 0, H_AP),    # apertura vetrata
           (14.40, 15.21, 0, H_AP)]    # porta camera nord -> patio
AP_BASSO = [(4.50, 6.60, 0, H_AP), (8.54, 9.45, 0, H_AP), (11.39, 13.50, 0, H_AP),
            (14.40, 15.21, 0, H_AP),   # porta del disimpegno nord -> stenditoio
            (15.90, 17.00, 1.00, H_AP)]  # finestra della cucina (davanzale 1,00, alta 1,10)
muro_lungo(6.00, AP_ALTO)
muro_lungo(11.58, AP_BASSO)

# testate del volume alto (muri spessi 27 tra salone e zone basse), con il passaggio largo 81
for xa, xb in ((4.23, 4.50), (13.50, 13.77)):
    muro(xa, 6.42, xb, 9.61, H_ALTO, tipo="alto")
    muro(xa, 9.61, xb, 10.42, H_ALTO, z1=H_AP, tipo="alto")
    muro(xa, 10.42, xb, 11.58, H_ALTO, tipo="alto")
# muri bassi a L nei patii: muro 27 lungo 4,93 + risvolto 90 x 27 in testa (verso il patio piccolo)
for (xw, xr1, xr2) in ((4.23, 3.60, 4.50), (13.50, 13.50, 14.40)):
    muro(xw, 1.07, xw + 0.27, 6.00, H_BASSO, tipo="basso")
    muro(xr1, 1.07, xr2, 1.34, H_BASSO, tipo="basso")
    muro(xw, 12.00, xw + 0.27, 16.93, H_BASSO, tipo="basso")
    muro(xr1, 16.66, xr2, 16.93, H_BASSO, tipo="basso")
# tramezzi (fino al soffitto delle stanze basse, 2,50)
TRAMEZZI = [(0.44, 9.61, 2.79, 9.74),      # tra camera sud e bagno
            (2.65, 10.53, 2.79, 11.58),    # tra bagno e aseo/disimpegno (porta del bagno 9,74-10,53)
            (3.60, 10.42, 4.21, 10.55),    # sopra l'aseo (porta 2,79-3,60)
            (15.21, 9.00, 17.58, 9.13),    # tra camera nord e cucina
            (15.21, 9.13, 15.34, 9.72),    # cucina, a sinistra della porta
            (15.21, 10.53, 15.34, 11.58)]  # cucina, sotto la porta
for t in TRAMEZZI:
    muro(*t, SOFF_BASSO, tipo="tramezzo")
# armadi (alti come i muri bassi: altezza non scritta, ipotesi)
ARMADI = [(3.60, 6.42, 4.23, 9.61), (13.77, 6.42, 14.40, 9.61), (13.77, 10.53, 14.40, 11.58)]
for a in ARMADI:
    muro(*a, H_AP, tipo="armadio")

TETTI = [  # (x1, y1, x2, y2, intradosso)
    (0.42, 6.42, 4.23, 11.58, SOFF_BASSO), (13.77, 6.42, L - 0.42, 11.58, SOFF_BASSO),
    (4.50, 6.42, 13.50, 11.58, SOFF_ALTO)]
VASCA = (7.50, 0.82, 10.50, 2.02)           # blu: misurata sulla planta acotada (3,00 x 1,20)
LIMONI = [(6.60, 3.30), (11.40, 3.30), (6.60, 14.70), (11.40, 14.70)]   # blu: pianta del sito
FOSSA = 0.60

# ambienti: nome, poligono (rettangoli), larghezza x profondita' scritte, superficie
STANZE = [
    ("Salone", [(4.50, 6.42, 13.50, 11.58)], "9,00 × 5,16", 9.00 * 5.16),
    ("Camera sud", [(0.42, 6.42, 3.60, 9.61)], "3,18 × 3,19", 3.18 * 3.19),
    ("Camera nord", [(14.40, 6.42, 17.58, 9.00), (14.40, 9.00, 15.21, 9.61)], "3,18 × 2,58 + 0,81 × 0,61", 3.18 * 2.58 + 0.81 * 0.61),
    ("Cucina", [(15.34, 9.13, 17.56, 11.58)], "2,22 × 2,43", 2.22 * 2.43),
    ("Bagno", [(0.44, 9.74, 2.65, 11.58)], "2,21 × 1,84", 2.21 * 1.84),
    ("Aseo (wc)", [(2.79, 10.55, 4.21, 11.58)], "1,42 × 1,03", 1.42 * 1.03),
    ("Disimpegno sud", [(2.79, 9.74, 3.60, 10.42), (3.60, 9.61, 4.50, 10.42)], "0,81 × 0,68 + passaggio 0,90 × 0,81", 0.81 * 0.68 + 0.90 * 0.81),
    ("Disimpegno nord", [(14.40, 9.61, 15.21, 11.58), (13.50, 9.61, 14.40, 10.42)], "0,81 × 1,97 + passaggio 0,90 × 0,81", 0.81 * 1.97 + 0.90 * 0.81),
]


def num(v, dec=2):
    s = ("%.*f" % (dec, v))
    return s.replace(".", ",")


def area_vuoto():
    fascia = (L - 2 * TP) * (6.00 - TP)            # 17,46 x 5,73
    elle = 0.27 * 4.93 + 0.63 * 0.27               # impronta di un muro basso a L
    netto = 2 * (fascia - 2 * elle)
    return dict(fascia=fascia, elle=elle, netto=netto, lordo=2 * L * 6.0,
                grande=9.00 * 5.73, piccolo=3.96 * 5.73 - 0.63 * 0.27)


# ---------------------------------------------------------------------------------------------
# SVG di base
# ---------------------------------------------------------------------------------------------
class SVG:
    def __init__(self, W, H, unit=""):
        self.W, self.H, self.unit, self.el = W, H, unit, []

    def add(self, s):
        self.el.append(s)

    def line(self, x1, y1, x2, y2, col=NERO, w=1, dash=None, extra=""):
        d = ' stroke-dasharray="%s"' % dash if dash else ""
        self.add('<line x1="%.2f" y1="%.2f" x2="%.2f" y2="%.2f" stroke="%s" stroke-width="%.3f"%s %s/>'
                 % (x1, y1, x2, y2, col, w, d, extra))

    def rect(self, x, y, w, h, fill="none", col="none", sw=0, extra=""):
        self.add('<rect x="%.2f" y="%.2f" width="%.2f" height="%.2f" fill="%s" stroke="%s" stroke-width="%.3f" %s/>'
                 % (x, y, w, h, fill, col, sw, extra))

    def poly(self, pts, fill="none", col="none", sw=0, extra=""):
        self.add('<polygon points="%s" fill="%s" stroke="%s" stroke-width="%.3f" stroke-linejoin="round" %s/>'
                 % (" ".join("%.2f,%.2f" % p for p in pts), fill, col, sw, extra))

    def text(self, x, y, s, size, col=NERO, anchor="middle", weight="normal", rot=0, italic=False, halo=False):
        tr = ' transform="rotate(%.1f %.2f %.2f)"' % (rot, x, y) if rot else ""
        st = ' font-style="italic"' if italic else ""
        h = ' stroke="white" stroke-width="%.2f" paint-order="stroke"' % (size * 0.28) if halo else ""
        self.add('<text x="%.2f" y="%.2f" font-family="%s" font-size="%.2f" fill="%s" text-anchor="%s" font-weight="%s"%s%s%s>%s</text>'
                 % (x, y, FONT, size, col, anchor, weight, st, tr, h, s))

    def save(self, path, w_attr=None, h_attr=None):
        wa = w_attr or "%.0f" % self.W
        ha = h_attr or "%.0f" % self.H
        with open(path, "w") as f:
            f.write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %.2f %.2f" width="%s" height="%s">\n'
                    % (self.W, self.H, wa, ha))
            f.write('<rect x="0" y="0" width="%.2f" height="%.2f" fill="white"/>\n' % (self.W, self.H))
            f.write("\n".join(self.el))
            f.write("\n</svg>\n")
        print("scritto", path)


class Foglio:
    """Disegno in metri con origine (ox, oy) e scala k (unita' per metro)."""

    def __init__(self, svg, ox, oy, k):
        self.s, self.ox, self.oy, self.k = svg, ox, oy, k

    def X(self, x):
        return self.ox + x * self.k

    def Y(self, y):
        return self.oy + y * self.k

    def fs(self, m):          # dimensione del testo espressa in metri del disegno
        return m * self.k

    def rect(self, x1, y1, x2, y2, **kw):
        self.s.rect(self.X(x1), self.Y(y1), (x2 - x1) * self.k, (y2 - y1) * self.k, **kw)

    def line(self, x1, y1, x2, y2, **kw):
        self.s.line(self.X(x1), self.Y(y1), self.X(x2), self.Y(y2), **kw)

    def text(self, x, y, s, size_m, **kw):
        self.s.text(self.X(x), self.Y(y), s, self.fs(size_m), **kw)

    def quota(self, a, b, pos, lab, col=NERO, vert=False, size=0.21, lw=0.012, tick=0.10, ext=None, side=-1,
              lab_off=0.0):
        """Quota da a a b; orizzontale alla quota y=pos (vert=False) o verticale a x=pos.
        ext: (da, a) coordinate delle linee di richiamo. side: testo sopra (-1) / sotto (+1) o a sinistra/destra."""
        k = self.k
        if not vert:
            self.line(a, pos, b, pos, col=col, w=lw * k)
            for t in (a, b):
                self.line(t - tick / 2, pos + tick / 2, t + tick / 2, pos - tick / 2, col=col, w=lw * 2 * k)
                if ext is not None:
                    self.line(t, ext[0], t, ext[1], col=col, w=lw * 0.7 * k)
            off = -0.06 if side < 0 else size + 0.04
            self.text((a + b) / 2 + lab_off, pos + off, lab, size, col=col, halo=True)
        else:
            self.line(pos, a, pos, b, col=col, w=lw * k)
            for t in (a, b):
                self.line(pos - tick / 2, t + tick / 2, pos + tick / 2, t - tick / 2, col=col, w=lw * 2 * k)
                if ext is not None:
                    self.line(ext[0], t, ext[1], t, col=col, w=lw * 0.7 * k)
            off = -0.06 if side < 0 else size + 0.04
            xx = pos + (off if side > 0 else off)
            self.s.text(self.X(pos + (-0.06 if side < 0 else 0.06 + size * 0.8)), self.Y((a + b) / 2 + lab_off), lab,
                        self.fs(size), col=col, rot=-90, halo=True)

    def catena(self, punti, labels, pos, cols=None, vert=False, size=0.21, ext=None, side=-1, offs=None):
        for i in range(len(punti) - 1):
            c = cols[i] if cols else NERO
            o = offs[i] if offs else 0.0
            if labels[i] is None:
                continue
            self.quota(punti[i], punti[i + 1], pos, labels[i], col=c, vert=vert, size=size, ext=ext, side=side,
                       lab_off=o)


# ---------------------------------------------------------------------------------------------
# PIANTA
# ---------------------------------------------------------------------------------------------
def porta(f, cx, cy, w, verso, col=NERO):
    """Porta: cerniera in (cx, cy), anta lunga w; verso = (dx_anta, dy_anta, dx_chiusa, dy_chiusa)
    direzioni unitarie dell'anta aperta e della porta chiusa (lungo il vano)."""
    ax, ay, bx, by = verso
    k = f.k
    f.line(cx, cy, cx + ax * w, cy + ay * w, col=col, w=0.02 * k)
    # arco da anta aperta a porta chiusa
    p1 = (f.X(cx + ax * w), f.Y(cy + ay * w))
    p2 = (f.X(cx + bx * w), f.Y(cy + by * w))
    cross = ax * by - ay * bx
    sweep = 1 if cross > 0 else 0
    f.s.add('<path d="M %.2f %.2f A %.2f %.2f 0 0 %d %.2f %.2f" fill="none" stroke="%s" stroke-width="%.3f"/>'
            % (p1[0], p1[1], w * k, w * k, sweep, p2[0], p2[1], col, 0.01 * k))


def disegna_pianta(f, stampa=False):
    """Disegna la pianta quotata sul foglio f (metri). stampa=True: versione per il PDF 1:100."""
    k = f.k
    S = f.s
    sz = 0.21 if not stampa else 0.19
    # pavimento dei patii e della casa: bianco; terreno esterno: niente
    # vasca, fosse dei limoni
    vx1, vy1, vx2, vy2 = VASCA
    f.rect(vx1, vy1, vx2, vy2, fill="#d6ebf7", col=BLU, sw=0.02 * k)
    f.text((vx1 + vx2) / 2, (vy1 + vy2) / 2 + 0.07, "vasca", sz, col=BLU, italic=True)
    for (cx, cy) in LIMONI:
        f.rect(cx - FOSSA / 2, cy - FOSSA / 2, cx + FOSSA / 2, cy + FOSSA / 2, fill="#efe6d6", col=BLU, sw=0.015 * k)
        S.add('<circle cx="%.2f" cy="%.2f" r="%.2f" fill="none" stroke="%s" stroke-width="%.3f" stroke-dasharray="%.2f %.2f"/>'
              % (f.X(cx), f.Y(cy), 1.05 * k, VERDE, 0.012 * k, 0.06 * k, 0.05 * k))
        S.add('<circle cx="%.2f" cy="%.2f" r="%.2f" fill="%s"/>' % (f.X(cx), f.Y(cy), 0.06 * k, VERDE))
    # armadi (tratteggio leggero) e cucina/bagno
    for (a, b, c, d) in ARMADI:
        f.rect(a, b, c, d, fill="#eeeeee", col=NERO, sw=0.012 * k)
        f.line(a, b, c, d, col=GRIGIO, w=0.008 * k)
        f.line(a, d, c, b, col=GRIGIO, w=0.008 * k)
    # cucina: banconi (blu, misurati) con lavello e fuochi
    for (a, b, c, d) in ((15.34, 9.13, 17.56, 9.72), (16.96, 9.72, 17.56, 11.58), (15.34, 10.98, 16.96, 11.58)):
        f.rect(a, b, c, d, fill="#f6f6f6", col=GRIGIO, sw=0.012 * k)
    for cx in (16.17, 16.73):
        S.add('<circle cx="%.2f" cy="%.2f" r="%.2f" fill="none" stroke="%s" stroke-width="%.3f"/>'
              % (f.X(cx), f.Y(11.28), 0.22 * k, GRIGIO, 0.01 * k))
    for (cx, cy) in ((17.12, 10.25), (17.40, 10.25), (17.12, 10.62), (17.40, 10.62)):
        S.add('<circle cx="%.2f" cy="%.2f" r="%.2f" fill="none" stroke="%s" stroke-width="%.3f"/>'
              % (f.X(cx), f.Y(cy), 0.11 * k, GRIGIO, 0.01 * k))
    # bagno: vasca da bagno lunga 1,82, sanitari; aseo: wc
    f.rect(0.44, 9.74, 1.14, 11.56, fill="#f6f6f6", col=GRIGIO, sw=0.012 * k)
    for (cx, cy, r) in ((2.40, 10.00, 0.2), (1.62, 11.30, 0.2), (2.30, 11.30, 0.2), (3.92, 11.20, 0.2)):
        S.add('<circle cx="%.2f" cy="%.2f" r="%.2f" fill="none" stroke="%s" stroke-width="%.3f"/>'
              % (f.X(cx), f.Y(cy), r * k, GRIGIO, 0.01 * k))
    # muri: pieni neri (tagliati a 1 m da terra) - i muri bassi grigio scuro
    for m in MURI:
        if m["tipo"] == "armadio" or m["z1"] > 1.2:     # architravi e davanzali sopra il piano di taglio
            continue
        if m["z1"] > 0 and m["z2"] >= 1.0:              # davanzale della finestra: sotto il taglio
            continue
        col = "#2b2b2b" if m["tipo"] != "basso" else "#6d6d6d"
        f.rect(m["x1"], m["y1"], m["x2"], m["y2"], fill=col, col=col, sw=0.004 * k)
    # davanzale finestra cucina: linea sottile nel vano
    f.rect(15.90, 11.58, 17.00, 12.00, fill="white", col=NERO, sw=0.012 * k)
    f.line(15.90, 11.79, 17.00, 11.79, col=NERO, w=0.012 * k)
    # vetri delle 4 aperture 2,10 x 2,10
    for (a, b) in ((4.50, 6.60), (11.39, 13.50)):
        for y in (6.21, 11.79):
            f.line(a, y - 0.03, b, y - 0.03, col=BLU if False else "#4a90c2", w=0.02 * k)
            f.line(a, y + 0.03, b, y + 0.03, col="#4a90c2", w=0.02 * k)
    # cancello scorrevole (posizione aperta tratteggiata)
    f.line(0.80, 17.86, 3.60, 17.86, col=NERO, w=0.03 * k)
    f.line(3.60, 17.66, 6.40, 17.66, col=NERO, w=0.015 * k, dash="%.2f %.2f" % (0.1 * k, 0.06 * k))
    # porte
    porta(f, 3.60, 6.42, 0.81, (0, 1, -1, 0))        # camera sud -> patio (si apre verso la camera)
    porta(f, 3.60, 9.61, 0.81, (0, -1, -1, 0))       # disimpegno -> camera sud
    porta(f, 2.72, 10.53, 0.79, (-1, 0, 0, -1))      # bagno
    porta(f, 2.79, 10.48, 0.81, (0, 1, 1, 0))        # aseo
    porta(f, 14.40, 6.42, 0.81, (0, 1, 1, 0))        # camera nord -> patio
    porta(f, 14.40, 9.61, 0.81, (0, -1, 1, 0))       # disimpegno -> camera nord
    porta(f, 15.27, 9.72, 0.81, (1, 0, 0, 1))        # cucina
    porta(f, 15.21, 12.00, 0.81, (0, 1, -1, 0))      # disimpegno nord -> stenditoio
    porta(f, 9.45, L - TP, 0.91, (0, -1, -1, 0))     # ingresso
    for y0, s in ((6.21, 1), (11.79, -1)):           # porte a bilico del salone
        porta(f, 8.54, y0, 0.91, (0, s, 1, 0))
        porta(f, 8.54, y0, 0.91, (0, -s, 1, 0))
    # assi di simmetria
    dd = "%.2f %.2f %.2f %.2f" % (0.5 * k, 0.12 * k, 0.06 * k, 0.12 * k)
    f.line(9.0, -0.45, 9.0, L + 0.45, col=ROSSO, w=0.012 * k, dash=dd)
    f.line(-0.45, 9.0, L + 0.45, 9.0, col=ROSSO, w=0.012 * k, dash=dd)
    if not stampa:
        f.text(9.1, 0.62, "asse di simmetria", 0.16, col=ROSSO, anchor="start", halo=True)
        f.text(10.6, 8.92, "asse di simmetria", 0.16, col=ROSSO, anchor="start", halo=True)
    # tracce delle sezioni
    if not stampa:
        for (x1, y1, x2, y2, lab, ax, ay) in ((-0.6, 8.0, -0.25, 8.0, "A", 0, -1), (L + 0.25, 8.0, L + 0.6, 8.0, "A", 0, -1),
                                             (9.2, -0.6, 9.2, -0.25, "B", 1, 0), (9.2, L + 0.25, 9.2, L + 0.6, "B", 1, 0)):
            f.line(x1, y1, x2, y2, col=ROSSO, w=0.04 * k)
            cx, cy = (x1 + x2) / 2, (y1 + y2) / 2
            f.line(cx, cy, cx + ax * 0.35, cy + ay * 0.35, col=ROSSO, w=0.03 * k)
            f.text(cx + ax * 0.55 + (0.0 if ax else 0), cy + ay * 0.45 + (0.08 if ax else 0), lab, 0.26, col=ROSSO,
                   weight="bold")

    # ---- testi degli ambienti
    lab = 0.22 if not stampa else 0.2
    def stanza(x, y, nome, dim, area, col=NERO, s=lab):
        f.text(x, y - s * 1.05, nome.upper(), s, col=col, weight="bold", halo=True)
        f.text(x, y + 0.02, dim, s * 0.9, col=col, halo=True)
        if area:
            f.text(x, y + s * 1.05, area, s * 0.9, col=col, halo=True)
    stanza(9.0, 8.55, "Salone", "9,00 × 5,16", "46,44 m²")
    stanza(2.0, 7.9, "Camera", "3,18 × 3,19", "10,14 m²")
    stanza(16.0, 7.55, "Camera", "3,18 × 2,58", "+ 0,81 × 0,61 = 8,70 m²", s=0.2)
    stanza(16.2, 10.35, "Cucina", "2,22 × 2,43", "5,39 m²", s=0.19)
    stanza(1.75, 10.45, "Bagno", "2,21 × 1,84", "4,07 m²", s=0.17)
    f.text(3.42, 11.32, "WC", 0.17, weight="bold", halo=True)
    f.text(3.42, 11.52, "1,42×1,03", 0.13, halo=True)
    f.text(3.20, 10.12, "D", 0.17, weight="bold", halo=True)
    f.text(14.81, 10.95, "D", 0.17, weight="bold", halo=True)
    # patii
    stanza(9.0, 4.3, "Patio (con la vasca)", "9,00 × 5,73", "51,57 m²", s=0.24)
    stanza(9.0, 14.55, "Patio dell'ingresso", "9,00 × 5,73", "51,57 m²", s=0.24)
    stanza(2.0, 3.0, "Patio", "3,96 × 5,73", "22,52 m²", s=0.2)
    stanza(16.0, 3.0, "Patio", "3,96 × 5,73", "22,52 m²", s=0.2)
    stanza(2.0, 14.9, "Garage (patio)", "3,96 × 5,73", "22,52 m²", s=0.2)
    stanza(16.0, 14.9, "Stenditoio (patio)", "3,96 × 5,73", "22,52 m²", s=0.2)
    f.text(3.92, 3.6, "nicchia 0,63", 0.15, rot=-90, col=NERO, halo=True)
    f.text(14.08, 3.6, "nicchia 0,63", 0.15, rot=-90, col=NERO, halo=True)
    f.text(4.75, 3.6, "muro basso h " + num(H_BASSO), 0.16, rot=-90, col="#555", halo=True)
    f.text(13.25, 3.6, "muro basso h " + num(H_BASSO), 0.16, rot=-90, col="#555", halo=True)
    f.text(4.75, 14.45, "muro basso h " + num(H_BASSO), 0.16, rot=-90, col="#555", halo=True)
    f.text(13.25, 14.45, "muro basso h " + num(H_BASSO), 0.16, rot=-90, col="#555", halo=True)
    # quote di livello
    def livello(x, y, s, col=NERO):
        S.poly([(f.X(x), f.Y(y)), (f.X(x - 0.12), f.Y(y - 0.18)), (f.X(x + 0.12), f.Y(y - 0.18))], fill=col)
        f.text(x + 0.18, y - 0.02, s, 0.18, col=col, anchor="start", halo=True)
    livello(6.0, 9.75, "±0,00")
    livello(6.6, 5.0, "±0,00")
    livello(6.6, 13.4, "±0,00")
    if not stampa:
        livello(L + 0.35, L + 0.55, "−0,15 terreno")

    # ---- QUOTE
    # sopra (fuori): catena dei muri e patii, poi il totale
    xs = [0, 0.27, 3.60, 4.23, 4.50, 13.50, 13.77, 14.40, 17.73, L]
    labs = ["0,27", "3,33", "0,63", "0,27", "9,00", "0,27", "0,63", "3,33", "0,27"]
    offs = [-0.12, 0, -0.08, 0.1, 0, -0.1, 0.08, 0, 0.12]
    f.catena(xs, labs, -0.75, vert=False, size=sz, ext=(-0.85, -0.1), offs=offs)
    f.quota(4.50, 13.50, -1.35, "2A = 9,00", size=sz)
    f.quota(0, 4.50, -1.35, "A = 4,50", size=sz)
    f.quota(13.50, L, -1.35, "A = 4,50", size=sz)
    f.quota(0, L, -1.95, "18,00", size=sz * 1.15, ext=(-2.05, -1.45))
    # sinistra (fuori): catena verticale
    ys = [0, 0.27, 1.07, 1.34, 6.00, 6.42, 9.61, 9.74, 11.58, 12.00, 16.66, 16.93, 17.73, L]
    labs = ["0,27", "0,80", "0,27", "4,66", "0,42", "3,19", "0,13", "1,84", "0,42", "4,66", "0,27", "0,80", "0,27"]
    offs = [-0.15, 0, 0.12, 0, -0.05, 0, -0.15, 0, 0.12, 0, -0.12, 0, 0.15]
    f.catena(ys, labs, -0.75, vert=True, size=sz, ext=(-0.85, -0.1), offs=offs)
    f.catena([0, 6.0, 12.0, L], ["6,00", "6,00", "6,00"], -1.35, vert=True, size=sz)
    if not stampa:
        f.quota(0, L, -1.95, "18,00", vert=True, size=sz * 1.15, ext=(-2.05, -1.45))
    # destra (fuori): catena del lato della cucina (nel PDF non ci sta: le misure sono nelle stanze)
    ys = [6.00, 6.42, 9.00, 9.13, 11.56, 12.00]
    labs = ["0,42", "2,58", "0,13", "2,43", "0,44"]
    if stampa:
        ys, labs = [], []
    cols = [NERO, NERO, NERO, NERO, BLU]
    f.catena(ys, labs, L + 0.75, cols=cols, vert=True, size=sz, ext=(L + 0.1, L + 0.85), side=1, offs=[-0.1, 0, -0.18, 0, 0.12])
    if not stampa:
        f.catena([0, 0.27, 1.07, 1.34, 6.00], ["0,27", "0,80", "0,27", "4,66"], L + 0.75, vert=True, size=sz,
                 ext=(L + 0.1, L + 0.85), side=1, offs=[-0.15, 0, 0.12, 0])
        f.catena([12.00, 16.66, 16.93, 17.73, L], ["4,66", "0,27", "0,80", "0,27"], L + 0.75, vert=True, size=sz,
                 ext=(L + 0.1, L + 0.85), side=1, offs=[0, -0.12, 0, 0.15])
    # sotto (fuori): aperture del muro d'ingresso
    xs = [0, 0.80, 3.60, 8.54, 9.45, L]
    labs = ["0,80", "2,80 cancello", "4,94", "0,91", "8,55"]
    f.catena(xs, labs, L + 0.75, vert=False, size=sz, ext=(L + 0.1, L + 0.85), side=1)
    f.quota(0, L, L + 1.4, "18,00", size=sz * 1.15, side=1, ext=(L + 0.95, L + 1.5))
    # dentro: aperture del muro lungo in alto (nel patio grande e nei patii piccoli)
    xs = [4.50, 6.60, 8.54, 9.45, 11.39, 13.50]
    labs = ["2,10", "1,94", "0,91", "1,94", "2,10"]
    f.catena(xs, labs, 5.55, vert=False, size=sz, ext=(5.65, 6.0))
    f.catena([0, 0.42, 2.79, 3.60], ["0,42", "2,37", "0,81"], 5.55, size=sz, ext=(5.65, 6.0), offs=[-0.05, 0, 0])
    f.catena([14.40, 15.21, 17.58, L], ["0,81", "2,37", "0,42"], 5.55, size=sz, ext=(5.65, 6.0), offs=[0, 0, 0.05])
    # dentro: muro lungo in basso
    f.catena(xs, labs, 12.45, vert=False, size=sz, ext=(12.0, 12.35), side=1)
    f.catena([14.40, 15.21, 15.90, 17.00, 17.73], ["0,81", "0,69", "1,10", "0,73"], 12.45, size=sz,
             ext=(12.0, 12.35), side=1)
    f.text(16.45, 13.05, "finestra cucina", 0.15, col=NERO, halo=True)
    # dentro le zone basse: catene orizzontali
    f.catena([0, 0.42, 3.60, 4.23, 4.50], ["0,42", "3,18", "0,63", "0,27"], 6.85, size=0.17, offs=[-0.08, 0, 0, 0.1])
    f.catena([0, 0.44, 2.65, 2.79, 3.60, 4.21, 4.50], ["0,44", "2,21", "", "0,81", "0,61", "0,29"], 11.0,
             size=0.15, offs=[-0.08, 0, 0, 0, 0, 0.1])
    f.catena([13.50, 13.77, 14.40, 17.58, L], ["0,27", "0,63", "3,18", "0,42"], 6.85, size=0.17, offs=[-0.1, 0, 0, 0.08])
    f.catena([14.40, 15.21, 15.34, 17.56, L], ["0,81", "", "2,22", "0,44"], 9.45, size=0.15, offs=[0, 0, 0, 0.08])
    # passaggi 0,81 tra salone e zone basse
    f.quota(9.61, 10.42, 4.86, "0,81", vert=True, size=0.15, side=1)
    f.quota(9.61, 10.42, 13.14, "0,81", vert=True, size=0.15, side=-1)
    # porta bagno 0,79 e aseo
    # vasca: quote blu
    f.quota(vx1, vx2, vy2 + 0.3, "3,00", col=BLU, size=0.18, side=1)
    f.catena([TP, vy1, vy2], ["0,55", "1,20"], vx2 + 0.3, cols=[BLU, BLU], vert=True, size=0.17, side=1)
    # limoni: quote blu
    f.quota(6.60, 11.40, 3.30, "4,80", col=BLU, size=0.18, side=-1)
    f.quota(0, 3.30, 6.0, "3,30", col=BLU, vert=True, size=0.18, side=-1)
    f.quota(14.70, L, 6.0, "3,30", col=BLU, vert=True, size=0.18, side=-1)
    f.text(6.6, 2.05, "limone", 0.17, col=VERDE, italic=True, halo=True)
    f.text(11.4, 2.05, "limone", 0.17, col=VERDE, italic=True, halo=True)
    f.text(6.6, 16.15, "limone", 0.17, col=VERDE, italic=True, halo=True)
    f.text(11.4, 16.15, "limone", 0.17, col=VERDE, italic=True, halo=True)


def nord(S, x, y, r, col=NERO):
    """Freccia del nord che punta a destra."""
    S.add('<circle cx="%.2f" cy="%.2f" r="%.2f" fill="none" stroke="%s" stroke-width="%.2f"/>' % (x, y, r, col, r * 0.06))
    S.poly([(x + r * 0.95, y), (x - r * 0.5, y - r * 0.35), (x - r * 0.25, y), (x - r * 0.5, y + r * 0.35)], fill=col)
    S.text(x + r * 1.35, y + r * 0.3, "N", r * 0.8, col=col, weight="bold", anchor="start")


def fig_pianta():
    k = 52
    ox, oy = 2.6 * k, 2.6 * k
    W = ox + L * k + 2.0 * k
    H = oy + L * k + 3.6 * k
    S = SVG(W, H)
    f = Foglio(S, ox, oy, k)
    disegna_pianta(f)
    nord(S, f.X(L + 1.15), f.Y(-1.5), 0.42 * k)
    # legenda
    y = f.Y(L + 2.25)
    S.text(f.X(0), y, "Pianta quotata (misure in metri) — orientata come la «Planta acotada» di Campo Baeza (1990): il nord è a destra",
           0.25 * k, anchor="start", weight="bold")
    y2 = y + 0.42 * k
    S.text(f.X(0), y2, "Nero = misura scritta sulla pianta dello studio · Blu = misurata in scala (vasca, limoni, 0,44) · Rosso = assi di simmetria e tracce delle sezioni A e B",
           0.21 * k, anchor="start")
    S.text(f.X(0), y2 + 0.36 * k, ("Muri neri: tagliati sopra 1 m · grigi: muri bassi (h %s) · D = disimpegno · armadi con la croce · vetri delle 4 aperture (larghe 2,10, alte %s) in azzurro · pavimento a ±0,00"
            % (num(H_BASSO), num(H_AP))),
           0.21 * k, anchor="start")
    S.save(OUT + PRE + "1-pianta-quotata.svg")


# ---------------------------------------------------------------------------------------------
# SEZIONI
# ---------------------------------------------------------------------------------------------
TAGLIO = "#2b2b2b"


def fig_sezione_A():
    """Sezione longitudinale A-A: taglio a y = 8,00 (salone e camere), si guarda verso l'alto della pianta
    (verso il patio con la vasca): si vede la faccia interna del muro lungo in alto con le aperture."""
    k = 52
    ox, oy = 1.6 * k, 1.4 * k
    zmax = 5.2
    W = ox + L * k + 2.6 * k
    H = oy + (zmax + 0.8) * k + 2.9 * k
    S = SVG(W, H)
    f = Foglio(S, ox, oy, k)
    Z = lambda z: zmax - z           # z -> coordinata y del foglio (in metri)
    # terreno e pavimento
    f.line(-1.2, Z(TERRENO), 0, Z(TERRENO), col=NERO, w=0.03 * k)
    f.line(L, Z(TERRENO), L + 1.2, Z(TERRENO), col=NERO, w=0.03 * k)
    f.rect(0, Z(0), L, Z(TERRENO - 0.2), fill="#e3e3e3", col=NERO, sw=0.015 * k)
    # vista: faccia interna del muro lungo in alto (y = 6,42) con aperture
    f.rect(0.42, Z(H_CINTA), L - 0.42, Z(0), fill="#fafafa")
    for (a, b, z1, z2) in AP_ALTO:
        f.rect(a, Z(z2), b, Z(z1), fill="white", col=NERO, sw=0.015 * k)
        if b - a > 1.5:
            f.rect(a + 0.04, Z(z2 - 0.04), b - 0.04, Z(z1 + 0.0), fill="#e3f1fa", col="#4a90c2", sw=0.012 * k)
    # parti tagliate
    def taglio(x1, x2, z1, z2):
        f.rect(x1, Z(z2), x2, Z(z1), fill=TAGLIO, col=TAGLIO, sw=0.004 * k)
    taglio(0, 0.42, TERRENO - 0.2, H_CINTA)           # testata sud
    taglio(L - 0.42, L, TERRENO - 0.2, H_CINTA)       # testata nord
    taglio(4.23, 4.50, 0, H_ALTO)                     # testate del volume alto
    taglio(13.50, 13.77, 0, H_ALTO)
    taglio(0.42, 4.23, SOFF_BASSO, SOFF_BASSO + SOLAIO)       # solai bassi
    taglio(13.77, L - 0.42, SOFF_BASSO, SOFF_BASSO + SOLAIO)
    taglio(4.50, 13.50, SOFF_ALTO, SOFF_ALTO + SOLAIO)        # solaio alto
    # armadi tagliati (altezza non scritta: tratteggio)
    for (a, b) in ((3.60, 4.23), (13.77, 14.40)):
        f.rect(a, Z(H_AP), b, Z(0), fill="#cfcfcf", col=NERO, sw=0.012 * k)
    # quote verticali a destra (dal pavimento)
    xq = L + 0.7
    def qv(x, z1, z2, lab, col=NERO, side=1):
        f.quota(Z(z2), Z(z1), x, lab, col=col, vert=True, size=0.2, side=side)
    qv(xq, 0, H_CINTA, num(H_CINTA))
    if PROF:
        qv(xq + 0.75, 0, H_ALTO, num(H_ALTO))
    else:
        qv(xq + 0.75, TERRENO, H_ALTO, "4,85")
    qv(xq, H_CINTA, H_ALTO, num(H_ALTO - H_CINTA))
    # dentro: salone
    qv(6.0, 0, H_AP, num(H_AP))
    qv(6.0, H_AP, SOFF_ALTO, num(SOFF_ALTO - H_AP), col=COL_SOFF)
    qv(7.6, 0, SOFF_ALTO, num(SOFF_ALTO), col=COL_SOFF)
    qv(7.6, SOFF_ALTO, H_ALTO, num(H_ALTO - SOFF_ALTO), col=COL_SOFF)
    f.text(11.6, Z(SOFF_ALTO) + 0.3, "solaio ≈ 0,25", 0.17, col=BLU, halo=True)
    # zone basse
    qv(0.8, 0, SOFF_BASSO, num(SOFF_BASSO), col=COL_SOFF)
    qv(0.8, SOFF_BASSO, H_CINTA, num(H_CINTA - SOFF_BASSO), col=COL_SOFF)
    f.text(1.75, Z(SOFF_BASSO) + 0.3, "solaio ≈ 0,25", 0.17, col=BLU, halo=True)
    qv(15.35, 0, H_AP, num(H_AP))
    qv(15.35, H_AP, SOFF_BASSO, num(SOFF_BASSO - H_AP), col=COL_SOFF)
    qv(17.35 if not PROF else 17.3, 0, SOFF_BASSO, num(SOFF_BASSO), col=COL_SOFF, side=1 if not PROF else -1)
    # quote orizzontali sotto
    xs = [0, 0.42, 3.60, 4.23, 4.50, 13.50, 13.77, 14.40, L - 0.42, L]
    labs = ["0,42", "3,18", "0,63", "0,27", "9,00", "0,27", "0,63", "3,18", "0,42"]
    f.catena(xs, labs, Z(TERRENO) + 0.75, size=0.2, side=1, ext=(Z(TERRENO) + 0.3, Z(TERRENO) + 0.85),
             offs=[-0.1, 0, -0.05, 0.1, 0, -0.1, 0.05, 0, 0.1])
    f.quota(0, L, Z(TERRENO) + 1.35, "18,00", size=0.22, side=1)
    # aperture viste (sopra le porte)
    f.catena([2.79, 3.60], ["0,81"], Z(H_AP) - 0.12, size=0.16)
    f.catena([4.50, 6.60, 8.54, 9.45, 11.39, 13.50], ["2,10", "1,94", "0,91", "1,94", "2,10"], Z(H_AP) - 0.12, size=0.18)
    f.catena([14.40, 15.21], ["0,81"], Z(H_AP) - 0.12, size=0.16)
    # livelli
    for (x, z, s) in ((5.0, 0, "±0,00"), (5.0, H_ALTO, "+" + num(H_ALTO)), (2.6, H_CINTA, "+" + num(H_CINTA)), (L + 1.5, TERRENO, "−0,15")):
        S.poly([(f.X(x), f.Y(Z(z))), (f.X(x - 0.12), f.Y(Z(z)) - 0.18 * k), (f.X(x + 0.12), f.Y(Z(z)) - 0.18 * k)], fill=NERO)
        f.text(x + 0.18, Z(z) - 0.05, s, 0.18, anchor="start", halo=True)
    # nomi
    f.text(9.0, Z(2.8), "SALONE", 0.26, weight="bold")
    f.text(1.85, Z(0.5), "CAMERA SUD", 0.2, weight="bold")
    f.text(16.45 if not PROF else 16.25, Z(1.2 if not PROF else 0.5), "CAMERA NORD", 0.17, weight="bold")
    f.text(3.92, Z(1.0), "armadio", 0.15, rot=-90)
    f.text(14.08, Z(1.0), "armadio", 0.15, rot=-90)
    f.text(-1.1, Z(H_ALTO + 0.15), "SEZIONE A-A (longitudinale)", 0.3, anchor="start", weight="bold")
    yl = f.Y(Z(TERRENO) + 2.05)
    S.text(f.X(-1.1), yl, "Taglio a 8,00 m dal filo in alto della pianta (salone e camere); si guarda verso il patio con la vasca: si vede il muro lungo con porte e aperture.",
           0.21 * k, anchor="start")
    S.text(f.X(-1.1), yl + 0.36 * k, (LEG_PROF if PROF else "Nero = scritto sulle sezioni dello studio (1990) · Blu = misurato (solai 0,25) · Quote dal pavimento (±0,00), 15 cm sopra il terreno."),
           0.21 * k, anchor="start")
    S.save(OUT + PRE + "2-sezione-longitudinale.svg")


def fig_sezione_B():
    """Sezione trasversale B-B: taglio a x = 9,20 (porte a bilico, porta d'ingresso, vasca),
    si guarda verso destra (verso nord, la cucina). In orizzontale c'e' la y della pianta."""
    k = 52
    ox, oy = 1.6 * k, 1.4 * k
    zmax = 5.2
    W = ox + L * k + 2.6 * k
    H = oy + (zmax + 0.8) * k + 2.9 * k
    S = SVG(W, H)
    f = Foglio(S, ox, oy, k)
    Z = lambda z: zmax - z
    f.line(-1.2, Z(TERRENO), 0, Z(TERRENO), col=NERO, w=0.03 * k)
    f.line(L, Z(TERRENO), L + 1.2, Z(TERRENO), col=NERO, w=0.03 * k)
    f.rect(0, Z(0), L, Z(TERRENO - 0.2), fill="#e3e3e3", col=NERO, sw=0.015 * k)
    # VISTE (dietro il taglio, verso destra della pianta)
    # muro di cinta di destra (nord) nei patii, alto 3,40
    f.rect(TP, Z(H_CINTA), 6.00, Z(0), fill="#f4f4f4", col=GRIGIO, sw=0.012 * k)
    f.rect(12.00, Z(H_CINTA), L - TP, Z(0), fill="#f4f4f4", col=GRIGIO, sw=0.012 * k)
    # muri bassi a L (x 13,50): visti nei patii, alti 2,10, da y 1,07 a 6,00 e da 12,00 a 16,93
    f.rect(1.07, Z(H_BASSO), 6.00, Z(0), fill="#e2e2e2", col=NERO, sw=0.015 * k)
    f.rect(12.00, Z(H_BASSO), 16.93, Z(0), fill="#e2e2e2", col=NERO, sw=0.015 * k)
    # testata del volume alto (x 13,50) vista dal salone, con il passaggio 0,81
    f.rect(6.42, Z(SOFF_ALTO), 11.58, Z(0), fill="#fafafa", col=GRIGIO, sw=0.012 * k)
    f.rect(9.61, Z(H_AP), 10.42, Z(0), fill="white", col=NERO, sw=0.015 * k)
    # volume alto visto sopra il muro di cinta: niente (stesso piano); limoni (x 11,40) davanti ai muri bassi
    for cy in (3.30, 14.70):
        f.line(cy, Z(0), cy, Z(1.2), col="#6b4f2a", w=0.05 * k)
        S.add('<ellipse cx="%.2f" cy="%.2f" rx="%.2f" ry="%.2f" fill="#cfe3c4" stroke="%s" stroke-width="%.2f"/>'
              % (f.X(cy), f.Y(Z(1.85)), 0.7 * k, 0.65 * k, VERDE, 0.015 * k))
        f.text(cy + 0.8, Z(2.3), "limone ≈ 2,5 (foto)", 0.16, col=BLU, anchor="start", halo=True)
    # TAGLIATI
    def taglio(y1, y2, z1, z2):
        f.rect(y1, Z(z2), y2, Z(z1), fill=TAGLIO, col=TAGLIO, sw=0.004 * k)
    taglio(0, TP, TERRENO - 0.2, H_CINTA)                     # muro di cinta in alto (ovest)
    taglio(L - TP, L, TERRENO - 0.2, TERRENO)                 # muro d'ingresso: tagliato nella porta
    taglio(L - TP, L, H_AP, H_CINTA)                          # architrave sopra la porta d'ingresso
    for y1 in (6.00, 11.58):                                  # muri lunghi tagliati nelle porte a bilico
        taglio(y1, y1 + TL, H_AP, H_ALTO)
    taglio(6.42, 11.58, SOFF_ALTO, SOFF_ALTO + SOLAIO)        # solaio alto
    # porte a bilico (vetro? anta) e porta d'ingresso: anta in vista come linea
    for y1 in (6.00, 11.58):
        f.rect(y1 + 0.17, Z(H_AP), y1 + 0.25, Z(0), fill="#bbbbbb", col=NERO, sw=0.008 * k)
    f.rect(L - 0.17, Z(H_AP), L - 0.10, Z(0), fill="#bbbbbb", col=NERO, sw=0.008 * k)
    # vasca tagliata (profondita' non scritta)
    vx1, vy1, vx2, vy2 = VASCA
    f.rect(vy1, Z(0), vy2, Z(-0.45), fill="#d6ebf7", col=BLU, sw=0.015 * k, extra='stroke-dasharray="4 3"')
    f.text((vy1 + vy2) / 2, Z(-0.75), "vasca (profondità non quotata)", 0.15, col=BLU)
    # quote
    def qv(x, z1, z2, lab, col=NERO, side=1):
        f.quota(Z(z2), Z(z1), x, lab, col=col, vert=True, size=0.2, side=side)
    xq = L + 0.7
    qv(xq, 0, H_CINTA, num(H_CINTA))
    if PROF:
        qv(xq + 0.75, 0, H_ALTO, num(H_ALTO))
    else:
        qv(xq + 0.75, TERRENO, H_ALTO, "4,85")
    qv(xq, H_CINTA, H_ALTO, num(H_ALTO - H_CINTA))
    qv(7.0, 0, H_AP, num(H_AP))
    qv(7.0, H_AP, SOFF_ALTO, num(SOFF_ALTO - H_AP), col=COL_SOFF)
    qv(7.9, 0, SOFF_ALTO, num(SOFF_ALTO), col=COL_SOFF)
    qv(7.9, SOFF_ALTO, H_ALTO, num(H_ALTO - SOFF_ALTO), col=COL_SOFF)
    f.text(11.0, Z(SOFF_ALTO) + 0.3, "solaio ≈ 0,25", 0.17, col=BLU, halo=True)
    qv(1.6, 0, H_BASSO, num(H_BASSO))
    qv(16.4, 0, H_BASSO, num(H_BASSO))
    ys = [0, TP, 6.00, 6.42, 11.58, 12.00, L - TP, L]
    labs = ["0,27", "5,73", "0,42", "5,16", "0,42", "5,73", "0,27"]
    f.catena(ys, labs, Z(TERRENO) + 0.75, size=0.2, side=1, ext=(Z(TERRENO) + 0.3, Z(TERRENO) + 0.85),
             offs=[-0.12, 0, -0.05, 0, 0.05, 0, 0.12])
    f.catena([0, 6.0, 12.0, L], ["6,00", "6,00", "6,00"], Z(TERRENO) + 1.35, size=0.2, side=1)
    for (x, z, s) in ((3.0, 0, "±0,00"), (7.0, H_ALTO, "+" + num(H_ALTO)), (1.0, H_CINTA, "+" + num(H_CINTA)), (L + 1.5, TERRENO, "−0,15")):
        S.poly([(f.X(x), f.Y(Z(z))), (f.X(x - 0.12), f.Y(Z(z)) - 0.18 * k), (f.X(x + 0.12), f.Y(Z(z)) - 0.18 * k)], fill=NERO)
        f.text(x + 0.18, Z(z) - 0.05, s, 0.18, anchor="start", halo=True)
    f.text(10.0, Z(min(2.85, SOFF_ALTO - 0.75)), "SALONE", 0.26, weight="bold")
    f.text(10.0, Z(min(2.45, SOFF_ALTO - 1.1)), "(dietro: passaggio 0,81)", 0.16)
    f.text(3.0, Z(3.0), "PATIO CON LA VASCA", 0.2, weight="bold")
    f.text(15.0, Z(3.0), "PATIO DELL'INGRESSO", 0.2, weight="bold")
    f.text(4.8, Z(0.35), "muro basso a L (visto)", 0.15, halo=True)
    f.text(13.2, Z(0.35), "muro basso a L (visto)", 0.15, halo=True)
    f.text(L - 0.45, Z(1.05), "porta d'ingresso h " + num(H_AP), 0.15, rot=-90, halo=True)
    f.text(-1.1, Z(H_ALTO + 0.15), "SEZIONE B-B (trasversale)", 0.3, anchor="start", weight="bold")
    yl = f.Y(Z(TERRENO) + 2.05)
    S.text(f.X(-1.1), yl, "Taglio a 9,20 m dal filo sinistro della pianta (porte a bilico del salone, vasca, porta d'ingresso); si guarda verso nord (la cucina).",
           0.21 * k, anchor="start")
    S.text(f.X(-1.1), yl + 0.36 * k, "A sinistra il patio con la vasca, a destra quello dell'ingresso. Le tre fasce sono uguali: 6,00 + 6,00 + 6,00.",
           0.21 * k, anchor="start")
    S.text(f.X(-1.1), yl + 0.72 * k, (LEG_PROF if PROF else "Nero = scritto sulle sezioni dello studio (1990) · Blu = misurato o stimato dalle foto · Quote dal pavimento (±0,00), 15 cm sopra il terreno."),
           0.21 * k, anchor="start")
    S.save(OUT + PRE + "3-sezione-trasversale.svg")


# ---------------------------------------------------------------------------------------------
# MATRICI GEOMETRICHE e PIENI/VUOTI
# ---------------------------------------------------------------------------------------------
def contorno_leggero(f, col="#c8c8c8"):
    for m in MURI:
        if m["z1"] > 1.2 or m["tipo"] == "armadio":
            continue
        f.rect(m["x1"], m["y1"], m["x2"], m["y2"], fill=col, col=col, sw=0.002 * f.k)


def fig_matrici():
    k = 30
    ox, oy = 1.6 * k, 1.8 * k
    gap = 4.0
    W = ox + (2 * L + gap) * k + 1.4 * k
    H = oy + L * k + 3.6 * k
    S = SVG(W, H)
    # 1) fasce uguali e A-2A-A
    f = Foglio(S, ox, oy, k)
    contorno_leggero(f)
    f.rect(0, 0, L, L, col=NERO, sw=0.05 * k)
    for y in (6.0, 12.0):
        f.line(0, y, L, y, col=ROSSO, w=0.06 * k)
    for x in (4.5, 13.5):
        f.line(x, 0, x, L, col=BLU, w=0.06 * k)
    f.rect(0, 6.0, L, 12.0, fill=ROSSO, extra='fill-opacity="0.08"')
    dd = "%.1f %.1f %.1f %.1f" % (0.5 * k, 0.15 * k, 0.08 * k, 0.15 * k)
    f.line(9, -0.6, 9, L + 0.6, col=GRIGIO, w=0.03 * k, dash=dd)
    f.line(-0.6, 9, L + 0.6, 9, col=GRIGIO, w=0.03 * k, dash=dd)
    f.catena([0, 6, 12, L], ["6,00", "6,00", "6,00"], -0.6, vert=True, size=0.55, cols=[ROSSO] * 3)
    f.catena([0, 4.5, 13.5, L], ["A = 4,50", "2A = 9,00", "A = 4,50"], -0.6, size=0.55, cols=[BLU] * 3)
    f.text(9, 9.0 - 0.6, "parte coperta", 0.6, col=ROSSO, weight="bold", halo=True)
    f.text(9, 3.2, "patio", 0.6, col=GRIGIO, halo=True)
    f.text(9, 15.2, "patio", 0.6, col=GRIGIO, halo=True)
    # le 4 aperture agli incroci tra muri bassi e muri alti
    for x in (4.5, 13.5):
        for y in (6.0, 12.0):
            S.add('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="none" stroke="%s" stroke-width="%.1f"/>'
                  % (f.X(x), f.Y(y), 0.55 * k, VERDE, 0.08 * k))
    f.text(9, L + 1.0, "1. Quadrato 18 × 18 diviso in tre fasce uguali (rosso)", 0.55, weight="bold")
    f.text(9, L + 1.8, "e in A-2A-A dai muri bassi (blu); cerchi = aperture 2,10 × 2,10", 0.5)
    # 2) doppia simmetria e quadrati
    g = Foglio(S, ox + (L + gap) * k, oy, k)
    contorno_leggero(g)
    g.rect(0, 0, L, L, col=NERO, sw=0.05 * k)
    g.line(9, -0.6, 9, L + 0.6, col=ROSSO, w=0.05 * k, dash=dd)
    g.line(-0.6, 9, L + 0.6, 9, col=ROSSO, w=0.05 * k, dash=dd)
    # il salone 9 x 6 = due quadrati 4,5 x ... ; i patii grandi 9 x 6 (lordo), i patii piccoli 4,5 x 6
    for (x1, y1, x2, y2) in ((4.5, 0, 13.5, 6), (4.5, 12, 13.5, 18), (4.5, 6, 13.5, 12)):
        g.rect(x1, y1, x2, y2, col=BLU, sw=0.05 * k)
        g.line((x1 + x2) / 2, y1, (x1 + x2) / 2, y2, col=BLU, w=0.02 * k, dash="%.1f %.1f" % (0.2 * k, 0.15 * k))
    for (x1, y1, x2, y2) in ((0, 0, 4.5, 6), (13.5, 0, 18, 6), (0, 12, 4.5, 18), (13.5, 12, 18, 18), (0, 6, 4.5, 12), (13.5, 6, 18, 12)):
        g.rect(x1, y1, x2, y2, col=VERDE, sw=0.04 * k)
    for (cx, cy) in LIMONI:
        S.add('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s"/>' % (g.X(cx), g.Y(cy), 0.35 * k, VERDE))
    g.text(9, 3.0, "9 × 6", 0.6, col=BLU, weight="bold", halo=True)
    g.text(9, 9.6, "9 × 6", 0.6, col=BLU, weight="bold", halo=True)
    g.text(9, 15.0, "9 × 6", 0.6, col=BLU, weight="bold", halo=True)
    for (cx, cy) in ((2.25, 3), (15.75, 3), (2.25, 9), (15.75, 9), (2.25, 15), (15.75, 15)):
        g.text(cx, cy + 0.2, "4,5 × 6", 0.5, col=VERDE, halo=True)
    g.text(9, L + 1.0, "2. Doppia simmetria (rosso): moduli 9 × 6 al centro (blu,", 0.55, weight="bold")
    g.text(9, L + 1.8, "ognuno due rettangoli 4,5 × 6) e 4,5 × 6 ai lati (verde); 4 limoni simmetrici", 0.5)
    S.text(ox, H - 0.5 * k, "Matrici geometriche — da ridisegnare in scala 1:200 (il quadrato di 18 m diventa 9 cm). Misure ai fili esterni e agli assi dei muri bassi.",
           0.5 * k, anchor="start")
    S.save(OUT + PRE + "4-matrici-geometriche.svg")


def fig_pieni_vuoti():
    k = 30
    ox, oy = 1.4 * k, 1.4 * k
    gap = 4.0
    W = ox + (2 * L + gap) * k + 1.4 * k
    H = oy + L * k + 3.4 * k
    S = SVG(W, H)
    av = area_vuoto()
    # 1) schema: pieno = parte coperta + muri, vuoto = patii
    f = Foglio(S, ox, oy, k)
    f.rect(0, 0, L, L, fill="white", col=NERO, sw=0.04 * k)
    f.rect(0, 6.0, L, 12.0, fill="#1f1f1f")
    for m in MURI:
        if m["tipo"] in ("cinta", "basso") and m["z1"] == 0:
            f.rect(m["x1"], m["y1"], m["x2"], m["y2"], fill="#1f1f1f")
    f.text(9, 9.25, "PIENO  6 × 18 = 108 m²", 0.62, col="white", weight="bold")
    f.text(9, 3.4, "VUOTO", 0.62, weight="bold")
    f.text(9, 15.4, "VUOTO", 0.62, weight="bold")
    f.text(9, L + 1.0, "1. Pieno (parte coperta e muri) e vuoto (patii)", 0.55, weight="bold")
    f.text(9, L + 1.8, "il pieno è 1/3 del quadrato, il vuoto 2/3", 0.5)
    # 2) superfici del vuoto (netto tra i muri)
    g = Foglio(S, ox + (L + gap) * k, oy, k)
    g.rect(0, 0, L, L, fill="white", col=NERO, sw=0.04 * k)
    g.rect(0, 6.0, L, 12.0, fill="#9a9a9a")
    for m in MURI:
        if m["tipo"] in ("cinta", "basso") and m["z1"] == 0:
            g.rect(m["x1"], m["y1"], m["x2"], m["y2"], fill="#1f1f1f")
    for (x1, y1, x2, y2, c) in ((4.50, TP, 13.50, 6.0, "#cfe6f5"), (4.50, 12.0, 13.50, L - TP, "#cfe6f5"),
                                (TP, TP, 4.23, 6.0, "#e2f0d9"), (13.77, TP, L - TP, 6.0, "#e2f0d9"),
                                (TP, 12.0, 4.23, L - TP, "#e2f0d9"), (13.77, 12.0, L - TP, L - TP, "#e2f0d9")):
        g.rect(x1, y1, x2, y2, fill=c)
    for m in MURI:
        if m["tipo"] == "basso":
            g.rect(m["x1"], m["y1"], m["x2"], m["y2"], fill="#1f1f1f")
    g.text(9, 3.0, "51,57 m²", 0.6, weight="bold")
    g.text(9, 15.0, "51,57 m²", 0.6, weight="bold")
    for (cx, cy) in ((2.25, 3.4), (15.75, 3.4), (2.25, 15.2), (15.75, 15.2)):
        g.text(cx, cy, "22,52", 0.55, weight="bold")
    g.text(9, 9.25, "coperto: 108 m² lordi", 0.55, col="white", weight="bold")
    g.text(9, L + 1.0, "2. Vuoto netto tra i muri: %s m² (lordo 216 m²)" % num(av["netto"], 1), 0.55, weight="bold")
    g.text(9, L + 1.8, "2 × 51,57 + 4 × 22,52 + i passaggi di 0,80 dietro i muri bassi", 0.5)
    S.text(ox, H - 0.5 * k, "Schema pieni/vuoti — da ridisegnare in scala 1:200 (18 m = 9 cm).", 0.5 * k, anchor="start")
    S.save(OUT + PRE + "5-pieni-vuoti.svg")


# ---------------------------------------------------------------------------------------------
# VISTA 3D (assonometria dall'alto, angolo in basso a sinistra = sud-est)
# ---------------------------------------------------------------------------------------------
def fig_3d():
    A = math.radians(-35)        # rotazione della pianta
    EL = math.radians(52)        # inclinazione dello sguardo
    ca, sa = math.cos(A), math.sin(A)
    k = 40

    def P(x, y, z):
        X = x * ca - y * sa
        Yp = x * sa + y * ca
        return X, Yp * math.sin(EL) - z * math.cos(EL)

    def depth(x, y, z):
        Yp = x * sa + y * ca
        return Yp * math.cos(EL) + z * math.sin(EL)

    facce = []   # (depth, pts3d, fill, opacity)
    col_top, col_l, col_r = "#ffffff", "#d9d9d9", "#b8b8b8"

    def box(x1, y1, z1, x2, y2, z2, op=1.0, tint=None, chunk=0.9):
        nx = max(1, int(math.ceil((x2 - x1) / chunk)))
        ny = max(1, int(math.ceil((y2 - y1) / chunk)))
        nz = max(1, int(math.ceil((z2 - z1) / 0.6)))
        for i in range(nx):
          for j in range(ny):
            for q in range(nz):
                a1, a2 = x1 + (x2 - x1) * i / nx, x1 + (x2 - x1) * (i + 1) / nx
                b1, b2 = y1 + (y2 - y1) * j / ny, y1 + (y2 - y1) * (j + 1) / ny
                c1, c2 = z1 + (z2 - z1) * q / nz, z1 + (z2 - z1) * (q + 1) / nz
                c = ((a1 + a2) / 2, (b1 + b2) / 2, (c1 + c2) / 2)
                d = depth(*c)
                t = tint or {}
                if q == nz - 1:
                    facce.append((d + 0.001, [(a1, b1, c2), (a2, b1, c2), (a2, b2, c2), (a1, b2, c2)], t.get("top", col_top), op))
                # facce visibili: -x (sa<0 -> normale -x ha Y' = -sa > 0) e +y
                if i == 0:
                    facce.append((d, [(a1, b1, c1), (a1, b2, c1), (a1, b2, c2), (a1, b1, c2)], t.get("l", col_l), op))
                if j == ny - 1:
                    facce.append((d, [(a1, b2, c1), (a2, b2, c1), (a2, b2, c2), (a1, b2, c2)], t.get("r", col_r), op))

    vicini = ("cinta",)
    for m in MURI:
        op = 1.0
        # muri di cinta in basso e a sinistra (verso chi guarda): trasparenti per vedere dentro
        if m["tipo"] == "cinta" and (m["y1"] >= L - TP - 1e-6 or m["x2"] <= TP + 1e-6):
            op = 0.28
        if m["tipo"] == "testata" and m["x2"] <= 0.5:
            op = 0.28
        tint = None
        if m["tipo"] == "basso":
            tint = {"top": "#f2f2f2", "l": "#cccccc", "r": "#a9a9a9"}
        box(m["x1"], m["y1"], m["z1"], m["x2"], m["y2"], m["z2"], op=op, tint=tint)
    for (x1, y1, x2, y2, sof) in TETTI:
        box(x1, y1, sof, x2, y2, sof + SOLAIO, op=1.0)
    # vetri
    for (a, b) in ((4.50, 6.60), (11.39, 13.50)):
        for y in (6.19, 11.79):
            facce.append((depth((a + b) / 2, y + 0.02, 1.05), [(a, y + 0.02, 0), (b, y + 0.02, 0), (b, y + 0.02, H_AP), (a, y + 0.02, H_AP)],
                          "#9cc7e6", 0.45))
    facce.sort(key=lambda t: t[0])
    xs, ys = [], []
    for x in (0, L):
        for y in (0, L):
            for z in (0, H_ALTO):
                px, py = P(x, y, z)
                xs.append(px)
                ys.append(py)
    mx, my = min(xs) - 1.5, min(ys) - 1.2
    W = (max(xs) - min(xs) + 3.0) * k
    H = (max(ys) - min(ys) + 3.6) * k
    S = SVG(W, H)
    T = lambda p: ((p[0] - mx) * k, (p[1] - my) * k)
    # pavimento, vasca, limoni (sotto tutto)
    S.poly([T(P(0, 0, 0)), T(P(L, 0, 0)), T(P(L, L, 0)), T(P(0, L, 0))], fill="#f1ece2", col="#999", sw=1)
    vx1, vy1, vx2, vy2 = VASCA
    S.poly([T(P(vx1, vy1, 0)), T(P(vx2, vy1, 0)), T(P(vx2, vy2, 0)), T(P(vx1, vy2, 0))], fill="#9fd0ea", col=BLU, sw=1)
    for f_ in facce:
        d, pts, fill, op = f_
        q = [T(P(*p)) for p in pts]
        extra = 'fill-opacity="%.2f"' % op if op < 1 else ""
        sc = fill if op >= 1 else "none"
        S.poly(q, fill=fill, col=sc, sw=0.6, extra=extra)
    # spigoli dei muri trasparenti
    for m in MURI:
        if m["tipo"] == "cinta" and (m["y1"] >= L - TP - 1e-6 or m["x2"] <= TP + 1e-6) or (m["tipo"] == "testata" and m["x2"] <= 0.5):
            x1, y1, x2, y2, z1, z2 = m["x1"], m["y1"], m["x2"], m["y2"], m["z1"], m["z2"]
            for (a, b) in (((x1, y2, z2), (x2, y2, z2)), ((x1, y1, z2), (x1, y2, z2)), ((x1, y2, z1), (x1, y2, z2)),
                           ((x2, y2, z1), (x2, y2, z2))):
                pa, pb = T(P(*a)), T(P(*b))
                S.line(pa[0], pa[1], pb[0], pb[1], col="#777", w=0.8, dash="4 3")
    for (cx, cy) in LIMONI:
        pa, pb = T(P(cx, cy, 0)), T(P(cx, cy, 1.3))
        S.line(pa[0], pa[1], pb[0], pb[1], col="#6b4f2a", w=2)
        pc = T(P(cx, cy, 1.9))
        S.add('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="#7fb36a" stroke="%s" stroke-width="1" fill-opacity="0.9"/>'
              % (pc[0], pc[1], 0.75 * k, 0.6 * k, VERDE))
    # etichette
    def etich(x, y, z, s, dx=0, dy=0, col=NERO):
        p = T(P(x, y, z))
        S.text(p[0] + dx, p[1] + dy, s, 13, col=col, weight="bold", halo=True)
    etich(9.0, 9.0, H_ALTO + 0.2, "salone (volume alto, +" + num(H_ALTO) + ")", dy=-6 if not PROF else -24)
    etich(2.2, 9.0, H_CINTA + 0.3, "bagno e camera (+" + num(H_CINTA) + ")", dy=-4)
    etich(15.8, 9.0, H_CINTA + 0.3, "cucina e camera (+" + num(H_CINTA) + ")", dy=-4)
    etich(9.0 if not PROF else 10.4, 4.9 if not PROF else 3.0, 0.2, "patio con la vasca", dy=0)
    etich(9.0, 14.0, 0.2, "patio dell'ingresso", dy=0)
    etich(4.4, 15.2, H_BASSO + 0.2, "muro basso " + num(H_BASSO), dy=-4, col="#444")
    etich(2.1, 15.0, 0.2, "garage", dy=6)
    etich(16.0, 14.8, 0.2, "stenditoio", dy=6)
    etich(12.5, L, 0, "muro di cinta +" + num(H_CINTA) + " (trasparente)", dy=30, col="#555")
    pN = T(P(L + 1.0, 9.0, 0))
    S.text(pN[0], pN[1], "N →", 15, col=ROSSO, weight="bold")
    S.text(12, H - 14, "Vista dall'alto dall'angolo sud-est (ingresso in basso). Muri di cinta davanti resi trasparenti. " + ("Altezze date dal prof a lezione (1/12)." if PROF else "Misure del progetto 1990."),
           13, anchor="start")
    S.save(OUT + PRE + "6-vista-3d.svg")


# ---------------------------------------------------------------------------------------------
# PDF A4 in scala 1:100 esatta
# ---------------------------------------------------------------------------------------------
def pdf_1_100():
    """Pianta 1:100: 1 m = 10 mm. L'SVG ha viewBox in mm e larghezza/altezza in mm."""
    k = 10.0                    # mm per metro
    Wmm, Hmm = 200.0, 287.0     # area utile (A4 210 x 297 con 5 mm di margine)
    ox, oy = 16.5, 40.0
    S = SVG(Wmm, Hmm)
    f = Foglio(S, ox, oy, k)
    disegna_pianta(f, stampa=True)
    nord(S, 186.0, 273.5, 3.2)
    # intestazione in alto a sinistra (come chiede il prof)
    S.rect(2, 2, 92, 17, col=NERO, sw=0.25)
    S.text(4, 7, "Nome e cognome: ______________________", 3.0, anchor="start")
    S.text(4, 12, "Fondamenti di composizione architettonica", 3.0, anchor="start")
    S.text(4, 16.5, "Canale 1 — prof. V. Palmieri — A.A. 2026-27", 2.6, anchor="start")
    S.text(198, 7, "Casa Gaspar — A. Campo Baeza (1990-92)", 3.4, anchor="end", weight="bold")
    S.text(198, 12, "Esercizio 5, azione 1: pianta quotata", 3.0, anchor="end")
    S.text(198, 17, "scala 1:100 — stampare al 100%, senza adattare alla pagina", 2.8, anchor="end", col=ROSSO,
           weight="bold")
    # barra di scala di 5 m = 50 mm
    bx, by = 16.5, 272.0
    for i in range(5):
        S.rect(bx + i * 10, by, 10, 2.5, fill=NERO if i % 2 == 0 else "white", col=NERO, sw=0.2)
    for i in range(6):
        S.text(bx + i * 10, by + 6.5, "%d" % i, 2.6)
    S.text(bx + 55, by + 2.5, "5 m (= 5 cm sul foglio: controlla col righello)", 2.6, anchor="start")
    S.text(bx, 282, "Nero = scritto sulla «Planta acotada» di Campo Baeza (1990) · Blu = misurato in scala · misure in metri · nord a destra",
           2.4, anchor="start")
    svgp = BASE + "img/" + PRE + "pianta-1-100.svg"
    S.save(svgp, w_attr="200mm", h_attr="287mm")
    html = "/private/tmp/claude-501/-Users-nadia-Documents-GitHub-nadia-secondbrain/f069a493-3b2f-415b-97ce-144b7709d29f/scratchpad/gaspar/pianta-1-100.html"
    with open(svgp) as fh:
        svg = fh.read()
    with open(html, "w") as fh:
        fh.write('<!doctype html><html><head><meta charset="utf-8"><title>PRONTO</title><style>'
                 '@page { size: A4 portrait; margin: 0; } html, body { margin: 0; padding: 0; background: white; }'
                 'body { width: 210mm; } .foglio { width: 210mm; height: 296mm; padding: 5mm; box-sizing: border-box; overflow: hidden; }'
                 'svg { display: block; }</style></head><body><div class="foglio">' + svg + '</div></body></html>')
    os.remove(svgp)     # l'SVG serve solo dentro l'HTML
    print("scritto", html)


if __name__ == "__main__":
    av = area_vuoto()
    print("vuoto: fascia %.2f, L %.3f, netto %.2f, lordo %.0f, grande %.2f, piccolo %.2f" %
          (av["fascia"], av["elle"], av["netto"], av["lordo"], av["grande"], av["piccolo"]))
    tot = 0
    for n, r, d, a in STANZE:
        print("%-16s %-36s %6.2f m²" % (n, d, a))
        tot += a
    print("totale stanze %.2f m²; armadi %.2f m²" % (tot, sum((c - a) * (d - b) for a, b, c, d in ARMADI)))
    # controlli di coerenza
    assert abs((0.27 + 3.33 + 0.63 + 0.27) - 4.50) < 1e-9
    assert abs(2.10 + 1.94 + 0.91 + 1.94 + 2.10 - 9.00) < 0.011
    assert abs(0.27 + 0.80 + 0.27 + 4.66 - 6.00) < 1e-9
    assert abs(0.42 + 3.19 + 0.13 + 1.84 + 0.42 - 6.00) < 1e-9
    assert abs(0.80 + 2.80 + 4.94 + 0.91 + 8.55 - 18.00) < 1e-9
    fig_pianta()
    fig_sezione_A()
    fig_sezione_B()
    fig_3d()
    if not PROF:          # non dipendono dalle altezze: restano i file v1
        fig_matrici()
        fig_pieni_vuoti()
        pdf_1_100()
