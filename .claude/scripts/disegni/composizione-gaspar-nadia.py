#!/usr/bin/env python3
"""Esercizio 5 di composizione: la NUOVA CASA GASPAR progettata da Nadia (3/12/2026).
Pianta quotata del piano terra, pianta del livello +3,00 (studio-loft), sezioni A-A e B-B,
vista 3D e PDF A4 della pianta in scala 1:100 esatta.

Uso: python3 -I composizione-gaspar-nadia.py

COORDINATE in metri dal filo esterno del recinto: x verso destra, y verso il basso, z dal pavimento
(terreno = pavimento = ±0,00). Orientamento: SUD IN ALTO, NORD IN BASSO, OVEST A DESTRA, EST A SINISTRA.

Partenza: la disposizione di Nadia con le misure nette delle stanze. Nelle sue misure le stanze si
toccano senza muri: qui i muri sono ricavati tenendo le superfici (vedi la nota, «La casa di Nadia»):
- muri esterni della casa 0,30 (non 0,42: con 0,42 il pieno superava 108);
- muro tra disimpegno/wc/portico e soggiorno 0,27 (porta il bordo del loft); tramezzi 0,12;
- armadi profondi 0,64 (con le ante) invece di 0,71-0,75, cosi' le camere restano larghe 3,60;
- bagno, cucina e camera 1 spostati in alto di 0,30 per far posto al muro tra cucina e soggiorno;
- soggiorno e loft profondi uguali (4,87), cosi' il muro nord e' dritto.
"""
import math
import os

BASE = "/Users/nadia/Documents/GitHub/nadia-secondbrain/anno-1/semestre-1/composizione-architettonica/bozze/"
OUT = BASE + "img/"
SCR = os.environ.get("SCRATCH", "/tmp") + "/"
# Obsidian non ricarica un SVG rifatto con lo stesso nome: a ogni modifica alzare VER e aggiornare la nota
VER = "v6"
# v6 (15/12) = sezione B-B spostata a y = 10,50, come il plastico 1:50 (richiesta di Nadia)
# v5 (4/12) = il tetto del blocco basso diventa un terrazzo a +3,00 con accesso dallo studio
# v4 (3/12) = limone del patio privato spostato sul filo esterno della cucina (chioma staccata da M3)
# v3 (3/12) = aggiunti i tre limoni (uno nel patio privato, due nel patio d'ingresso)
# v1 = muretti fino alla casa e al recinto; v2 (3/12, richiesta di Nadia) = muretti accorciati con passaggi da 0,80
PRE = "gaspar-nadia-%s-" % VER

NERO, BLU, ROSSO, GRIGIO, VERDE = "#1f1f1f", "#1f5fae", "#c62828", "#8a8a8a", "#2e7d32"
VETRO = "#4a90c2"
FONT = "Helvetica, Arial, sans-serif"

# ---------------------------------------------------------------------------------------------
# DATI (metri)
# ---------------------------------------------------------------------------------------------
L = 18.00
TP = 0.27            # muri di cinta
H_CINTA = 3.50
H_MURETTO = 2.00
H_INT = 2.80         # altezza interna delle stanze basse e sotto il loft
SOL = 0.20           # solaio del loft
Z_LOFT = H_INT + SOL             # 3,00 pavimento del loft
H_BASSO = 3.50                   # muro pieno del blocco basso (bagno, cucina, camera 1), alto come il recinto
# terrazzo sul blocco basso: pavimento a +3,00 (come lo studio), muro pieno fino a +3,50 e vetro fino a +4,00
Z_TERR = 3.00
H_PAR_TERR = 4.00
TERRAZZO = (0.27, 5.38, 9.98, 7.18)   # netto: dal recinto est al muro della cucina, dal muro sud al muro dello studio
Z_SOFF = 6.00                    # soffitto di soggiorno e loft
Z_TETTO = 6.20                   # tetto piano di soggiorno e loft
H_PARAP = 1.00                   # parapetti in vetro
H_PORTA = 2.10                   # porte interne
H_AP = 2.00                      # vetrate, portafinestre, porta d'ingresso, cancello

# linee della pianta (x)
X_ARM = (0.27, 0.91)       # armadi (0,62 + ante 0,02)
X_CAM = (0.91, 4.51)       # camere 1 e 2: 3,60
X_T1 = (4.51, 4.63)        # tramezzo camere | bagno e disimpegno
X_DIS = (4.63, 5.56)       # disimpegno e wc: 0,93
X_M27 = (5.56, 5.83)       # muro 0,27 sotto il bordo del loft
X_SOG = (5.83, 15.53)      # soggiorno: 9,70
X_EST = (15.53, 15.83)     # muro ovest
X_BAG = (4.63, 6.88)       # bagno 2,25
X_T2 = (6.88, 7.00)
X_CUC = (7.00, 9.98)       # cucina 2,98
X_CW = (9.98, 10.28)       # muro della cucina verso il patio privato
# linee della pianta (y)
Y_SUD = (5.08, 5.38)       # muro esterno a sud del blocco basso
Y_BASSO = (5.38, 7.18)     # bagno e cucina: 1,80
Y_MS = (7.18, 7.48)        # muro sud di soggiorno e loft
Y_SOG = (7.48, 12.35)      # soggiorno e loft: 4,87
Y_MN = (12.35, 12.65)      # muro nord di soggiorno e loft (sul portico: trave)
Y_CAM1 = (5.38, 8.20)      # 2,82
Y_T3 = (8.20, 8.32)
Y_CAM2 = (8.32, 10.77)     # 2,45
Y_MP = (10.77, 11.07)      # muro tra camera 2 / wc e portico
Y_POR = (11.07, 12.65)     # portico (coperto dal loft)
Y_T4 = (7.18, 7.30)        # tramezzo bagno | disimpegno
Y_DIS = (7.30, 9.17)
Y_T5 = (9.17, 9.29)
Y_WC = (9.29, 10.77)
PIL = (4.12, 12.35, 4.39, 12.65)          # pilastro del portico (allineato al muretto M4)

# scala a U: 17 alzate, pedata 0,28, rampe larghe 0,90
N_ALZ = 17
ALZ = Z_LOFT / N_ALZ                      # 0,1765
PED = 0.28
N1 = 9                                    # alzate della prima rampa
Z_PIAN = N1 * ALZ                         # pianerottolo intermedio: +1,59
R1 = (6.93, 7.83)                         # prima rampa (si sale verso il basso della pianta)
R2 = (5.83, 6.73)                         # seconda rampa (si sale verso l'alto, lungo il loft)
Y_PIAN = (11.35, 12.35)                   # pianerottolo intermedio, contro il muro nord
Y_BB = 10.50                              # traccia della sezione B-B (come il plastico 1:50)
Y_R1 = (Y_PIAN[0] - (N1 - 1) * PED, Y_PIAN[0])          # 9,11 - 11,35
Y_R2 = (Y_PIAN[0] - (N_ALZ - N1 - 1) * PED, Y_PIAN[0])  # 9,39 - 11,35
Y_ARR = (Y_R2[0] - 1.00, Y_R2[0])                       # pianerottolo d'arrivo 8,39 - 9,39
X_TRAVE = (7.33, 7.43)                   # trave d'acciaio sotto la prima rampa

VASCA = (12.53, 2.45, 15.53, 3.65)
PASS = 0.80                               # passaggio tra la testa del muretto e la casa o il recinto
MURETTI = {"M1": (4.12, TP, 4.39, Y_SUD[0] - PASS), "M3": (8.28, TP, 8.55, Y_SUD[0] - PASS),     # dal recinto sud
           "M4": (4.12, Y_MN[1] + PASS, 4.39, L - TP),                                            # dal recinto nord
           "M2": (8.28, Y_MN[1], 8.55, L - TP - PASS)}                                            # dalla casa
# limoni come nella casa originale: fossa quadrata 0,60, chioma di raggio 1,05, alti circa 2,50
FOSSA, R_CHIOMA, H_ALBERO = 0.60, 1.05, 2.50
ALBERI = [(10.28, 3.05),     # patio privato: sul filo esterno del muro della cucina, alla quota del centro della vasca
          (10.78, 15.35),    # patio d'ingresso: sui fili esterni delle due vetrate nord, a 2,70 dalla casa (come l'originale)
          (15.28, 15.35)]
PASSAGGI = [(4.12, Y_SUD[0] - PASS, 4.39, Y_SUD[0]), (8.28, Y_SUD[0] - PASS, 8.55, Y_SUD[0]),
            (4.12, Y_MN[1], 4.39, Y_MN[1] + PASS), (8.28, L - TP - PASS, 8.55, L - TP)]

# sagoma della casa (pieno a terra: casa con i muri + portico coperto)
SAGOMA = [(0, Y_SUD[0]), (X_CW[1], Y_SUD[0]), (X_CW[1], Y_MS[0]), (X_EST[1], Y_MS[0]),
          (X_EST[1], Y_MN[1]), (0, Y_MN[1])]

# ambienti: nome, rettangolo, etichetta, posizione del testo
def r(x, y):
    return (x[0], y[0], x[1], y[1])


AMB = [
    ("Soggiorno e pranzo", r(X_SOG, Y_SOG)),
    ("Camera 1", r(X_CAM, Y_CAM1)),
    ("Camera 2", r(X_CAM, Y_CAM2)),
    ("Armadio 1", r(X_ARM, Y_CAM1)),
    ("Armadio 2", r(X_ARM, Y_CAM2)),
    ("Bagno", r(X_BAG, Y_BASSO)),
    ("Cucina", r(X_CUC, Y_BASSO)),
    ("Wc", r(X_DIS, Y_WC)),
    ("Disimpegno", r(X_DIS, Y_DIS)),
]
LOFT = (TP, Y_SOG[0], 5.82, Y_SOG[1])     # studio netto (il parapetto in vetro sta a 5,82-5,83)
PORTICO = (TP, Y_POR[0], X_M27[0], Y_POR[1])

# aperture: (muro, a, b, z1, z2, tipo, nome) - muro: ("x", y1, y2) per muri orizzontali in pianta
# (l'apertura va da x=a a x=b) oppure ("y", x1, x2) per muri verticali (da y=a a y=b)
AP = [
    (("x",) + Y_SUD, 2.11, 3.31, 0, H_AP, "pf", "camera 1 → patio: portafinestra 1,20 × 2,00 (due ante)"),
    (("x",) + Y_SUD, 5.25, 6.25, 1.60, 2.20, "fa", "bagno → stenditoio: finestra alta 1,00 × 0,60, davanzale 1,60"),
    (("x",) + Y_SUD, 7.24, 8.04, 0, H_AP, "pfc", "cucina → stenditoio: portafinestra 0,80 × 2,00"),
    (("x",) + Y_SUD, 8.77, 9.77, 1.00, 2.20, "f", "cucina → patio privato: finestra 1,00 × 1,20, davanzale 1,00"),
    (("x",) + Y_MS, 7.49, 9.49, 0, 2.40, "varco", "cucina ↔ pranzo: apertura senza porta 2,00 × 2,40"),
    (("x",) + Y_MS, 10.78, 12.78, 0, H_AP, "v", "soggiorno → patio privato: vetrata fissa 2,00 × 2,00"),
    (("x",) + Y_MS, 13.28, 15.28, 0, H_AP, "vs", "soggiorno → patio privato: vetrata scorrevole (portafinestra) 2,00 × 2,00"),
    (("x",) + Y_MN, 8.78, 9.78, 0, H_AP, "ing", "porta d'ingresso della casa 1,00 × 2,00"),
    (("x",) + Y_MN, 10.78, 12.78, 0, H_AP, "v", "soggiorno → ingresso: vetrata fissa 2,00 × 2,00"),
    (("x",) + Y_MN, 13.28, 15.28, 0, H_AP, "v", "soggiorno → ingresso: vetrata fissa 2,00 × 2,00"),
    (("y",) + X_EST, 8.915, 10.915, 0, H_AP, "v", "soggiorno → ovest: vetrata fissa 2,00 × 2,00"),
    (("x",) + Y_MP, 2.11, 3.31, 0, H_AP, "pf2", "camera 2 → portico: portafinestra 1,20 × 2,00 (due ante)"),
    (("x",) + Y_MP, 4.80, 5.40, 1.60, 2.20, "fa", "wc → portico: finestra alta 0,60 × 0,60, davanzale 1,60"),
    (("y",) + X_T1, 7.35, 8.15, 0, H_PORTA, "p", "porta camera 1 0,80 × 2,10"),
    (("y",) + X_T1, 8.37, 9.17, 0, H_PORTA, "p", "porta camera 2 0,80 × 2,10"),
    (("x",) + Y_T4, 4.695, 5.495, 0, H_PORTA, "p", "porta bagno 0,80 × 2,10"),
    (("x",) + Y_T5, 4.695, 5.495, 0, H_PORTA, "p", "porta wc 0,80 × 2,10"),
    (("y",) + X_M27, 7.48, 8.30, 0, H_INT, "varco", "passaggio disimpegno → soggiorno 0,82, alto 2,80 (sotto il loft)"),
    # studio
    (("x",) + Y_MS, 1.78, 3.78, 3.00, 5.40, "pft", "studio → terrazzo: portafinestra 2,00 × 2,40 (due ante), da +3,00"),
    (("x",) + Y_MN, 1.78, 3.78, 4.00, 5.50, "f", "studio → nord: finestra 2,00 × 1,50, davanzale +4,00"),
    # recinto
    (("x", L - TP, L), 4.94, 7.74, 0, H_AP, "canc", "cancello del garage 2,80 (due ante)"),
    (("x", L - TP, L), 14.20, 15.20, 0, H_AP, "ped", "porta pedonale d'ingresso 1,00"),
]


def num(v, dec=2):
    return ("%.*f" % (dec, v)).replace(".", ",")


def area_poly(p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / 2


def ra(t):
    return (t[2] - t[0]) * (t[3] - t[1])


def conti():
    pieno = area_poly(SAGOMA)
    vuoto = L * L - pieno
    patii = {
        "Patio della camera 1": (TP, TP, 4.12, Y_SUD[0]),
        "Stenditoio": (4.39, TP, 8.28, Y_SUD[0]),
        "Patio privato (con la vasca)": None,
        "Striscia a ovest": (X_EST[1], Y_MS[0], L - TP, Y_MN[1]),
        "Patio della camera 2": (TP, Y_MN[1], 4.12, L - TP),
        "Garage (a cielo aperto)": (4.39, Y_MN[1], 8.28, L - TP),
        "Ingresso": (8.55, Y_MN[1], L - TP, L - TP),
    }
    ap = {k: ra(v) for k, v in patii.items() if v}
    ap["Patio privato (con la vasca)"] = (L - TP - 8.55) * (Y_SUD[0] - TP) + (L - TP - X_CW[1]) * (Y_MS[0] - Y_SUD[0])
    muretti = sum(ra(m) for m in MURETTI.values())
    cinta = L * L - (L - 2 * TP) ** 2
    cinta_nel_pieno = TP * (Y_MN[1] - Y_SUD[0])
    passaggi = sum(ra(q) for q in PASSAGGI)
    somma = sum(ap.values()) + passaggi + muretti + cinta - cinta_nel_pieno
    return dict(pieno=pieno, vuoto=vuoto, patii=ap, muretti=muretti, cinta=cinta, cinta_pieno=cinta_nel_pieno,
                somma=somma, passaggi=passaggi, studio=ra(LOFT), portico=ra(PORTICO))


# ---------------------------------------------------------------------------------------------
# SVG di base (come composizione-gaspar.py)
# ---------------------------------------------------------------------------------------------
class SVG:
    def __init__(self, W, H):
        self.W, self.H, self.el = W, H, []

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
        with open(path, "w") as f:
            f.write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %.2f %.2f" width="%s" height="%s">\n'
                    % (self.W, self.H, w_attr or "%.0f" % self.W, h_attr or "%.0f" % self.H))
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

    def fs(self, m):
        return m * self.k

    def rect(self, x1, y1, x2, y2, **kw):
        if "sw" in kw:
            kw["sw"] = kw["sw"] * self.k
        self.s.rect(self.X(min(x1, x2)), self.Y(min(y1, y2)), abs(x2 - x1) * self.k, abs(y2 - y1) * self.k, **kw)

    def line(self, x1, y1, x2, y2, col=NERO, w=0.015, dash=None):
        dd = " ".join("%.2f" % (d * self.k) for d in dash) if dash else None
        self.s.line(self.X(x1), self.Y(y1), self.X(x2), self.Y(y2), col=col, w=w * self.k, dash=dd)

    def poly(self, pts, **kw):
        if "sw" in kw:
            kw["sw"] = kw["sw"] * self.k
        self.s.poly([(self.X(a), self.Y(b)) for a, b in pts], **kw)

    def text(self, x, y, s, size_m, **kw):
        self.s.text(self.X(x), self.Y(y), s, self.fs(size_m), **kw)

    def quota(self, a, b, pos, lab, col=NERO, vert=False, size=0.2, tick=0.10, ext=None, side=-1, lab_off=0.0):
        """Quota da a a b, orizzontale a y=pos (vert=False) o verticale a x=pos. side=-1 testo sopra/a sinistra."""
        lw = 0.012
        if not vert:
            self.line(a, pos, b, pos, col=col, w=lw)
            for t in (a, b):
                self.line(t - tick / 2, pos + tick / 2, t + tick / 2, pos - tick / 2, col=col, w=lw * 2)
                if ext is not None:
                    self.line(t, ext[0], t, ext[1], col=col, w=lw * 0.7)
            off = -0.06 if side < 0 else size + 0.04
            self.text((a + b) / 2 + lab_off, pos + off, lab, size, col=col, halo=True)
        else:
            self.line(pos, a, pos, b, col=col, w=lw)
            for t in (a, b):
                self.line(pos - tick / 2, t + tick / 2, pos + tick / 2, t - tick / 2, col=col, w=lw * 2)
                if ext is not None:
                    self.line(ext[0], t, ext[1], t, col=col, w=lw * 0.7)
            xx = pos - 0.06 if side < 0 else pos + 0.06 + size * 0.8
            self.s.text(self.X(xx), self.Y((a + b) / 2 + lab_off), lab, self.fs(size), col=col, rot=-90, halo=True)

    def catena(self, punti, labels, pos, vert=False, size=0.2, ext=None, side=-1, offs=None, col=NERO):
        for i in range(len(punti) - 1):
            if labels[i] is None:
                continue
            self.quota(punti[i], punti[i + 1], pos, labels[i], vert=vert, size=size, ext=ext, side=side,
                       lab_off=offs[i] if offs else 0.0, col=col)

    def livello(self, x, y, s, size=0.18, col=NERO):
        """Quota di livello: triangolo con la punta in (x, y)."""
        self.poly([(x, y), (x - 0.12, y - 0.18), (x + 0.12, y - 0.18)], fill=col)
        self.text(x + 0.18, y - 0.03, s, size, col=col, anchor="start", halo=True)

    def livello_sotto(self, x, y, s, size=0.18, col=NERO):
        """Quota di livello sotto una linea (soffitto): triangolo con la punta in su in (x, y)."""
        self.poly([(x, y), (x - 0.12, y + 0.18), (x + 0.12, y + 0.18)], fill=col)
        self.text(x + 0.18, y + 0.18, s, size, col=col, anchor="start", halo=True)

    def arco(self, cx, cy, w, ax, ay, bx, by, col=NERO, lw=0.01):
        """Arco di porta: centro (cx, cy), da anta aperta (ax, ay) a porta chiusa (bx, by)."""
        p1 = (self.X(cx + ax * w), self.Y(cy + ay * w))
        p2 = (self.X(cx + bx * w), self.Y(cy + by * w))
        sweep = 1 if ax * by - ay * bx > 0 else 0
        self.s.add('<path d="M %.2f %.2f A %.2f %.2f 0 0 %d %.2f %.2f" fill="none" stroke="%s" stroke-width="%.3f"/>'
                   % (p1[0], p1[1], w * self.k, w * self.k, sweep, p2[0], p2[1], col, lw * self.k))


def porta(f, cx, cy, w, verso, col=NERO):
    """Porta: cerniera in (cx, cy), anta lunga w; verso = (dx, dy) anta aperta e (dx, dy) porta chiusa."""
    ax, ay, bx, by = verso
    f.line(cx, cy, cx + ax * w, cy + ay * w, col=col, w=0.025)
    f.arco(cx, cy, w, ax, ay, bx, by, col=col)


def nord(S, x, y, r, col=NERO):
    """Freccia del nord che punta in BASSO."""
    S.add('<circle cx="%.2f" cy="%.2f" r="%.2f" fill="none" stroke="%s" stroke-width="%.2f"/>' % (x, y, r, col, r * 0.06))
    S.poly([(x, y + r * 0.95), (x - r * 0.35, y - r * 0.5), (x, y - r * 0.25), (x + r * 0.35, y - r * 0.5)], fill=col)
    S.text(x, y + r * 1.75, "N", r * 0.8, col=col, weight="bold")


# ---------------------------------------------------------------------------------------------
# PIANTE
# ---------------------------------------------------------------------------------------------
NERO_MURO = "#2b2b2b"
GRIGIO_MURETTO = "#6d6d6d"


def muri_terra():
    """Rettangoli dei muri tagliati a 1,20 dal pavimento: (x1, y1, x2, y2, tipo)."""
    M = []
    # recinto
    M += [(0, 0, L, TP, "cinta"), (L - TP, TP, L, L - TP, "cinta"), (0, L - TP, L, L, "cinta"), (0, TP, TP, L - TP, "cinta")]
    # casa
    M += [(TP, Y_SUD[0], X_CW[1], Y_SUD[1], "muro"),                 # muro sud del blocco basso
          (X_CW[0], Y_SUD[0], X_CW[1], Y_MS[0], "muro"),             # muro della cucina sul patio privato
          (X_M27[0], Y_MS[0], X_EST[1], Y_MS[1], "muro"),            # muro sud del soggiorno
          (X_EST[0], Y_MS[0], X_EST[1], Y_MN[1], "muro"),            # muro ovest
          (X_M27[0], Y_MN[0], X_EST[1], Y_MN[1], "muro"),            # muro nord del soggiorno
          (X_M27[0], Y_MS[1], X_M27[1], Y_MN[0], "muro"),            # muro 0,27 sotto il bordo del loft
          (TP, Y_MP[0], X_M27[0], Y_MP[1], "muro"),                  # muro camera 2 / wc - portico
          (X_T1[0], Y_SUD[1], X_T1[1], Y_MP[0], "tram"),             # tramezzo camere | bagno, disimpegno, wc
          (X_T2[0], Y_BASSO[0], X_T2[1], Y_BASSO[1], "tram"),        # bagno | cucina
          (X_ARM[0], Y_T3[0], X_CAM[1], Y_T3[1], "tram"),            # camera 1 | camera 2
          (X_DIS[0], Y_T4[0], X_DIS[1], Y_T4[1], "tram"),            # bagno | disimpegno
          (X_DIS[0], Y_T5[0], X_DIS[1], Y_T5[1], "tram"),            # disimpegno | wc
          PIL + ("pil",)]
    for m in MURETTI.values():
        M.append(m + ("muretto",))
    return M


def buchi(Mlist, livello=1.2, quali=None):
    """Aperture tagliate dal piano di taglio: lista di rettangoli in pianta."""
    out = []
    for ap in AP:
        w, a, b, z1, z2, tipo, nome = ap
        if not (z1 < livello < z2):
            if not (tipo in ("fa", "f") and z1 >= 1.0 and z2 < 3.0 and livello < 3.0):
                continue
        if livello > 3 and z2 < 3.0:
            continue
        if w[0] == "x":
            out.append((a, w[1], b, w[2], ap))
        else:
            out.append((w[1], a, w[2], b, ap))
    return out


def disegna_aperture(f, livello):
    for (x1, y1, x2, y2, ap) in buchi(None, livello):
        w, a, b, z1, z2, tipo, nome = ap
        f.rect(x1, y1, x2, y2, fill="white")
        oriz = w[0] == "x"
        # stipiti
        if oriz:
            f.line(x1, y1, x1, y2, w=0.012)
            f.line(x2, y1, x2, y2, w=0.012)
        else:
            f.line(x1, y1, x2, y1, w=0.012)
            f.line(x1, y2, x2, y2, w=0.012)
        mid = ((y1 + y2) / 2) if oriz else ((x1 + x2) / 2)
        if tipo in ("v", "f", "fa"):
            dash = (0.08, 0.05) if (tipo == "fa" or (z1 > livello)) else None
            for d in (-0.03, 0.03):
                if oriz:
                    f.line(x1, mid + d, x2, mid + d, col=VETRO, w=0.02, dash=dash)
                else:
                    f.line(mid + d, y1, mid + d, y2, col=VETRO, w=0.02, dash=dash)
            if tipo == "f" and livello < 3:   # davanzale
                pass
        elif tipo == "vs":
            f.line(x1, mid - 0.04, (x1 + x2) / 2 + 0.05, mid - 0.04, col=VETRO, w=0.025)
            f.line((x1 + x2) / 2 - 0.05, mid + 0.04, x2, mid + 0.04, col=VETRO, w=0.025)
            f.line(x1 + 0.3, mid - 0.18, x1 + 0.9, mid - 0.18, col=VETRO, w=0.012)
            f.poly([(x1 + 0.9, mid - 0.18), (x1 + 0.8, mid - 0.23), (x1 + 0.8, mid - 0.13)], fill=VETRO)


def disegna_scala_terra(f, size):
    """Scala in pianta del piano terra: taglio a 1,20; sopra il taglio tratteggiato."""
    dash = (0.08, 0.05)
    x1, x2 = R1
    # prima rampa: alzate 1..9 (linee) - fino alla 6a sotto il taglio
    taglio_y = Y_R1[0] + 6 * PED + 0.10            # tra la 7a e l'8a linea
    f.rect(x1, Y_R1[0], x2, Y_R1[1], fill="#f4f4f4")
    for i in range(N1):
        y = Y_R1[0] + i * PED
        f.line(x1, y, x2, y, w=0.014, dash=None if y < taglio_y else dash)
    f.line(x1, Y_R1[0], x1, taglio_y + 0.1, w=0.014)
    f.line(x2, Y_R1[0], x2, taglio_y - 0.1, w=0.014)
    f.line(x1, taglio_y + 0.1, x1, Y_R1[1], w=0.014, dash=dash)
    f.line(x2, taglio_y - 0.1, x2, Y_R1[1], w=0.014, dash=dash)
    # linea di taglio (a zig-zag)
    f.poly([(x1 - 0.05, taglio_y + 0.12), (7.30, taglio_y + 0.02), (7.42, taglio_y + 0.12), (7.36, taglio_y - 0.04),
            (x2 + 0.05, taglio_y - 0.12)], col=NERO, sw=0.014, fill="none")
    # parte sopra il taglio: pianerottolo intermedio, seconda rampa, pianerottolo d'arrivo
    f.rect(R2[0], Y_PIAN[0], R1[1], Y_PIAN[1], col=NERO, sw=0.012, extra='stroke-dasharray="%.1f %.1f"' % (0.08 * f.k, 0.05 * f.k))
    for i in range(N_ALZ - N1):
        y = Y_PIAN[0] - i * PED
        f.line(R2[0], y, R2[1], y, w=0.012, dash=dash)
    f.line(R2[1], Y_ARR[0], R2[1], Y_PIAN[0], w=0.012, dash=dash)
    f.line(R2[0], Y_ARR[0], R2[1], Y_ARR[0], w=0.012, dash=dash)
    # numeri delle alzate
    for n in range(1, N1 + 1):
        y = Y_R1[0] + (n - 1) * PED
        f.text(x2 - 0.13, y + 0.2, str(n), size * 0.62, col=GRIGIO if y > taglio_y else NERO)
    for n in range(N1 + 1, N_ALZ + 1):
        y = Y_PIAN[0] - (n - N1 - 1) * PED
        f.text(R2[0] + 0.13, y - 0.07, str(n), size * 0.62, col=GRIGIO)
    # freccia «sale»
    xm = 7.30
    f.s.add('<circle cx="%.2f" cy="%.2f" r="%.2f" fill="%s"/>' % (f.X(xm), f.Y(Y_R1[0] + 0.12), 0.05 * f.k, NERO))
    f.line(xm, Y_R1[0] + 0.12, xm, taglio_y - 0.05, w=0.018)
    f.poly([(xm, taglio_y + 0.02), (xm - 0.07, taglio_y - 0.13), (xm + 0.07, taglio_y - 0.13)], fill=NERO)
    f.text(xm - 0.2, Y_R1[0] + 0.95, "SALE", size * 0.7, weight="bold", rot=-90, halo=True)
    # parapetti in vetro (lato soggiorno e in mezzo)
    f.line(x2 + 0.02, Y_R1[0], x2 + 0.02, Y_PIAN[0], col=VETRO, w=0.03)
    f.line(R2[1] + 0.1, Y_R1[0], R2[1] + 0.1, Y_PIAN[0], col=VETRO, w=0.03, dash=dash)


def disegna_pianta(f, stampa=False):
    k = f.k
    sz = 0.2 if not stampa else 0.19
    # pieno a terra: leggera campitura della sagoma della casa (portico compreso)
    f.poly(SAGOMA, fill="#f3efe6")
    # vasca
    vx1, vy1, vx2, vy2 = VASCA
    f.rect(vx1, vy1, vx2, vy2, fill="#d6ebf7", col=BLU, sw=0.02)
    f.text((vx1 + vx2) / 2, (vy1 + vy2) / 2 + 0.07, "vasca 3,00 × 1,20", sz * 0.9, col=BLU, italic=True)
    # armadi
    for nome, (a, b, c, d) in AMB:
        if nome.startswith("Armadio"):
            f.rect(a, b, c - 0.02, d, fill="#eeeeee", col=NERO, sw=0.01)
            f.line(a, b, c - 0.02, d, col=GRIGIO, w=0.008)
            f.line(a, d, c - 0.02, b, col=GRIGIO, w=0.008)
            f.line(c - 0.01, b + 0.05, c - 0.01, d - 0.05, col=NERO, w=0.02)      # ante scorrevoli
    # muri
    for (x1, y1, x2, y2, tipo) in muri_terra():
        col = GRIGIO_MURETTO if tipo == "muretto" else NERO_MURO
        f.rect(x1, y1, x2, y2, fill=col, col=col, sw=0.004)
    disegna_aperture(f, 1.2)
    # varco in cucina: architrave sopra (linea tratteggiata)
    # porte
    porta(f, 2.11, Y_SUD[1], 0.60, (0, 1, 1, 0))
    porta(f, 3.31, Y_SUD[1], 0.60, (0, 1, -1, 0))
    porta(f, 7.24, Y_SUD[1], 0.80, (0, 1, 1, 0))
    porta(f, X_T1[0], 8.15, 0.80, (-1, 0, 0, -1))         # camera 1
    porta(f, X_T1[0], 8.37, 0.80, (-1, 0, 0, 1))          # camera 2
    porta(f, 4.695, Y_T4[0], 0.80, (0, -1, 1, 0))         # bagno (si apre nel bagno)
    porta(f, 4.695, Y_T5[1], 0.80, (0, 1, 1, 0))          # wc
    porta(f, 2.11, Y_MP[0], 0.60, (0, -1, 1, 0))          # camera 2 -> portico
    porta(f, 3.31, Y_MP[0], 0.60, (0, -1, -1, 0))
    porta(f, 8.78, Y_MN[0], 1.00, (0, -1, 1, 0))          # ingresso della casa
    porta(f, 15.20, L - TP, 1.00, (0, -1, -1, 0))         # porta pedonale
    porta(f, 4.94, L - TP, 1.40, (0, -1, 1, 0))           # cancello a due ante
    porta(f, 7.74, L - TP, 1.40, (0, -1, -1, 0))
    # varco cucina e passaggio: linea dell'architrave (sopra il taglio)
    f.line(7.49, (Y_MS[0] + Y_MS[1]) / 2, 9.49, (Y_MS[0] + Y_MS[1]) / 2, w=0.012, dash=(0.08, 0.05))
    f.line((X_M27[0] + X_M27[1]) / 2, 7.48, (X_M27[0] + X_M27[1]) / 2, 8.30, w=0.012, dash=(0.08, 0.05))
    # scala
    disegna_scala_terra(f, sz)
    # limoni
    for (cx, cy) in ALBERI:
        f.rect(cx - FOSSA / 2, cy - FOSSA / 2, cx + FOSSA / 2, cy + FOSSA / 2, fill="#efe6d6", col=BLU, sw=0.015)
        f.s.add('<circle cx="%.2f" cy="%.2f" r="%.2f" fill="none" stroke="%s" stroke-width="%.3f" stroke-dasharray="%.2f %.2f"/>'
                % (f.X(cx), f.Y(cy), R_CHIOMA * k, VERDE, 0.014 * k, 0.06 * k, 0.05 * k))
        f.s.add('<circle cx="%.2f" cy="%.2f" r="%.2f" fill="%s"/>' % (f.X(cx), f.Y(cy), 0.06 * k, VERDE))
        f.text(cx, cy - R_CHIOMA - 0.08, "limone", sz * 0.8, col=VERDE, italic=True, halo=True)
    # quote dei limoni
    a1 = ALBERI[0]
    f.quota(8.55, a1[0], 1.6, "1,73", size=sz * 0.8, ext=(1.7, Y_SUD[0]))
    f.catena([TP, a1[1], Y_SUD[0]], ["2,78", "2,03"], 11.65, vert=True, size=sz * 0.8, side=1, ext=(a1[0], 11.75))
    f.text(a1[0], a1[1] + 0.6, "sul filo della cucina", sz * 0.62, col=VERDE, halo=True)
    a2, a3 = ALBERI[1], ALBERI[2]
    f.catena([8.55, a2[0], a3[0], L - TP], ["2,23", "4,50", "2,45"], 17.05, size=sz * 0.8, ext=(a2[1], 17.15))
    f.catena([Y_MN[1], a2[1], L - TP], ["2,70", "2,38"], 17.0, vert=True, size=sz * 0.8, side=1, ext=(a3[0], 17.1))
    # bordo del loft sopra (tratteggio) e trave del portico
    f.line(TP, Y_MN[0], X_M27[0], Y_MN[0], w=0.012, dash=(0.15, 0.06))
    f.line(TP, Y_MN[1], X_M27[0], Y_MN[1], w=0.012, dash=(0.15, 0.06))
    f.text(1.6, Y_MN[0] + 0.21, "trave del loft sopra (+2,80)", sz * 0.62, col="#555", halo=True)
    # tracce delle sezioni A-A (x = 6,30, si guarda verso est = sinistra) e B-B (y = 10,00, si guarda verso sud = in alto)
    if True:
        dd = (0.5, 0.12, 0.06, 0.12)
        f.line(6.30, -0.6, 6.30, -0.15, col=ROSSO, w=0.045)
        f.line(6.30, L + 0.15, 6.30, L + 0.6, col=ROSSO, w=0.045)
        f.line(6.30, -0.15, 6.30, L + 0.15, col=ROSSO, w=0.01, dash=dd)
        for yy in (-0.38, L + 0.38):
            f.line(6.30, yy, 5.90, yy, col=ROSSO, w=0.03)
            f.poly([(5.80, yy), (5.95, yy - 0.08), (5.95, yy + 0.08)], fill=ROSSO)
            f.text(6.50, yy + 0.1, "A", 0.28, col=ROSSO, weight="bold", anchor="start")
        yb = Y_BB
        f.line(-0.6, yb, -0.15, yb, col=ROSSO, w=0.045)
        f.line(L + 0.15, yb, L + (0.45 if stampa else 0.6), yb, col=ROSSO, w=0.045)
        f.line(-0.15, yb, L + 0.15, yb, col=ROSSO, w=0.01, dash=dd)
        for xx in (-0.38, L + (0.3 if stampa else 0.38)):
            f.line(xx, yb, xx, yb - 0.4, col=ROSSO, w=0.03)
            f.poly([(xx, yb - 0.5), (xx - 0.08, yb - 0.35), (xx + 0.08, yb - 0.35)], fill=ROSSO)
            f.text(xx, yb + 0.42, "B", 0.28, col=ROSSO, weight="bold")

    # ---- nomi degli ambienti
    def stanza(x, y, nome, dim, area, s=0.2, col=NERO):
        f.text(x, y - s * 1.05, nome.upper(), s, col=col, weight="bold", halo=True)
        f.text(x, y + 0.02, dim, s * 0.9, col=col, halo=True)
        if area:
            f.text(x, y + s * 1.05, area, s * 0.9, col=col, halo=True)
    stanza(11.6, 10.0, "Soggiorno e pranzo", "9,70 × 4,87 = 47,24 m²", "doppia altezza, soffitto +6,00", s=0.24)
    stanza(2.71, 6.55, "Camera 1", "3,60 × 2,82", "10,15 m²")
    stanza(2.71, 9.8, "Camera 2", "3,60 × 2,45", "8,82 m²")
    stanza(5.75, 6.25, "Bagno", "2,25 × 1,80", "4,05 m²", s=0.18)
    stanza(8.49, 6.25, "Cucina", "2,98 × 1,80", "5,36 m²", s=0.18)
    f.text(5.095, 10.3, "WC", 0.17, weight="bold", halo=True)
    f.text(5.095, 10.48, "0,93×1,48", 0.12, halo=True)
    f.text(5.095, 10.64, "1,38 m²", 0.12, halo=True)
    f.text(5.12, 8.45, "DISIMP.", 0.14, weight="bold", halo=True, rot=-90)
    f.text(5.33, 8.45, "0,93×1,87 = 1,74 m²", 0.11, halo=True, rot=-90)
    f.text(0.57, 7.0, "armadio 0,64×2,82", 0.12, rot=-90, halo=True)
    f.text(0.57, 9.55, "armadio 0,64×2,45", 0.12, rot=-90, halo=True)
    stanza(2.4, 12.1, "Portico (coperto)", "5,29 × 1,58 = 8,36 m²", "sotto lo studio, h 2,80", s=0.155)
    f.text(6.78, 12.15, "scala", sz * 0.75, col="#555", halo=True)
    f.text(7.98, 8.72, "17 alzate da 17,6 · pedata 28", 0.11, col="#555", halo=True, anchor="start")
    f.text(5.42, 7.0, "", 0.1)
    # patii
    stanza(2.2, 2.4, "Patio camera 1", "3,85 × 4,81", "18,52 m²", s=0.2)
    stanza(6.33, 2.4, "Stenditoio", "3,89 × 4,81", "18,71 m²", s=0.2)
    stanza(12.6, 1.35, "Patio privato (sud)", "59,80 m²", None, s=0.24)
    stanza(16.78, 9.2, "", "", None, s=0.1)
    f.text(16.65, 9.9, "STRISCIA LIBERA", 0.17, weight="bold", rot=-90, halo=True)
    f.text(16.95, 9.9, "1,90 × 5,47 = 10,39 m²", 0.15, rot=-90, halo=True)
    f.text(17.22, 9.9, "da decidere", 0.15, rot=-90, col=ROSSO, halo=True)
    stanza(2.2, 15.6, "Patio camera 2", "3,85 × 5,08", "19,56 m²", s=0.2)
    stanza(6.33, 15.9, "Garage", "a cielo aperto", "3,89 × 5,08 = 19,76 m²", s=0.2)
    stanza(13.03, 14.6, "Patio d'ingresso", "9,18 × 5,08", "46,63 m²", s=0.22)
    # muretti
    for nome, (a, b, c, d) in MURETTI.items():
        f.text((a + c) / 2 + 0.06, (b + d) / 2, "%s muretto %s × 0,27 h 2,00" % (nome, num(d - b)), 0.13, rot=-90, col="white")
    for (a, b, c, d) in PASSAGGI:
        if b == Y_MN[1]:      # M4: la scritta va nel patio, accanto
            f.text(3.95, b + 0.5, "passaggio 0,80 →", 0.12, col=ROSSO, halo=True, anchor="end")
        else:
            f.text((a + c) / 2 + 0.05, (b + d) / 2, "pass. 0,80", 0.11, rot=-90, col=ROSSO, halo=True)
    # lunghezze dei muretti (nei patii)
    f.quota(TP, MURETTI["M1"][3], 3.9, "muretto 4,01", vert=True, size=0.15)
    f.quota(TP, MURETTI["M3"][3], 8.0, "muretto 4,01", vert=True, size=0.15)
    f.quota(MURETTI["M4"][1], L - TP, 3.9, "muretto " + num(L - TP - MURETTI["M4"][1]), vert=True, size=0.15)
    f.quota(Y_MN[1], MURETTI["M2"][3], 8.0, "muretto " + num(MURETTI["M2"][3] - Y_MN[1]), vert=True, size=0.15)
    f.text(4.255, 12.12, "pilastro", 0.11, col="#555", halo=True)
    f.text(4.255, 12.28, "0,27×0,30", 0.10, col="#555", halo=True)
    # quote di livello
    f.livello(10.0, 8.6, "±0,00")
    f.livello(13.4, 4.4, "±0,00 terreno")
    f.livello(2.71, 7.55, "±0,00")
    f.livello(12.6, 16.6, "±0,00")
    f.livello(6.70, 11.75, "+%s" % num(Z_PIAN), size=0.14)

    # ---- QUOTE ESTERNE
    # in alto: recinto e muretti
    xs = [0, TP, 4.12, 4.39, 8.28, 8.55, L - TP, L]
    f.catena(xs, ["0,27", "3,85", "0,27", "3,89", "0,27", "9,18", "0,27"], -0.6, size=sz, ext=(-0.7, -0.1),
             offs=[-0.12, 0, 0, 0, 0, 0, 0.12])
    # in alto: la casa (facciata sud)
    xs = [0, TP, X_ARM[1], X_CAM[1], X_T1[1], X_BAG[1], X_T2[1], X_CUC[1], X_CW[1], X_EST[0], X_EST[1], L]
    labs = ["0,27", "0,64", "3,60", "0,12", "2,25", "0,12", "2,98", "0,30", "5,25", "0,30", "2,17"]
    f.catena(xs, labs, -1.15, size=sz * 0.92, offs=[-0.15, 0, 0, 0, 0, 0, 0, 0, 0, 0.05, 0.05])
    f.quota(0, L, -1.7, "18,00", size=sz * 1.1, ext=(-1.8, -1.25))
    # a sinistra
    ys = [0, TP, Y_SUD[0] - PASS, Y_SUD[0], Y_SUD[1], Y_CAM1[1], Y_T3[1], Y_CAM2[1], Y_MP[1], Y_MN[1], Y_MN[1] + PASS,
          L - TP - PASS, L - TP, L]
    labs = ["0,27", "4,01", "0,80", "0,30", "2,82", "0,12", "2,45", "0,30", "1,58", "0,80", "3,48", "0,80", "0,27"]
    f.catena(ys, labs, -0.6, vert=True, size=sz, ext=(-0.7, -0.1),
             offs=[-0.12, 0, 0, -0.06, 0, 0.03, 0, -0.05, 0, 0, 0, 0, 0.12])
    ys = [0, Y_SUD[0], Y_MS[0], Y_MS[1], Y_SOG[1], Y_MN[1], L]
    f.catena(ys, ["5,08", "2,10", "0,30", "4,87", "0,30", "5,35"], -1.15, vert=True, size=sz * 0.92,
             offs=[0, 0, -0.06, 0, 0.06, 0])
    if not stampa:
        f.quota(0, L, -1.7, "18,00", vert=True, size=sz * 1.1, ext=(-1.8, -1.25))
    # a destra
    if not stampa:
        ys = [0, TP, Y_MS[0], Y_MS[1], Y_SOG[1], Y_MN[1], L - TP, L]
        f.catena(ys, ["0,27", "6,91", "0,30", "4,87", "0,30", "5,08", "0,27"], L + 0.6, vert=True, size=sz,
                 ext=(L + 0.1, L + 0.7), side=1, offs=[-0.12, 0, -0.06, 0, 0.06, 0, 0.12])
    # in basso: recinto, muretti, cancello e porta pedonale
    xs = [0, TP, 4.12, 4.39, 4.94, 7.74, 8.28, 8.55, 14.20, 15.20, L - TP, L]
    labs = ["0,27", "3,85", "0,27", "0,55", "2,80 cancello", "0,54", "0,27", "5,65", "1,00", "2,53", "0,27"]
    f.catena(xs, labs, L + 0.6, size=sz, side=1, ext=(L + 0.1, L + 0.7), offs=[-0.12, 0, -0.08, 0, 0, 0, 0.08, 0, 0, 0, 0.12])
    f.text(14.7, L + 1.15, "porta pedonale", sz * 0.8)
    f.quota(0, L, L + 1.55, "18,00", size=sz * 1.1, side=1, ext=(L + 0.75, L + 1.65))
    # ---- QUOTE DELLE APERTURE (dentro il recinto)
    s2 = sz * 0.8
    # facciata sud del blocco basso (nei patii)
    f.catena([X_CAM[0], 2.11, 3.31, X_CAM[1]], ["1,20", "1,20", "1,20"], 4.75, size=s2, ext=(4.85, Y_SUD[0]))
    f.catena([X_BAG[0], 5.25, 6.25, X_BAG[1]], ["0,62", "1,00", "0,63"], 4.75, size=s2, ext=(4.85, Y_SUD[0]),
             offs=[-0.05, 0, 0.05])
    f.catena([X_CUC[0], 7.24, 8.04, 8.28], ["0,24", "0,80", "0,24"], 4.75, size=s2, ext=(4.85, Y_SUD[0]),
             offs=[-0.08, 0, 0.06])
    f.catena([8.55, 8.77, 9.77, X_CUC[1]], ["0,22", "1,00", "0,21"], 4.75, size=s2, ext=(4.85, Y_SUD[0]),
             offs=[-0.08, 0, 0.08])
    f.text(2.71, 4.42, "portafinestra h 2,00", s2 * 0.85, halo=True)
    f.text(5.75, 4.42, "finestra alta", s2 * 0.85, halo=True)
    f.text(5.75, 4.24, "dav. 1,60 h 0,60", s2 * 0.85, halo=True)
    f.text(7.64, 4.42, "portafin. h 2,00", s2 * 0.85, halo=True)
    f.text(9.27, 4.42, "fin. dav. 1,00", s2 * 0.85, halo=True)
    f.text(9.27, 4.24, "h 1,20", s2 * 0.85, halo=True)
    # facciata sud del soggiorno (nel patio privato)
    f.catena([X_CW[1], 10.78, 12.78, 13.28, 15.28, X_EST[0]], ["0,50", "2,00", "0,50", "2,00", "0,25"], 6.8,
             size=s2, ext=(6.9, Y_MS[0]), offs=[0, 0, 0, 0, 0.05])
    f.text(11.78, 6.45, "vetrata fissa", s2 * 0.85, halo=True)
    f.text(14.28, 6.45, "vetrata scorrevole", s2 * 0.85, halo=True)
    # varco cucina (nel soggiorno)
    f.catena([X_SOG[0], 7.49, 9.49], [None, "2,00", None], 7.95, size=s2, ext=(7.48, 7.85))
    f.text(8.49, 8.42, "varco cucina h 2,40", s2 * 0.85, halo=True)
    f.catena([X_CUC[0], 7.49, 9.49, X_CUC[1]], ["0,49", None, "0,49"], 7.95, size=s2 * 0.9, ext=(7.48, 7.85))
    # facciata nord del soggiorno (nel patio d'ingresso)
    xs = [X_SOG[0], 8.78, 9.78, 10.78, 12.78, 13.28, 15.28, X_EST[0]]
    f.catena(xs, ["2,95", "1,00", "1,00", "2,00", "0,50", "2,00", "0,25"], 13.15, size=s2, side=1, ext=(Y_MN[1], 13.25),
             offs=[0, 0, 0, 0, 0, 0, 0.05])
    f.text(9.28, 13.75, "porta d'ingresso", s2 * 0.85, halo=True)
    f.text(9.28, 13.93, "h 2,00", s2 * 0.85, halo=True)
    f.text(11.78, 13.75, "vetrata fissa", s2 * 0.85, halo=True)
    f.text(14.28, 13.75, "vetrata fissa", s2 * 0.85, halo=True)
    # facciata nord della parte sotto lo studio
    f.catena([TP, 4.12, 4.39, X_M27[0], X_M27[1]], ["3,85", "0,27", "1,17", "0,27"], 13.15, size=s2, side=1,
             ext=(Y_MN[1], 13.25), offs=[0, -0.05, 0, 0.06])
    # camera 2 e wc sul portico
    f.catena([X_CAM[0], 2.11, 3.31, X_CAM[1]], ["1,20", "1,20", "1,20"], 11.3, size=s2 * 0.9, side=1,
             ext=(Y_MP[1], 11.35))
    f.catena([X_DIS[0], 4.80, 5.40, X_DIS[1]], ["", "0,60", ""], 11.3, size=s2 * 0.9, side=1, ext=(Y_MP[1], 11.35))
    # muro ovest: vetrata
    f.catena([Y_SOG[0], 8.915, 10.915, Y_SOG[1]], ["1,435", "2,00", "1,435"], 16.25, vert=True, size=s2,
             ext=(X_EST[1], 16.35), side=1)
    # porte interne e passaggio
    f.catena([7.35, 8.15, Y_CAM1[1]], ["0,80", ""], 4.25, vert=True, size=0.12, ext=(4.35, 4.51))
    f.catena([Y_CAM2[0], 8.37, 9.17], ["", "0,80"], 4.25, vert=True, size=0.12, ext=(4.35, 4.51))
    f.catena([Y_SOG[0], 8.30], ["0,82"], 6.05, vert=True, size=0.12, side=1, ext=(5.83, 6.15))
    f.text(5.74, 7.62, "", 0.1)
    f.text(6.55, 7.62, "passaggio", 0.11, halo=True, anchor="start")
    f.text(6.55, 7.77, "h 2,80", 0.11, halo=True, anchor="start")
    f.text(5.1, 7.65, "p 0,80", 0.11, halo=True)
    f.text(5.1, 9.48, "p 0,80", 0.11, halo=True)
    # spessori principali (ripetuti dentro per chiarezza)
    f.text(5.695, 10.95, "0,27", 0.11, col="white", rot=-90)
    f.text(15.68, 11.6, "0,30", 0.11, col="white", rot=-90)
    f.text(13.03, 12.53, "0,30", 0.11, col="white")
    f.text(13.03, 7.36, "0,30", 0.11, col="white")
    f.text(1.6, 5.26, "0,30", 0.11, col="white")
    f.text(1.6, 10.95, "0,30", 0.11, col="white")


def fig_pianta_terra():
    k = 54
    ox, oy = 2.3 * k, 2.3 * k
    W = ox + (L + 1.6) * k
    H = oy + (L + 3.6) * k
    S = SVG(W, H)
    f = Foglio(S, ox, oy, k)
    disegna_pianta(f)
    nord(S, f.X(L + 0.95), f.Y(-1.55), 0.32 * k)
    y = f.Y(L + 2.35)
    S.text(f.X(-1.8), y, "Nuova casa Gaspar di Nadia — pianta del piano terra (taglio a 1,20 m), misure in metri. Sud in alto, nord in basso.",
           0.25 * k, anchor="start", weight="bold")
    S.text(f.X(-1.8), y + 0.42 * k, "Muri neri tagliati · grigi = muretti h 2,00 · fondo beige = pieno a terra (casa + portico, 108,18 m²) · azzurro = vetri (tratteggio = finestra alta)",
           0.2 * k, anchor="start")
    S.text(f.X(-1.8), y + 0.78 * k, "Scala: linee intere sotto il taglio, tratteggiate sopra · numeri = alzate · rosso = tracce delle sezioni A-A e B-B (la freccia dice da che parte si guarda)",
           0.2 * k, anchor="start")
    S.save(OUT + PRE + "1-pianta-piano-terra.svg")


def fig_pianta_loft():
    k = 54
    ox, oy = 2.3 * k, 1.6 * k
    W = ox + (L + 1.6) * k
    H = oy + (L + 2.6) * k
    S = SVG(W, H)
    f = Foglio(S, ox, oy, k)
    sz = 0.2
    dash = (0.08, 0.05)
    # sotto, visti dall'alto: patii, recinto e muretti (sotto il taglio: contorno grigio)
    for m in [(0, 0, L, TP), (L - TP, TP, L, L - TP), (0, L - TP, L, L), (0, TP, TP, Y_SUD[0]), (0, Y_MN[1], TP, L - TP)]:
        f.rect(*m, fill="#d9d9d9", col=GRIGIO, sw=0.01)
    for nome, m in MURETTI.items():
        f.rect(*m, fill="#ececec", col=GRIGIO, sw=0.01)
    vx1, vy1, vx2, vy2 = VASCA
    f.rect(vx1, vy1, vx2, vy2, fill="#e6f2fa", col="#7fb0d6", sw=0.015)
    f.text((vx1 + vx2) / 2, (vy1 + vy2) / 2 + 0.07, "vasca", sz * 0.9, col=BLU, italic=True)
    for (cx, cy) in ALBERI:      # limoni visti dall'alto
        f.s.add('<circle cx="%.2f" cy="%.2f" r="%.2f" fill="#dcebd3" stroke="%s" stroke-width="%.3f"/>'
                % (f.X(cx), f.Y(cy), R_CHIOMA * k, "#7fae6c", 0.012 * k))
        f.text(cx, cy + 0.07, "limone", 0.16, col=VERDE, italic=True)
    # terrazzo sul blocco basso a +3,00: pavimento a quadrotti, muri pieni fino a +3,50 (visti) e vetro fino a +4,00
    tx1, ty1, tx2, ty2 = TERRAZZO
    f.rect(tx1, ty1, tx2, ty2, fill="#f3ead6")
    xq = tx1 + 0.6
    while xq < tx2:
        f.line(xq, ty1, xq, ty2, col="#e0d3b5", w=0.006)
        xq += 0.6
    yq = ty1 + 0.6
    while yq < ty2:
        f.line(tx1, yq, tx2, yq, col="#e0d3b5", w=0.006)
        yq += 0.6
    for m in [(0, Y_SUD[0], X_CW[1], Y_SUD[1]), (X_CW[0], Y_SUD[1], X_CW[1], Y_MS[0]), (0, Y_SUD[1], TP, Y_MS[0])]:
        f.rect(*m, fill="#9a9a9a", col=NERO, sw=0.01)
    gv = dict(col=VETRO, w=0.035)
    f.line(0.02, (Y_SUD[0] + Y_SUD[1]) / 2, X_CW[1] - 0.15, (Y_SUD[0] + Y_SUD[1]) / 2, **gv)
    f.line((X_CW[0] + X_CW[1]) / 2, (Y_SUD[0] + Y_SUD[1]) / 2, (X_CW[0] + X_CW[1]) / 2, Y_MS[0], **gv)
    f.line(TP / 2, (Y_SUD[0] + Y_SUD[1]) / 2, TP / 2, Y_MS[0], **gv)
    f.text(6.4, 6.05, "TERRAZZO +3,00", 0.22, weight="bold", halo=True)
    f.text(6.4, 6.35, "9,71 × 1,80 = 17,48 m² · sopra camera 1, bagno e cucina", 0.16, halo=True)
    f.text(6.4, 6.62, "parapetto: muro pieno fino a +3,50 + vetro fino a +4,00 (h 1,00)", 0.15, col=BLU, halo=True)
    # portafinestra dello studio: due ante che si aprono verso lo studio
    f.catena([tx1, tx2], ["9,71"], 5.75, size=0.16)
    f.catena([ty1, ty2], ["1,80"], 9.6, vert=True, size=0.16, side=-1)
    # muri tagliati a +4,20
    for m in [(0, Y_MS[0], X_EST[1], Y_MS[1]), (0, Y_MN[0], X_EST[1], Y_MN[1]), (0, Y_MS[1], TP, Y_MN[0]),
              (X_EST[0], Y_MS[1], X_EST[1], Y_MN[0])]:
        f.rect(*m, fill=NERO_MURO, col=NERO_MURO, sw=0.004)
    # finestre dello studio
    disegna_aperture(f, 4.2)
    # pavimento del loft
    f.rect(*LOFT, fill="#fbf6ea")
    f.rect(R2[0], Y_ARR[0], R2[1], Y_ARR[1], fill="#fbf6ea")
    porta(f, 1.78, Y_MS[1], 1.00, (0, 1, 1, 0))
    porta(f, 3.78, Y_MS[1], 1.00, (0, 1, -1, 0))
    # vuoto sul soggiorno
    vx = (X_SOG[0], Y_SOG[0], X_SOG[1], Y_SOG[1])
    f.line(vx[0], vx[1], vx[2], vx[3], col="#9a9a9a", w=0.012, dash=(0.25, 0.12))
    f.line(vx[0], vx[3], vx[2], vx[1], col="#9a9a9a", w=0.012, dash=(0.25, 0.12))
    # scala vista dall'alto (tutta sotto il taglio)
    f.rect(R1[0], Y_R1[0], R1[1], Y_R1[1], fill="#f4f4f4", col=NERO, sw=0.012)
    for i in range(N1):
        y = Y_R1[0] + i * PED
        f.line(R1[0], y, R1[1], y, w=0.012)
    f.rect(R2[0], Y_PIAN[0], R1[1], Y_PIAN[1], fill="#f4f4f4", col=NERO, sw=0.012)
    f.rect(R2[0], Y_R2[0], R2[1], Y_R2[1], fill="#f4f4f4", col=NERO, sw=0.012)
    for i in range(N_ALZ - N1):
        y = Y_PIAN[0] - i * PED
        f.line(R2[0], y, R2[1], y, w=0.012)
    f.rect(R2[0], Y_ARR[0], R2[1], Y_ARR[1], col=NERO, sw=0.012)
    for n in range(1, N1 + 1):
        f.text(R1[1] - 0.13, Y_R1[0] + (n - 1) * PED + 0.2, str(n), sz * 0.6)
    for n in range(N1 + 1, N_ALZ + 1):
        f.text(R2[0] + 0.13, Y_PIAN[0] - (n - N1 - 1) * PED - 0.07, str(n), sz * 0.6)
    # freccia: scende dal pianerottolo d'arrivo
    xm = 6.40
    f.s.add('<circle cx="%.2f" cy="%.2f" r="%.2f" fill="%s"/>' % (f.X(xm), f.Y(Y_ARR[1] - 0.15), 0.05 * f.k, NERO))
    f.line(xm, Y_ARR[1] - 0.15, xm, Y_PIAN[0] + 0.4, w=0.018)
    f.line(xm, Y_PIAN[0] + 0.4, 7.40, Y_PIAN[0] + 0.4, w=0.018)
    f.line(7.40, Y_PIAN[0] + 0.4, 7.40, Y_R1[0] + 0.25, w=0.018)
    f.poly([(7.40, Y_R1[0] + 0.1), (7.33, Y_R1[0] + 0.25), (7.47, Y_R1[0] + 0.25)], fill=NERO)
    f.text(xm - 0.13, 10.4, "SCENDE", sz * 0.7, weight="bold", rot=-90, halo=True)
    # parapetti in vetro h 1,00
    g = dict(col=VETRO, w=0.035)
    f.line(5.825, Y_SOG[0], 5.825, Y_ARR[0], **g)                # bordo del loft
    f.line(R2[0], Y_ARR[0], R2[1], Y_ARR[0], **g)                # pianerottolo d'arrivo
    f.line(R2[1], Y_ARR[0], R2[1], Y_PIAN[0], **g)               # lato della seconda rampa
    f.line(5.825, Y_ARR[1], 5.825, Y_SOG[1], **g)                # bordo del loft lungo la seconda rampa
    f.line(R1[1] + 0.02, Y_R1[0], R1[1] + 0.02, Y_PIAN[1], **g)  # prima rampa e pianerottolo
    f.line(R2[1] + 0.02, Y_PIAN[0], R1[0] - 0.02, Y_PIAN[0], col=VETRO, w=0.02, dash=dash)
    # nomi
    f.text(2.9, 9.35, "STUDIO (LOFT APERTO) +3,00", 0.24, weight="bold", halo=True)
    f.text(2.9, 9.7, "5,55 × 4,87 = 27,03 m² netti", 0.21, halo=True)
    f.text(2.9, 10.0, "soffitto +6,00 (alto 3,00)", 0.18, halo=True)
    f.text(2.9, 10.3, "+ pianerottolo d'arrivo 0,90 × 1,00", 0.16, halo=True)
    f.text(11.4, 9.6, "VUOTO SUL SOGGIORNO", 0.26, weight="bold", halo=True)
    f.text(11.4, 9.95, "doppia altezza: dal pavimento ±0,00 al soffitto +6,00", 0.18, halo=True)
    f.text(11.4, 10.25, "(il soggiorno 9,70 × 4,87 è sotto, a ±0,00)", 0.16, halo=True)
    f.text(3.2, 11.25, "parapetto in vetro h 1,00 lungo il bordo verso il soggiorno", 0.15, col=BLU, halo=True)
    f.text(6.28, 8.2, "arrivo +3,00", 0.13, halo=True)
    f.livello(4.8, 8.25, "+3,00", size=0.16)
    f.livello(6.28, 9.05, "+3,00", size=0.13)
    f.livello(6.95, 12.25, "+%s" % num(Z_PIAN), size=0.13)
    f.livello(10.0, 11.9, "±0,00 (sotto)", size=0.15)
    f.livello(8.6, 5.95, "+3,00", size=0.15)
    # patii (sotto)
    for (x, y, s) in ((2.2, 2.4, "patio camera 1"), (6.33, 2.4, "stenditoio"), (12.6, 1.35, "patio privato"),
                      (2.2, 15.2, "patio camera 2"), (6.33, 15.2, "garage"), (13.1, 15.2, "patio d'ingresso")):
        f.text(x, y, s, 0.2, col=GRIGIO, italic=True)
    f.text(2.9, 13.9, "sotto lo studio: il portico (5,29 × 1,58)", 0.15, col=GRIGIO, italic=True)
    # quote
    f.catena([0, TP, 5.82], ["0,27", "5,55"], -0.6, size=sz, ext=(-0.7, -0.1))
    f.quota(TP, 5.82, 11.7, "5,55 (studio netto)", size=0.17, side=1)
    f.catena([TP, 1.78, 3.78, X_M27[0]], ["1,51", "2,00 portafinestra", "1,78"], 6.95, size=sz * 0.75, ext=(7.0, Y_MS[0]))
    f.catena([TP, 1.78, 3.78, X_M27[0]], ["1,51", "2,00 finestra", "1,78"], 12.95, size=sz * 0.8, side=1,
             ext=(Y_MN[1], 13.05))
    f.text(2.9, 13.55, "finestra nord dello studio: davanzale +4,00, alta 1,50 · portafinestra sud 2,00 × 2,40", 0.15, halo=True)
    f.catena([Y_SOG[0], Y_SOG[1]], ["4,87"], -0.6, vert=True, size=sz, ext=(-0.7, -0.1))
    f.catena([Y_SOG[0], Y_ARR[0], Y_ARR[1], Y_R2[1], Y_PIAN[1]],
             ["0,91", "1,00", "1,96", "1,00"], 8.1, vert=True, size=0.15, side=1, ext=(R1[1] + 0.05, 8.2))
    f.catena([R2[0], R2[1], R1[0], R1[1]], ["0,90", "0,20", "0,90"], 12.95 - 0.3, size=0.13, side=1, ext=(Y_MN[1], 12.75))
    f.text(5.0, -0.95, "", 0.1)
    nord(S, f.X(L + 0.95), f.Y(-0.6), 0.32 * k)
    y = f.Y(L + 1.5)
    S.text(f.X(-1.8), y, "Pianta del livello +3,00 (taglio a +4,20): lo studio è un loft aperto sul soggiorno a doppia altezza.",
           0.25 * k, anchor="start", weight="bold")
    S.text(f.X(-1.8), y + 0.42 * k, "Nero = muri tagliati (alti fino a +6,20) · grigio = recinto, muretti e coperture più basse viste dall'alto · azzurro = vetri e parapetti in vetro h 1,00",
           0.2 * k, anchor="start")
    S.text(f.X(-1.8), y + 0.78 * k, "La scala è tutta sotto il taglio, quindi si vede intera: 17 alzate, pianerottolo intermedio +%s, arrivo +3,00 sul pianerottolo che fa parte del loft." % num(Z_PIAN),
           0.2 * k, anchor="start")
    S.save(OUT + PRE + "2-pianta-studio.svg")


# ---------------------------------------------------------------------------------------------
# SEZIONI
# ---------------------------------------------------------------------------------------------
TAGLIO = "#2b2b2b"


def sezione_base(W_m, zmax, k=50, left=1.6, top=1.0, bottom=3.0):
    ox, oy = left * k, top * k
    S = SVG(ox + (W_m + 2.6) * k, oy + (zmax + bottom) * k)
    f = Foglio(S, ox, oy, k)
    Z = lambda z: zmax - z
    return S, f, Z


def gradini(f, Z, u_da, u_a, z0, n, verso, cut=True):
    """Gradini sospesi in sezione: n pedate da u_da con passo 0,28 nella direzione verso (+1/-1)."""
    for i in range(1, n + 1):
        zt = z0 + i * ALZ
        a = u_da + verso * (i - 1) * PED
        b = a + verso * PED
        if cut:
            f.rect(a, Z(zt), b, Z(zt - 0.06), fill=TAGLIO)
        else:
            f.rect(a, Z(zt), b, Z(zt - 0.06), fill="white", col=NERO, sw=0.01)


def fig_sezione_A():
    """Sezione A-A a x = 6,30 (prende la seconda rampa, i due pianerottoli, il bagno, il cancello);
    si guarda verso EST (verso il loft). Sul foglio: nord a sinistra, sud a destra. u = 18 - y."""
    zmax = 7.0
    S, f, Z = sezione_base(L, zmax, left=1.9)
    U = lambda y: L - y
    k = f.k
    # terreno
    f.rect(-1.0, Z(0), L + 1.0, Z(-0.35), fill="#ece6da")
    f.line(-1.0, Z(0), L + 1.0, Z(0), w=0.03)
    # ---- VISTI (oltre il taglio, verso est)
    # fondo: muro di cinta a est (x 0,27) visto, alto 3,50, e sopra il loft il muro del loft fino a 6,20
    f.rect(U(L - TP), Z(H_CINTA), U(TP), Z(0), fill="#f7f7f7", col=GRIGIO, sw=0.01)
    # muretti M4 (garage) e M1 (stenditoio) visti
    m4, m1 = MURETTI["M4"], MURETTI["M1"]
    f.rect(U(m4[3]), Z(H_MURETTO), U(m4[1]), Z(0), fill="#e2e2e2", col=GRIGIO, sw=0.012)
    f.rect(U(m1[3]), Z(H_MURETTO), U(m1[1]), Z(0), fill="#e2e2e2", col=GRIGIO, sw=0.012)
    f.text((U(m4[3]) + U(m4[1])) / 2 + 0.3, Z(1.0), "muretto M4 h 2,00 (visto)", 0.16, col="#555")
    f.text((U(m1[3]) + U(m1[1])) / 2 + 0.3, Z(1.0), "muretto M1 h 2,00 (visto)", 0.16, col="#555")
    f.text(U(m4[1]) + 0.62, Z(0.3), "pass. 0,80", 0.12, col=ROSSO, rot=-90)
    f.text((U(m1[1]) + U(Y_SUD[0])) / 2, Z(0.3), "pass. 0,80", 0.12, col=ROSSO, rot=-90)
    # dentro il soggiorno: muro 0,27 sotto il loft (faccia a x 5,83) con il passaggio
    f.rect(U(Y_SOG[1]), Z(H_INT), U(Y_SOG[0]), Z(0), fill="#f1f1f1", col=GRIGIO, sw=0.01)
    f.rect(U(8.30), Z(H_INT), U(Y_SOG[0]), Z(0), fill="#cfcfcf", col=GRIGIO, sw=0.01)
    f.text((U(8.30) + U(Y_SOG[0])) / 2, Z(1.2), "passaggio", 0.14, rot=-90)
    # bordo del loft visto: solaio e parapetto in vetro; dentro il loft si vede il muro del loft (x 0,27)
    f.rect(U(Y_SOG[1]), Z(Z_TETTO - SOL), U(Y_SOG[0]), Z(Z_LOFT), fill="#fbf6ea", col=GRIGIO, sw=0.01)
    f.rect(U(Y_SOG[1]), Z(Z_LOFT), U(Y_SOG[0]), Z(H_INT), fill="#bdbdbd", col=NERO, sw=0.01)
    f.rect(U(Y_SOG[1]), Z(Z_LOFT + H_PARAP), U(Y_SOG[0]), Z(Z_LOFT), fill="#d4e8f6", col=VETRO, sw=0.015,
           extra='fill-opacity="0.75"')
    f.text((U(Y_SOG[1]) + U(Y_SOG[0])) / 2, Z(4.85), "dietro: lo STUDIO (loft) a +3,00", 0.19, weight="bold")
    f.text((U(Y_SOG[1]) + U(Y_SOG[0])) / 2, Z(4.5), "con il parapetto in vetro h 1,00", 0.16)
    # ---- TAGLIATI
    def taglio(y1, y2, z1, z2):
        f.rect(U(y2), Z(z2), U(y1), Z(z1), fill=TAGLIO, col=TAGLIO, sw=0.003)
    taglio(L - TP, L, H_AP, H_CINTA)            # recinto nord sopra il cancello
    taglio(0, TP, 0, H_CINTA)                   # recinto sud
    f.line(U(L - TP / 2), Z(0), U(L - TP / 2), Z(H_AP), col=NERO, w=0.012, dash=(0.08, 0.05))
    taglio(Y_MN[0], Y_MN[1], 0, Z_TETTO)        # muro nord del soggiorno
    taglio(Y_MS[0], Y_MS[1], 0, Z_TETTO)        # muro sud del soggiorno (verso il bagno)
    taglio(Y_MS[0], Y_MN[1], Z_SOFF, Z_TETTO)   # tetto piano
    taglio(Y_SUD[0], Y_SUD[1], 0, H_BASSO)      # muro sud del bagno
    taglio(Y_SUD[0], Y_MS[0], H_INT, Z_LOFT)    # solaio del bagno
    # terrazzo: vetro del parapetto (tagliato sul muro sud, visto sul recinto est) e una persona in piedi
    f.rect(U(Y_MS[0]), Z(H_PAR_TERR), U(Y_SUD[1]), Z(H_BASSO), fill="#d4e8f6", col=VETRO, sw=0.01, extra='fill-opacity="0.6"')
    f.rect(U((Y_SUD[0] + Y_SUD[1]) / 2) - 0.02, Z(H_PAR_TERR), U((Y_SUD[0] + Y_SUD[1]) / 2) + 0.02, Z(H_BASSO), fill=VETRO)
    pu, pz = U(6.15), Z_TERR
    f.s.add('<circle cx="%.2f" cy="%.2f" r="%.2f" fill="none" stroke="%s" stroke-width="%.2f"/>'
            % (f.X(pu), f.Y(Z(pz + 1.58)), 0.11 * f.k, "#444", 0.02 * f.k))
    f.line(pu, Z(pz + 1.47), pu, Z(pz + 0.85), col="#444", w=0.025)
    f.line(pu, Z(pz + 0.85), pu - 0.15, Z(pz), col="#444", w=0.025)
    f.line(pu, Z(pz + 0.85), pu + 0.15, Z(pz), col="#444", w=0.025)
    f.line(pu - 0.22, Z(pz + 0.95), pu, Z(pz + 1.35), col="#444", w=0.025)
    f.line(pu + 0.22, Z(pz + 0.95), pu, Z(pz + 1.35), col="#444", w=0.025)
    f.text(11.72, Z(4.95), "TERRAZZO +3,00", 0.15, weight="bold", halo=True)
    f.livello(11.3, Z(Z_TERR), "+3,00", size=0.12)
    # scala: pianerottolo intermedio, seconda rampa (tagliata), pianerottolo d'arrivo
    taglio(Y_PIAN[0], Y_PIAN[1], Z_PIAN - 0.18, Z_PIAN)
    gradini(f, Z, U(Y_PIAN[0]), None, Z_PIAN, N_ALZ - N1 - 1, +1)
    taglio(Y_ARR[0], Y_ARR[1], H_INT, Z_LOFT)
    # parapetto in vetro del pianerottolo d'arrivo (tagliato) e della seconda rampa (visto)
    f.rect(U(Y_ARR[0]) - 0.03, Z(Z_LOFT + H_PARAP), U(Y_ARR[0]), Z(Z_LOFT), fill=VETRO)
    # nomi
    f.text(U(9.9), Z(5.55), "SOGGIORNO: doppia altezza da ±0,00 a +6,00", 0.2, weight="bold")
    f.text(U(9.9), Z(0.35), "scala", 0.16)
    f.text(11.95, Z(1.5), "BAGNO", 0.18, weight="bold")
    f.text((U(L - TP) + U(Y_MN[1])) / 2, Z(2.55), "GARAGE (scoperto)", 0.2, weight="bold")
    f.text((U(Y_SUD[0]) + U(TP)) / 2, Z(2.55), "STENDITOIO (scoperto)", 0.2, weight="bold")
    f.text(U(L - TP / 2) + 0.35, Z(0.9), "cancello", 0.14, rot=-90)
    f.text(U(Y_PIAN[1]) + 0.08, Z(Z_PIAN) + 0.4, "pianerottolo +%s" % num(Z_PIAN), 0.13, anchor="start", halo=True)
    f.text(U(Y_ARR[1]) + 0.1, Z(H_INT) + 0.3, "arrivo", 0.13, anchor="start", halo=True)
    f.text(U(10.2), Z(1.3), "seconda rampa (tagliata):", 0.13, halo=True)
    f.text(U(10.2), Z(1.12), "gradini sospesi a sbalzo dal muro", 0.13, halo=True)
    # quote verticali
    def qv(u, z1, z2, lab, side=1, size=0.17):
        f.quota(Z(z2), Z(z1), u, lab, vert=True, size=size, side=side)
    qv(L + 0.55, 0, H_CINTA, "3,50 recinto")
    qv(-0.5, 0, H_AP, "2,00 cancello", side=-1)
    qv(-0.5, H_AP, H_CINTA, "1,50", side=-1)
    qv(-1.1, 0, H_CINTA, "3,50 recinto", side=-1)
    qv(0.9, 0, H_MURETTO, "2,00 muretto", side=1)
    qv(14.0, 0, H_MURETTO, "2,00 muretto", side=1)
    qv(4.9, 0, H_INT, "2,80")
    qv(4.9, H_INT, Z_LOFT, "0,20", size=0.13)
    qv(4.9, Z_LOFT, Z_SOFF, "3,00 studio")
    qv(4.9, Z_SOFF, Z_TETTO, "0,20", size=0.13)
    qv(4.3, 0, Z_TETTO, "6,20")
    qv(10.35, Z_LOFT, Z_LOFT + H_PARAP, "1,00", side=-1, size=0.13)
    qv(10.95, 0, H_INT, "2,80")
    qv(10.95, H_INT, Z_LOFT, "", size=0.13)
    qv(10.95, Z_LOFT, H_BASSO, "0,50", size=0.13)
    qv(10.95, H_BASSO, H_PAR_TERR, "0,50", size=0.13)
    qv(12.45, Z_TERR, Z_TERR + 1.70, "1,70", side=-1, size=0.12)
    # livelli
    f.livello(U(9.2), Z(Z_TETTO), "+6,20", size=0.15)
    f.livello_sotto(U(9.2), Z(Z_SOFF), "+6,00", size=0.15)
    f.livello(U(10.4), Z(Z_LOFT), "+3,00", size=0.15)
    f.livello(13.05, Z(H_BASSO), "+3,50", size=0.13)
    f.livello(13.05, Z(H_PAR_TERR), "+4,00 vetro", size=0.13)
    f.livello_sotto(U(6.6), Z(H_INT), "+2,80", size=0.15)
    f.livello(U(15.2), 0 + Z(0), "±0,00", size=0.15)
    f.livello(U(1.2), Z(H_CINTA), "+3,50", size=0.15)
    # quote orizzontali
    us = [0, TP, U(Y_MN[1]), U(Y_MN[0]), U(Y_PIAN[0]), U(Y_R2[0]), U(Y_ARR[0]), U(Y_SOG[0]), U(Y_MS[0]),
          U(Y_SUD[1]), U(Y_SUD[0]), U(TP), L]
    labs = ["0,27", "5,08", "0,30", "1,00", "1,96", "1,00", "0,91", "0,30", "1,80", "0,30", "4,81", "0,27"]
    f.catena(us, labs, Z(0) + 0.75, size=0.17, side=1, ext=(Z(0) + 0.4, Z(0) + 0.85),
             offs=[-0.12, 0, -0.05, 0, 0, 0, 0, -0.05, 0, 0.05, 0, 0.12])
    f.quota(0, L, Z(0) + 1.35, "18,00", size=0.2, side=1)
    f.text(0, Z(0) + 1.95, "NORD", 0.2, weight="bold", anchor="start")
    f.text(L, Z(0) + 1.95, "SUD", 0.2, weight="bold", anchor="end")
    f.text(-1.6, Z(zmax - 0.25), "SEZIONE A-A (trasversale, nord-sud) — per il plastico 1:50", 0.3, anchor="start", weight="bold")
    yl = f.Y(Z(0) + 2.45)
    S.text(f.X(-1.6), yl, "Taglio a x = 6,30 dal filo sinistro del recinto (seconda rampa, pianerottoli, bagno, cancello); si guarda verso est, cioè verso lo studio.",
           0.2 * k, anchor="start")
    S.text(f.X(-1.6), yl + 0.36 * k, "Nero = tagliato · grigio = visto oltre il taglio · azzurro = vetro · quote in metri dal pavimento (terreno = pavimento = ±0,00).",
           0.2 * k, anchor="start")
    S.save(OUT + PRE + "3-sezione-AA.svg")


def fig_sezione_B():
    """Sezione B-B a y = Y_BB = 10,50 (camera 2, wc, loft, le due rampe, soggiorno, vetrata ovest);
    si guarda verso SUD (in alto in pianta): sul foglio x come in pianta."""
    zmax = 7.0
    S, f, Z = sezione_base(L, zmax, left=1.9)
    k = f.k
    f.rect(-1.0, Z(0), L + 1.0, Z(-0.35), fill="#ece6da")
    f.line(-1.0, Z(0), L + 1.0, Z(0), w=0.03)
    # ---- VISTI
    # striscia ovest: in fondo il recinto sud
    f.rect(X_EST[1], Z(H_CINTA), L - TP, Z(0), fill="#f7f7f7", col=GRIGIO, sw=0.01)
    # camera 2: parete di fondo (tramezzo con la camera 1)
    f.rect(X_CAM[0], Z(H_INT), X_CAM[1], Z(0), fill="#f7f7f7", col=GRIGIO, sw=0.01)
    # wc: parete di fondo con la porta
    f.rect(X_DIS[0], Z(H_INT), X_DIS[1], Z(0), fill="#f7f7f7", col=GRIGIO, sw=0.01)
    f.rect(4.695, Z(H_PORTA), 5.495, Z(0), fill="white", col=GRIGIO, sw=0.012)
    f.text(5.095, Z(1.0), "porta wc", 0.12, rot=-90)
    # loft: parete sud con la finestra
    f.rect(TP, Z(Z_SOFF), 5.82, Z(Z_LOFT), fill="#fbf6ea", col=GRIGIO, sw=0.01)
    f.rect(1.78, Z(5.40), 3.78, Z(3.00), fill="#d4e8f6", col=VETRO, sw=0.015)
    f.line(2.78, Z(5.40), 2.78, Z(3.00), col=VETRO, w=0.015)
    f.text(2.78, Z(4.95), "portafinestra", 0.14)
    f.text(2.78, Z(4.72), "sul terrazzo", 0.14)
    # soggiorno: parete sud con varco della cucina e vetrate
    f.rect(X_SOG[0], Z(Z_SOFF), X_SOG[1], Z(0), fill="#f7f7f7", col=GRIGIO, sw=0.01)
    f.rect(7.49, Z(2.40), 9.49, Z(0), fill="#dcdcdc", col=GRIGIO, sw=0.012)
    f.text(8.7, Z(1.95), "varco della cucina", 0.15)
    f.text(8.7, Z(1.72), "2,00 × 2,40", 0.13)
    for a in (10.78, 13.28):
        f.rect(a, Z(H_AP), a + 2.0, Z(0), fill="#d4e8f6", col=VETRO, sw=0.015)
    f.text(11.78, Z(1.0), "vetrata 2 × 2", 0.15)
    f.text(14.28, Z(1.0), "vetrata scorrevole", 0.15)
    # pianerottolo d'arrivo (visto) e parapetto
    f.rect(R2[0], Z(Z_LOFT), R2[1], Z(H_INT), fill="#bdbdbd", col=NERO, sw=0.01)
    f.rect(R2[0], Z(Z_LOFT + H_PARAP), R2[1], Z(Z_LOFT), fill="#d4e8f6", col=VETRO, sw=0.012, extra='fill-opacity="0.7"')
    # gradini visti oltre il taglio: seconda rampa (pedate 5-7), prima rampa (pedate 1-4)
    for i in (5, 6, 7):
        zt = Z_PIAN + i * ALZ
        f.rect(R2[0], Z(zt), R2[1], Z(zt - 0.06), fill="white", col=NERO, sw=0.01)
    for i in (1, 2, 3, 4):
        zt = i * ALZ
        f.rect(R1[0], Z(zt), R1[1], Z(zt - 0.06), fill="white", col=NERO, sw=0.01)
    # ---- TAGLIATI
    def taglio(x1, x2, z1, z2, col=TAGLIO):
        f.rect(x1, Z(z2), x2, Z(z1), fill=col, col=col, sw=0.003)
    taglio(0, TP, 0, Z_TETTO)                         # recinto est = muro del loft (sale a 6,20)
    taglio(0, X_EST[1], Z_SOFF, Z_TETTO)              # tetto
    taglio(TP, X_M27[1], H_INT, Z_LOFT)               # solaio del loft
    taglio(X_T1[0], X_T1[1], 0, H_INT)                # tramezzo camera 2 | wc
    taglio(X_M27[0], X_M27[1], 0, H_INT)              # muro 0,27
    taglio(X_EST[0], X_EST[1], H_AP, Z_SOFF)          # muro ovest sopra la vetrata
    taglio(L - TP, L, 0, H_CINTA)                     # recinto ovest
    f.rect(X_EST[0] + 0.12, Z(H_AP), X_EST[0] + 0.18, Z(0), fill=VETRO)
    f.rect(X_ARM[0], Z(2.40), X_ARM[1] - 0.02, Z(0), fill="#cfcfcf", col=NERO, sw=0.01)
    f.text(0.59, Z(1.2), "armadio", 0.13, rot=-90)
    f.rect(5.82, Z(Z_LOFT + H_PARAP), 5.85, Z(Z_LOFT), fill=VETRO)    # parapetto del loft
    # gradino tagliato della seconda rampa (pedata 4) e della prima (pedata 5) con la trave d'acciaio
    z5 = Z_PIAN + 4 * ALZ
    taglio(R2[0], R2[1], z5 - 0.06, z5)
    f.rect(R2[1] - 0.03, Z(z5 + H_PARAP), R2[1], Z(z5), fill=VETRO)
    z4 = 5 * ALZ
    taglio(R1[0], R1[1], z4 - 0.06, z4)
    taglio(X_TRAVE[0], X_TRAVE[1], z4 - 0.30, z4 - 0.06, col="#555")
    f.rect(R1[1], Z(z4 + H_PARAP), R1[1] + 0.03, Z(z4), fill=VETRO)
    # nomi
    f.text(2.71, Z(1.5), "CAMERA 2", 0.2, weight="bold")
    f.text(5.095, Z(2.45), "WC", 0.15, weight="bold")
    f.text(2.9, Z(5.65), "STUDIO (loft) +3,00", 0.2, weight="bold")
    f.text(12.7, Z(4.5), "SOGGIORNO E PRANZO (doppia altezza)", 0.22, weight="bold")
    f.text(16.78, Z(2.7), "striscia", 0.15)
    f.text(16.78, Z(2.45), "libera", 0.15)
    f.text(7.38, Z(-0.0) - 0.0 + 0.0, "", 0.1)
    f.text(6.28, Z(2.05), "2ª rampa", 0.12, halo=True)
    f.text(6.28, Z(1.87), "a sbalzo", 0.12, halo=True)
    f.text(6.85, Z(0.95), "1ª rampa su", 0.12, anchor="end", halo=True)
    f.text(6.85, Z(0.77), "trave d'acciaio", 0.12, anchor="end", halo=True)
    # quote verticali
    def qv(u, z1, z2, lab, side=1, size=0.17):
        f.quota(Z(z2), Z(z1), u, lab, vert=True, size=size, side=side)
    qv(-0.5, 0, H_INT, "2,80", side=-1)
    qv(-0.5, H_INT, Z_LOFT, "0,20", side=-1, size=0.13)
    qv(-0.5, Z_LOFT, Z_SOFF, "3,00", side=-1)
    qv(-0.5, Z_SOFF, Z_TETTO, "0,20", side=-1, size=0.13)
    qv(-1.1, 0, Z_TETTO, "6,20", side=-1)
    qv(5.6, Z_LOFT, Z_LOFT + H_PARAP, "1,00", side=-1, size=0.13)
    qv(9.75, 0, Z_SOFF, "6,00", side=-1)
    qv(9.75, Z_SOFF, Z_TETTO, "0,20", side=-1, size=0.13)
    qv(L + 0.55, 0, H_CINTA, "3,50 recinto")
    qv(13.0, 0, H_AP, "2,00", side=-1)
    qv(1.4, 3.00, 5.40, "2,40", side=-1, size=0.13)
    qv(9.35, 0, 2.40, "2,40", side=-1, size=0.13)
    f.livello(10.15, Z(Z_TETTO), "+6,20", size=0.15)
    f.livello_sotto(10.15, Z(Z_SOFF), "+6,00", size=0.15)
    f.livello(4.6, Z(Z_LOFT), "+3,00", size=0.15)
    f.livello_sotto(2.0, Z(H_INT), "+2,80", size=0.15)
    f.livello(10.15, Z(0), "±0,00", size=0.15)
    f.livello(16.2, Z(H_CINTA), "+3,50", size=0.15)
    xs = [0, TP, X_ARM[1], X_CAM[1], X_T1[1], X_DIS[1], X_M27[1], R2[1], R1[0], R1[1], X_SOG[1], X_EST[1], L - TP, L]
    labs = ["0,27", "0,64", "3,60", "0,12", "0,93", "0,27", "0,90", "0,20", "0,90", "7,70", "0,30", "1,90", "0,27"]
    f.catena(xs, labs, Z(0) + 0.75, size=0.16, side=1, ext=(Z(0) + 0.4, Z(0) + 0.85),
             offs=[-0.12, 0, 0, -0.06, 0, 0.06, -0.05, 0, 0.05, 0, -0.05, 0, 0.12])
    f.quota(0, L, Z(0) + 1.35, "18,00", size=0.2, side=1)
    f.text(0, Z(0) + 1.95, "EST", 0.2, weight="bold", anchor="start")
    f.text(L, Z(0) + 1.95, "OVEST", 0.2, weight="bold", anchor="end")
    f.text(-1.6, Z(zmax - 0.25), "SEZIONE B-B (longitudinale, est-ovest)", 0.3, anchor="start", weight="bold")
    yl = f.Y(Z(0) + 2.45)
    S.text(f.X(-1.6), yl, "Taglio a y = 10,50 dal filo in alto del recinto (camera 2, wc, studio, le due rampe, soggiorno, vetrata ovest); si guarda verso sud.",
           0.2 * k, anchor="start")
    S.text(f.X(-1.6), yl + 0.36 * k, "Nero = tagliato · grigio = visto · azzurro = vetro. Il muro di cinta a est (a sinistra) qui è anche il muro dello studio: sale fino a +6,20.",
           0.2 * k, anchor="start")
    S.save(OUT + PRE + "4-sezione-BB.svg")


# ---------------------------------------------------------------------------------------------
# VISTA 3D: 1) i volumi visti da sud-est; 2) spaccato da nord-est (tetto tolto, muri tagliati a +4,20)
# ---------------------------------------------------------------------------------------------
def scena(spaccato):
    """Lista di scatole (x1, y1, z1, x2, y2, z2, opacita', tinta, vicino) e di poligoni (vetri)."""
    B, V = [], []
    cut = 4.20 if spaccato else None

    def bx(x1, y1, z1, x2, y2, z2, op=1.0, tint=None, vicino=None):
        if cut is not None and vicino not in ("no-cut", "no-cut-top", "muretto"):
            z2 = min(z2, cut)
        if z2 > z1:
            B.append((x1, y1, z1, x2, y2, z2, op, tint, vicino))
    mur = {"top": "#f2f2f2", "l": "#cccccc", "r": "#a9a9a9"}
    # recinto: i lati verso chi guarda sono trasparenti
    if spaccato:      # da nord-est: trasparenti nord (in basso) ed est (a sinistra)
        bx(0, 0, 0, L, TP, H_CINTA, vicino="no-cut")
        bx(L - TP, TP, 0, L, L - TP, H_CINTA, vicino="no-cut")
        for (x1, x2, z1) in ((0, 4.94, 0), (4.94, 7.74, H_AP), (7.74, 14.20, 0), (14.20, 15.20, H_AP), (15.20, L, 0)):
            bx(x1, L - TP, z1, x2, L, H_CINTA, op=0.22, vicino="t")
        bx(0, TP, 0, TP, Y_SUD[0], H_CINTA, op=0.22, vicino="t")
        bx(0, Y_MN[1], 0, TP, L - TP, H_CINTA, op=0.22, vicino="t")
    else:             # da sud-est: trasparenti sud (in alto) ed est (a sinistra)
        bx(0, 0, 0, L, TP, H_CINTA, op=0.22, vicino="t")
        bx(L - TP, TP, 0, L, L - TP, H_CINTA)
        for (x1, x2, z1) in ((0, 4.94, 0), (4.94, 7.74, H_AP), (7.74, 14.20, 0), (14.20, 15.20, H_AP), (15.20, L, 0)):
            bx(x1, L - TP, z1, x2, L, H_CINTA)
        bx(0, TP, 0, TP, Y_SUD[0], H_CINTA, op=0.22, vicino="t")
        bx(0, Y_MN[1], 0, TP, L - TP, H_CINTA, op=0.22, vicino="t")
    for m in MURETTI.values():
        bx(m[0], m[1], 0, m[2], m[3], H_MURETTO, tint=mur, vicino="no-cut" if spaccato else "muretto")
    tronco = {"top": "#6b4f2a", "l": "#7a5a31", "r": "#5c4224"}
    for (cx, cy) in ALBERI:      # limoni: tronco e chioma (due dischi)
        bx(cx - 0.08, cy - 0.08, 0, cx + 0.08, cy + 0.08, 1.4, tint=tronco, vicino="no-cut")
        for (zc, rc, col) in ((1.6, 0.95, "#8dbb78"), (2.1, R_CHIOMA, "#7fb36a"), (2.5, 0.6, "#94c47f")):
            V.append(([(cx + rc * math.cos(t * math.pi / 8), cy + rc * math.sin(t * math.pi / 8), zc) for t in range(16)], col, 0.92))
    # blocco basso (camera 1, bagno, cucina) con il suo tetto a +3,50
    ter = {"top": "#efe3c8", "l": "#d9d9d9", "r": "#b8b8b8"}
    bx(0, Y_SUD[0], 0, X_CW[1], Y_MS[0], Z_TERR, tint=ter, vicino="no-cut")      # blocco basso: sopra il terrazzo
    bx(TP, Y_SUD[0], Z_TERR, X_CW[1], Y_SUD[1], H_BASSO, vicino="no-cut")         # parapetti pieni fino a +3,50
    bx(X_CW[0], Y_SUD[1], Z_TERR, X_CW[1], Y_MS[0], H_BASSO, vicino="no-cut")
    bx(0, Y_SUD[0], Z_TERR, TP, Y_MS[0], H_BASSO, vicino="no-cut")
    gt = "#8fc1e6"                                                                # vetri da +3,50 a +4,00
    yv = (Y_SUD[0] + Y_SUD[1]) / 2
    xw = (X_CW[0] + X_CW[1]) / 2
    V.append(([(0, yv, H_BASSO), (X_CW[1], yv, H_BASSO), (X_CW[1], yv, H_PAR_TERR), (0, yv, H_PAR_TERR)], gt, 0.45))
    V.append(([(xw, yv, H_BASSO), (xw, Y_MS[0], H_BASSO), (xw, Y_MS[0], H_PAR_TERR), (xw, yv, H_PAR_TERR)], gt, 0.45))
    V.append(([(TP / 2, yv, H_BASSO), (TP / 2, Y_MS[0], H_BASSO), (TP / 2, Y_MS[0], H_PAR_TERR), (TP / 2, yv, H_PAR_TERR)], gt, 0.45))
    if not spaccato:
        bx(0, Y_MS[0], 0, X_EST[1], Y_MP[1], Z_TETTO)
        bx(X_M27[0], Y_MP[1], 0, X_EST[1], Y_MN[1], Z_TETTO)
        bx(0, Y_MP[1], H_INT, X_M27[0], Y_MN[1], Z_TETTO)
        bx(PIL[0], PIL[1], 0, PIL[2], PIL[3], H_INT)
        bx(0, Y_MP[1], 0, TP, Y_MN[1], H_INT)
        bx(TP, Y_MP[0], 0, X_M27[0], Y_MP[1], H_INT)
        # vetri sulle facce verso sud-est (y = 5,08 e 7,18; x = 0 non ha aperture)
        for (a, b2, z1, z2, yf) in ((2.11, 3.31, 0, H_AP, Y_SUD[0]), (5.25, 6.25, 1.6, 2.2, Y_SUD[0]), (7.24, 8.04, 0, H_AP, Y_SUD[0]),
                                    (8.77, 9.77, 1.0, 2.2, Y_SUD[0]), (10.78, 12.78, 0, H_AP, Y_MS[0]), (13.28, 15.28, 0, H_AP, Y_MS[0]),
                                    (1.78, 3.78, 3.0, 5.4, Y_MS[0])):
            V.append(([(a, yf - 0.02, z1), (b2, yf - 0.02, z1), (b2, yf - 0.02, z2), (a, yf - 0.02, z2)], "#9cc7e6", 0.951))
        return B, V
    # spaccato: muri della parte alta tagliati a +4,20, senza tetto
    bx(0, Y_MS[0], 0, X_EST[1], Y_MS[1], Z_TETTO)                 # muro sud
    bx(0, Y_MS[1], 0, TP, Y_MN[1], Z_TETTO)                       # recinto est = muro del loft
    bx(X_EST[0], Y_MS[1], 0, X_EST[1], 8.915, Z_TETTO)            # muro ovest con la vetrata
    bx(X_EST[0], 8.915, H_AP, X_EST[1], 10.915, Z_TETTO)
    bx(X_EST[0], 10.915, 0, X_EST[1], Y_MN[0], Z_TETTO)
    xs = [X_M27[0], 8.78, 9.78, 10.78, 12.78, 13.28, 15.28, X_EST[1]]   # muro nord: pieni e aperture
    for i in range(len(xs) - 1):
        if i % 2 == 0:
            bx(xs[i], Y_MN[0], 0, xs[i + 1], Y_MN[1], Z_TETTO)
        else:
            bx(xs[i], Y_MN[0], H_AP, xs[i + 1], Y_MN[1], Z_TETTO)
    bx(TP, Y_MN[0], H_INT, X_M27[0], Y_MN[1], Z_TETTO)            # trave e muro nord del loft
    bx(PIL[0], PIL[1], 0, PIL[2], PIL[3], H_INT)
    bx(0, Y_MP[1], 0, TP, Y_MN[1], H_INT)
    bx(TP, Y_MP[0], 0, X_M27[0], Y_MP[1], H_INT)                  # muro camera 2 / wc sul portico
    bx(X_M27[0], 8.30, 0, X_M27[1], Y_MN[0], H_INT)               # muro 0,27 (con il passaggio)
    bx(TP, Y_SOG[0], H_INT, X_M27[1], Y_SOG[1], Z_LOFT)           # solaio del loft
    bx(R2[0], Y_ARR[0], H_INT, R2[1], Y_ARR[1], Z_LOFT)           # pianerottolo d'arrivo
    bx(R2[0], Y_PIAN[0], Z_PIAN - 0.18, R1[1], Y_PIAN[1], Z_PIAN)  # pianerottolo intermedio
    tr = {"top": "#fafafa", "l": "#8d8d8d", "r": "#6f6f6f"}
    for i in range(1, N1):
        y = Y_R1[0] + (i - 1) * PED
        bx(R1[0], y, i * ALZ - 0.06, R1[1], y + PED, i * ALZ, tint=tr)
    for kk in range(1, N_ALZ - N1):
        y = Y_PIAN[0] - kk * PED
        bx(R2[0], y, Z_PIAN + kk * ALZ - 0.06, R2[1], y + PED, Z_PIAN + kk * ALZ, tint=tr)
    bx(X_TRAVE[0], Y_R1[0], 0, X_TRAVE[1], Y_R1[0] + 0.1, 0.1, tint=tr)
    g = "#8fc1e6"
    V.append(([(5.83, Y_SOG[0], 3.0), (5.83, Y_ARR[0], 3.0), (5.83, Y_ARR[0], 4.0), (5.83, Y_SOG[0], 4.0)], g, 0.45))
    V.append(([(5.83, Y_ARR[1], 3.0), (5.83, Y_SOG[1], 3.0), (5.83, Y_SOG[1], 4.0), (5.83, Y_ARR[1], 4.0)], g, 0.45))
    V.append(([(R2[0], Y_ARR[0], 3.0), (R2[1], Y_ARR[0], 3.0), (R2[1], Y_ARR[0], 4.0), (R2[0], Y_ARR[0], 4.0)], g, 0.45))
    V.append(([(R2[1], Y_ARR[0], 3.0), (R2[1], Y_R2[0], 3.0), (R2[1], Y_PIAN[0], Z_PIAN), (R2[1], Y_PIAN[0], Z_PIAN + 1),
               (R2[1], Y_R2[0], 4.0), (R2[1], Y_ARR[0], 4.0)], g, 0.45))
    V.append(([(R1[1], Y_R1[0], 0.0), (R1[1], Y_PIAN[0], Z_PIAN), (R1[1], Y_PIAN[1], Z_PIAN), (R1[1], Y_PIAN[1], Z_PIAN + 1),
               (R1[1], Y_PIAN[0], Z_PIAN + 1), (R1[1], Y_R1[0], 1.0)], g, 0.45))
    for (a, b2) in ((10.78, 12.78), (13.28, 15.28)):
        V.append(([(a, Y_MN[1] + 0.02, 0), (b2, Y_MN[1] + 0.02, 0), (b2, Y_MN[1] + 0.02, H_AP), (a, Y_MN[1] + 0.02, H_AP)], "#9cc7e6", 0.9))
    V.append(([(8.78, Y_MN[1] + 0.02, 0), (9.78, Y_MN[1] + 0.02, 0), (9.78, Y_MN[1] + 0.02, H_AP), (8.78, Y_MN[1] + 0.02, H_AP)], "#5d5d5d", 1))
    V.append(([(2.11, Y_MP[1] + 0.02, 0), (3.31, Y_MP[1] + 0.02, 0), (3.31, Y_MP[1] + 0.02, H_AP), (2.11, Y_MP[1] + 0.02, H_AP)], "#9cc7e6", 0.9))
    return B, V


def disegna_3d(S, ox, oy, k, A_deg, EL_deg, spaccato):
    A, EL = math.radians(A_deg), math.radians(EL_deg)
    ca, sa = math.cos(A), math.sin(A)

    def P(x, y, z):
        return x * ca - y * sa, (x * sa + y * ca) * math.sin(EL) - z * math.cos(EL)

    def depth(x, y, z):
        return (x * sa + y * ca) * math.cos(EL) + z * math.sin(EL)
    # facce visibili: lato x con normale sign(sa), lato y con normale sign(ca)
    sx = 1 if sa > 0 else -1
    sy = 1 if ca > 0 else -1
    B, V = scena(spaccato)
    facce = []
    for (x1, y1, z1, x2, y2, z2, op, tint, vic) in B:
        t = tint or {}
        db = 0.6 if vic == "muretto" else 0.0     # vista 1: i muretti stanno davanti alle finestre della casa
        nx = max(1, int(math.ceil((x2 - x1) / 0.6)))
        ny = max(1, int(math.ceil((y2 - y1) / 0.6)))
        # in altezza i pezzi si tagliano sempre alle stesse quote, cosi' i volumi vicini si ordinano bene
        zs = sorted({z1, z2} | {z for z in (0.5, 1.0, 1.5, 2.0, 2.5, 2.8, 3.0, 3.5, 4.0, 4.2, 4.5, 5.0, 5.5, 6.0) if z1 < z < z2})
        nz = len(zs) - 1
        for i in range(nx):
            for j in range(ny):
                for q in range(nz):
                    a1, a2 = x1 + (x2 - x1) * i / nx, x1 + (x2 - x1) * (i + 1) / nx
                    b1, b2 = y1 + (y2 - y1) * j / ny, y1 + (y2 - y1) * (j + 1) / ny
                    c1, c2 = zs[q], zs[q + 1]
                    d = depth((a1 + a2) / 2, (b1 + b2) / 2, (c1 + c2) / 2) + db
                    if q == nz - 1:
                        bonus = 0.6 if vic == "no-cut-top" else 0.001     # tetto del blocco basso: sopra i pezzi del muro alto dietro
                        facce.append((d + bonus, [(a1, b1, c2), (a2, b1, c2), (a2, b2, c2), (a1, b2, c2)], t.get("top", "#ffffff"), op))
                    xf = a1 if sx < 0 else a2
                    if (sx < 0 and i == 0) or (sx > 0 and i == nx - 1):
                        facce.append((d, [(xf, b1, c1), (xf, b2, c1), (xf, b2, c2), (xf, b1, c2)], t.get("l", "#d9d9d9"), op))
                    yf = b2 if sy > 0 else b1
                    if (sy > 0 and j == ny - 1) or (sy < 0 and j == 0):
                        facce.append((d, [(a1, yf, c1), (a2, yf, c1), (a2, yf, c2), (a1, yf, c2)], t.get("r", "#b8b8b8"), op))
    for pts, col, op in V:
        cx = sum(p[0] for p in pts) / len(pts)
        cy = sum(p[1] for p in pts) / len(pts)
        cz = sum(p[2] for p in pts) / len(pts)
        if op in (0.951, 0.9, 1):      # vetri e porte sulle facciate: sopra la loro parete
            facce.append((max(depth(*q) for q in pts) + 0.05, pts, col, op))
        elif op == 0.92:               # chiome dei limoni
            facce.append((depth(cx, cy, cz), pts, col, op))
        else:                          # parapetti in vetro dentro la casa
            facce.append((depth(cx, cy, cz) + 0.35, pts, col, op))
    facce.sort(key=lambda t: t[0])
    # (ox, oy) = centro del riquadro in cui va il disegno
    cs = [P(x, y, z) for x in (0, L) for y in (0, L) for z in (0, Z_TETTO)]
    cx0 = (min(c[0] for c in cs) + max(c[0] for c in cs)) / 2
    cy0 = (min(c[1] for c in cs) + max(c[1] for c in cs)) / 2
    T = lambda p: (ox + (p[0] - cx0) * k, oy + (p[1] - cy0) * k)
    S.poly([T(P(0, 0, 0)), T(P(L, 0, 0)), T(P(L, L, 0)), T(P(0, L, 0))], fill="#f1ece2", col="#999", sw=1)
    vx1, vy1, vx2, vy2 = VASCA
    S.poly([T(P(vx1, vy1, 0)), T(P(vx2, vy1, 0)), T(P(vx2, vy2, 0)), T(P(vx1, vy2, 0))], fill="#9fd0ea", col=BLU, sw=1)
    if spaccato:   # pavimento della casa
        S.poly([T(P(*p)) for p in [(TP, Y_MS[1], 0), (X_EST[0], Y_MS[1], 0), (X_EST[0], Y_MN[0], 0), (TP, Y_MN[0], 0)]],
               fill="#e9dcc3", col="#b9a988", sw=0.8)
    for d, pts, fill, op in facce:
        q = [T(P(*p)) for p in pts]
        extra = 'fill-opacity="%.2f"' % op if op < 1 else ""
        S.poly(q, fill=fill, col=fill if op >= 1 else "none", sw=0.6, extra=extra)
    for (x1, y1, z1, x2, y2, z2, op, tint, vic) in B:
        if vic != "t":
            continue
        yv = y2 if sy > 0 else y1
        xv = x1 if sx < 0 else x2
        for (a, b2) in (((x1, yv, z2), (x2, yv, z2)), ((xv, y1, z2), (xv, y2, z2)), ((x1, yv, z1), (x1, yv, z2)),
                        ((x2, yv, z1), (x2, yv, z2))):
            pa, pb = T(P(*a)), T(P(*b2))
            S.line(pa[0], pa[1], pb[0], pb[1], col="#777", w=0.8, dash="4 3")
    return lambda x, y, z: T(P(x, y, z))


def fig_3d():
    k = 34
    S = SVG(1400, 1520)

    def etich(T, x, y, z, s, dx=0, dy=0, col=NERO, size=13):
        p = T(x, y, z)
        S.text(p[0] + dx, p[1] + dy, s, size, col=col, weight="bold", halo=True)
    # 1) da sud-est: A = 215 gradi (in alto a sinistra della pianta)
    T = disegna_3d(S, 700, 400, k, 215, 48, False)
    S.text(30, 40, "1. I volumi visti da sud-est (dall'angolo in alto a sinistra della pianta): patii a sud davanti", 18, anchor="start", weight="bold")
    etich(T, 10.0, 9.8, Z_TETTO + 0.1, "soggiorno + studio, tetto +6,20", dy=-10)
    etich(T, 5.0, 6.1, Z_TERR + 0.1, "terrazzo +3,00 (sopra camera 1, bagno, cucina)", dy=-4)
    etich(T, 14.6, 1.2, 0.2, "patio privato con la vasca")
    etich(T, 6.33, 2.6, 0.2, "stenditoio")
    etich(T, 2.2, 2.6, 0.2, "patio cam. 1", size=12)
    # 2) spaccato da nord-est
    T2 = disegna_3d(S, 700, 1140, k, -35, 48, True)
    S.text(30, 790, "2. Spaccato da nord-est: tetto tolto e muri alti tagliati a +4,20, per vedere lo studio, la scala e la doppia altezza", 18, anchor="start", weight="bold")
    etich(T2, 2.9, 9.9, Z_LOFT + 0.1, "STUDIO (loft) +3,00", col="#000")
    etich(T2, 12.2, 10.6, 0.1, "SOGGIORNO ±0,00 (doppia altezza)")
    etich(T2, 7.4, 10.0, 0.3, "scala a U", size=12)
    etich(T2, 2.6, 12.65, 1.0, "portico", dy=10)
    etich(T2, 13.0, 15.4, 0.2, "patio d'ingresso")
    etich(T2, 6.33, 15.6, 0.2, "garage")
    etich(T2, 2.2, 15.6, 0.2, "patio cam. 2", size=12)
    etich(T2, 5.0, 6.2, Z_TERR + 0.1, "terrazzo +3,00", size=12)
    S.text(30, 1500, "Muri di cinta verso chi guarda resi trasparenti (tratteggio). Azzurro = vetri e parapetti in vetro h 1,00. Altezze: recinto 3,50, muretti 2,00.",
           14, anchor="start")
    S.save(OUT + PRE + "5-vista-3d.svg")


# ---------------------------------------------------------------------------------------------
# PDF A4 in scala 1:100 esatta
# ---------------------------------------------------------------------------------------------
def pdf_1_100():
    k = 10.0                    # mm per metro
    Wmm, Hmm = 200.0, 287.0
    ox, oy = 15.0, 42.0
    S = SVG(Wmm, Hmm)
    f = Foglio(S, ox, oy, k)
    disegna_pianta(f, stampa=True)
    nord(S, 190.0, 262.0, 3.2)
    S.rect(2, 2, 104, 17, col=NERO, sw=0.25)
    S.text(4, 7.5, "Nadia Dell'Abate", 3.4, anchor="start", weight="bold")
    S.text(4, 12.5, "Fondamenti di composizione architettonica, canale 1", 2.9, anchor="start")
    S.text(4, 16.8, "A.A. 2026-27 — esercizio 5", 2.6, anchor="start")
    S.text(198, 7, "Nuova casa Gaspar — pianta del piano terra", 3.4, anchor="end", weight="bold")
    S.text(198, 12, "pianta quotata, misure in metri, sud in alto", 2.9, anchor="end")
    S.text(198, 17, "scala 1:100 — stampare al 100%", 3.0, anchor="end", col=ROSSO, weight="bold")
    bx, by = 15.0, 262.0
    for i in range(5):
        S.rect(bx + i * 10, by, 10, 2.5, fill=NERO if i % 2 == 0 else "white", col=NERO, sw=0.2)
    for i in range(6):
        S.text(bx + i * 10, by + 6.5, "%d" % i, 2.6)
    S.text(bx + 55, by + 2.5, "5 m (= 5 cm sul foglio: controlla col righello)", 2.6, anchor="start")
    S.text(bx, 274, "Muri neri tagliati a 1,20 · grigi = muretti h 2,00 con passaggi da 0,80 · fondo beige = pieno a terra (casa + portico) 108,18 m² · vuoto 215,82 m²",
           2.3, anchor="start")
    S.text(bx, 278.5, "Scala: intera sotto il taglio, tratteggiata sopra; 17 alzate da 17,6 cm · rosso = tracce delle sezioni A-A e B-B",
           2.3, anchor="start")
    svgp = SCR + PRE + "pianta-1-100.svg"
    S.save(svgp, w_attr="200mm", h_attr="287mm")
    html = SCR + "pianta-1-100.html"
    with open(svgp) as fh:
        svg = fh.read()
    with open(html, "w") as fh:
        fh.write('<!doctype html><html><head><meta charset="utf-8"><title>PRONTO</title><style>'
                 '@page { size: A4 portrait; margin: 0; } html, body { margin: 0; padding: 0; background: white; }'
                 'body { width: 210mm; } .foglio { width: 210mm; height: 296mm; padding: 5mm; box-sizing: border-box; overflow: hidden; }'
                 'svg { display: block; }</style></head><body><div class="foglio">' + svg + '</div></body></html>')
    print("scritto", html)


if __name__ == "__main__":
    c = conti()
    print("pieno %.2f  vuoto %.2f  (somma dei vuoti %.2f)  studio %.2f  portico %.2f" %
          (c["pieno"], c["vuoto"], c["somma"], c["studio"], c["portico"]))
    for n, a in c["patii"].items():
        print("  %-30s %6.2f" % (n, a))
    print("  muretti %.2f  recinto %.2f (di cui nel pieno %.2f)" % (c["muretti"], c["cinta"], c["cinta_pieno"]))
    tot = 0
    for n, t in AMB:
        print("%-20s %.2f × %.2f = %6.2f" % (n, t[2] - t[0], t[3] - t[1], ra(t)))
        tot += ra(t)
    print("totale ambienti %.2f" % tot)
    # controlli
    assert abs(c["vuoto"] - c["somma"]) < 0.02, "pieno + vuoto non fa 324"
    assert abs(c["pieno"] - 108) < 0.5, "pieno lontano da 108"
    assert c["studio"] >= 27.0, "studio sotto 27 m²"
    assert abs(N_ALZ * ALZ - 3.00) < 1e-9 and 0.62 <= 2 * ALZ + PED <= 0.64
    assert abs((Y_R1[1] - Y_R1[0]) - (N1 - 1) * PED) < 1e-9 and abs(Y_R1[1] - Y_R1[0] - 2.24) < 1e-9
    assert abs((Y_R2[1] - Y_R2[0]) - 1.96) < 1e-9
    assert abs(Y_PIAN[1] - Y_SOG[1]) < 1e-9 and abs(R1[1] - R2[0] - 2.00) < 1e-9
    # le misure si chiudono: catene della pianta
    assert abs(0.27 + 0.64 + 3.60 + 0.12 + 2.25 + 0.12 + 2.98 + 0.30 + 5.25 + 0.30 + 2.17 - 18) < 1e-9
    assert abs(0.27 + 4.81 + 0.30 + 2.82 + 0.12 + 2.45 + 0.30 + 1.58 + 5.08 + 0.27 - 18) < 1e-9
    assert abs(5.08 + 2.10 + 0.30 + 4.87 + 0.30 + 5.35 - 18) < 1e-9
    assert abs(0.27 + 3.85 + 0.27 + 0.55 + 2.80 + 0.54 + 0.27 + 5.65 + 1.00 + 2.53 + 0.27 - 18) < 1e-9
    assert abs(2.95 + 1.00 + 1.00 + 2.00 + 0.50 + 2.00 + 0.25 - 9.70) < 1e-9
    assert abs(0.50 + 2.00 + 0.50 + 2.00 + 0.25 - (X_EST[0] - X_CW[1])) < 1e-9
    assert abs(0.30 + 0.91 + 1.00 + 1.96 + 1.00 + 0.30 - (Y_MN[1] - Y_MS[0])) < 1e-9
    fig_pianta_terra()
    fig_pianta_loft()
    fig_sezione_A()
    fig_sezione_B()
    fig_3d()
    pdf_1_100()
