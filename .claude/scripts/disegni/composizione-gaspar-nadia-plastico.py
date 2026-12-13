#!/usr/bin/env python3
"""Esercizio 5 di composizione: il PLASTICO 1:100 della nuova casa Gaspar di Nadia (13/12/2026).
Pezzi in cartonlegno da 2 mm (muri, solaio, tetto, scala) su un foglio 70 x 50, base in Poliplat,
parapetti in acetato. Esce lo schema di taglio del foglio, i pezzi quotati e i passi del montaggio in 3D.

Uso: "$HOME/Library/Application Support/sbobine-whisper/.venv/bin/python" -I composizione-gaspar-nadia-plastico.py
(serve numpy + PIL per i passi in PNG)

Coordinate come nella pianta (composizione-gaspar-nadia.py): metri = cm sul plastico, x dal filo est
(a sinistra) verso ovest, y dal filo sud (in alto) verso nord, z dal pavimento.
Regola dello spessore: il cartonlegno e' spesso 0,2 (20 cm in scala), i muri veri 0,27-0,30. La faccia
verso fuori (verso il patio o fuori dal recinto) resta al suo posto, la stanza diventa un po' piu' larga.
I tramezzi (0,12) e i muretti stanno a cavallo del loro asse.
"""
import importlib.util
import math
import os

QUI = os.path.dirname(os.path.abspath(__file__))


def carica(nome, file):
    spec = importlib.util.spec_from_file_location(nome, os.path.join(QUI, file))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


A = carica("aalto", "composizione-muuratsalo.py")       # Pezzo, tacche, pezzi_quotati, _txt
G = carica("gaspar", "composizione-gaspar-nadia.py")    # misure della casa

OUT = G.OUT
VER = "v1"
PRE = "gaspar-nadia-plastico-%s-" % VER
T = 0.2                 # cartonlegno
T_BASE = 0.5            # Poliplat della base
T_VETRO = 0.05          # acetato
FONT = A.FONT
num = A.num

# linee del plastico (faccia verso fuori ferma, spessore 0,2)
XC = T                                  # faccia interna del recinto est
YS_IN = G.Y_SUD[0] + T                  # 5,28 faccia interna del muro sud del blocco basso
XCW = G.X_CW[1] - T                     # 10,08 faccia interna del muro della cucina
YMS = G.Y_MS[0]                         # 7,18 faccia sud del muro sud di soggiorno e studio
YMN = G.Y_MN[1] - T                     # 12,45 faccia interna del muro nord
XE = G.X_EST[1] - T                     # 15,63 faccia interna del muro ovest del soggiorno
XM = G.X_SOG[0] - T                     # 5,63 muro sotto il bordo dello studio (faccia sul soggiorno a 5,83)
YMP = G.Y_MP[1] - T                     # 10,87 muro camera 2 / wc sul portico (faccia sul portico a 11,07)
Z_SOL = G.H_INT                         # 2,80 sotto il solaio
Z_SOP = G.Z_LOFT                        # 3,00 sopra il solaio (terrazzo e studio)
Z_MURI = G.Z_SOFF                       # 6,00 i muri alti arrivano sotto il tetto
Z_TETTO = G.Z_TETTO                     # 6,20


def asse(a, b):
    """Tramezzo o muretto a cavallo dell'asse tra a e b: restituisce (inizio, fine) spesso T."""
    c = (a + b) / 2
    return c - T / 2, c + T / 2


def pezzo(cod, nome, passo, kind, x0, y0, forma, buchi=(), porte=(), nota="", t=T, z0=0.0, mat="cartonlegno"):
    p = A.Pezzo(cod, nome, kind, passo, x0=x0, y0=y0, forma=[tuple(q) for q in forma], buchi=list(buchi), nota=nota)
    p.porte = list(porte)
    p.t, p.z0, p.mat = t, z0, mat
    p.poliplat = mat == "cartonlegno"
    return p


def muro(cod, nome, passo, kind, a1, a2, c0, h, porte=(), finestre=(), alto=None, nota="", z0=0.0, t=T, mat="cartonlegno"):
    """Muro da a1 a a2 (x se kind 'x', y se kind 'y'), faccia a c0, alto h.
    porte (a, b, h) partono dal pavimento e diventano tacche; finestre (a, b, z1, z2) sono buchi.
    alto: bordo superiore da u = L a u = 0, se non e' dritto."""
    L = a2 - a1
    porte = sorted((a - a1, b - a1, hh) for a, b, hh in porte)
    fondo = []
    for u1, u2, hh in porte:
        if u1 <= 1e-9:
            fondo += [(0, hh), (u2, hh), (u2, 0)]
        else:
            fondo += [(u1, 0), (u1, hh), (u2, hh), (u2, 0)]
    if not porte or porte[0][0] > 1e-9:
        fondo = [(0, 0)] + fondo
    fondo.append((L, 0))
    top = alto or [(L, h), (0, h)]
    forma = fondo + top
    if porte and porte[0][0] <= 1e-9:   # la tacca all'inizio chiude il contorno sul fianco sinistro
        pass
    buchi = [(a - a1, z1, b - a1, z2) for a, b, z1, z2 in finestre]
    pt = [(u1, 0, u2, hh) for u1, u2, hh in porte]
    x0, y0 = (a1, c0) if kind == "x" else (c0, a1)
    return pezzo(cod, nome, passo, kind, x0, y0, forma, buchi, pt, nota, t=t, z0=z0, mat=mat)


def muro_alto_con_studio(cod, nome, c0, porte=(), aperture_studio=(), finestre=()):
    """Muro sud o nord di soggiorno e studio: da XC a 15,83, alto fino a 6,00. Dove c'e' lo studio
    (da XC a XM) il muro parte da +3,00, sopra il solaio; dove c'e' il soggiorno parte da terra.
    aperture_studio (a, b, z2): portafinestra che parte dal pavimento dello studio (tacca)."""
    a1, a2 = XC, G.X_EST[1]
    L, uS = a2 - a1, XM - a1
    f = [(uS, 0)]
    pt = []
    for a, b, hh in sorted(porte):
        u1, u2 = a - a1, b - a1
        f += [(u1, 0), (u1, hh), (u2, hh), (u2, 0)]
        pt.append((u1, 0, u2, hh))
    f += [(L, 0), (L, Z_MURI), (0, Z_MURI), (0, Z_SOP)]
    for a, b, z2 in aperture_studio:
        u1, u2 = a - a1, b - a1
        f += [(u1, Z_SOP), (u1, z2), (u2, z2), (u2, Z_SOP)]
        pt.append((u1, Z_SOP, u2, z2))
    f += [(uS, Z_SOP)]
    buchi = [(a - a1, z1, b - a1, z2) for a, b, z1, z2 in finestre]
    return pezzo(cod, nome, 6, "x", a1, c0, f, buchi, pt)


def piano(cod, nome, passo, pts3, forma, t=T, mat="cartonlegno", nota=""):
    """Lastra: pts3 = vertici 3D della faccia di sotto; forma = il pezzo piatto (u, v)."""
    p = A.Pezzo(cod, nome, "piano", passo, d3=pts3, forma=[tuple(q) for q in forma], nota=nota)
    p.porte, p.t, p.z0, p.mat = [], t, 0.0, mat
    p.poliplat = mat == "cartonlegno"
    return p


def pezzi():
    P = []
    L = G.L
    # --- 1. la base (Poliplat)
    P.append(piano("G01", "Base (Poliplat 5 mm)", 1, [(0, 0, -T_BASE), (L, 0, -T_BASE), (L, L, -T_BASE), (0, L, -T_BASE)],
                   A.rett(L, L), t=T_BASE, mat="poliplat"))
    # --- 2. il recinto: sud e nord da angolo ad angolo, est e ovest tra i due
    P.append(muro("G02", "Muro di cinta sud", 2, "x", 0, L, 0, G.H_CINTA))
    P.append(muro("G03", "Muro di cinta nord (cancello e porta)", 2, "x", 0, L, L - T, G.H_CINTA,
                  porte=[(4.94, 7.74, G.H_AP), (14.20, 15.20, G.H_AP)]))
    # est: alto 3,50, ma dove c'e' lo studio (da 7,18 a 12,65) sale fino sotto il tetto
    a1, a2 = T, L - T
    u1, u2 = YMS - a1, G.Y_MN[1] - a1
    P.append(muro("G04", "Muro di cinta est (sale dove c'è lo studio)", 2, "y", a1, a2, 0, G.H_CINTA,
                  alto=[(a2 - a1, G.H_CINTA), (u2, G.H_CINTA), (u2, Z_MURI), (u1, Z_MURI), (u1, G.H_CINTA), (0, G.H_CINTA)]))
    P.append(muro("G05", "Muro di cinta ovest", 2, "y", T, L - T, L - T, G.H_CINTA))
    # --- 6. i muri alti di soggiorno e studio (arrivano sotto il tetto, a 6,00): si montano dopo il solaio,
    #        perche' dove c'e' lo studio ci stanno sopra
    P.append(muro_alto_con_studio("G17", "Muro sud di soggiorno e studio", YMS,
                                  porte=[(7.49, 9.49, 2.40), (10.78, 12.78, G.H_AP), (13.28, 15.28, G.H_AP)],
                                  aperture_studio=[(1.78, 3.78, 5.40)]))
    P.append(muro_alto_con_studio("G18", "Muro nord di soggiorno e studio", YMN,
                                  porte=[(8.78, 9.78, G.H_AP), (10.78, 12.78, G.H_AP), (13.28, 15.28, G.H_AP)],
                                  finestre=[(1.78, 3.78, 4.00, 5.50)]))
    P.append(muro("G19", "Muro ovest del soggiorno (vetrata)", 6, "y", YMS + T, YMN, XE, Z_MURI,
                  porte=[(8.915, 10.915, G.H_AP)]))
    # --- 3. il blocco basso (camera 1, bagno, cucina): muri pieni fino a 3,50, come il recinto
    P.append(muro("G06", "Muro sud del blocco basso", 3, "x", XC, G.X_CW[1], G.Y_SUD[0], G.H_BASSO,
                  porte=[(2.11, 3.31, G.H_AP), (7.24, 8.04, G.H_AP)],
                  finestre=[(5.25, 6.25, 1.60, 2.20), (8.77, 9.77, 1.00, 2.20)]))
    P.append(muro("G07", "Muro ovest della cucina", 3, "y", YS_IN, YMS, XCW, G.H_BASSO))
    # --- 4. le pareti interne, sotto il solaio (2,80)
    P.append(muro("G08", "Muro sotto il bordo dello studio (passaggio)", 4, "y", YMS + T, YMN, XM, Z_SOP,
                  porte=[(YMS + T, 8.30, Z_SOL)],
                  nota="Alto 3,0: arriva al pavimento dello studio, il solaio gli si appoggia contro."))
    P.append(muro("G09", "Muro camera 2 e wc sul portico", 4, "x", XC, XM, YMP, Z_SOL,
                  porte=[(2.11, 3.31, G.H_AP)], finestre=[(4.80, 5.40, 1.60, 2.20)]))
    t1 = asse(*G.X_T1)
    P.append(muro("G10", "Parete camere / bagno, disimpegno e wc (2 porte)", 4, "y", YS_IN, YMP, t1[0], Z_SOL,
                  porte=[(7.35, 8.15, G.H_PORTA), (8.37, 9.17, G.H_PORTA)]))
    t2 = asse(*G.X_T2)
    P.append(muro("G11", "Parete bagno / cucina", 4, "y", YS_IN, YMS, t2[0], Z_SOL))
    t3 = asse(*G.Y_T3)
    P.append(muro("G12", "Parete camera 1 / camera 2", 4, "x", XC, t1[0], t3[0], Z_SOL))
    t4 = asse(*G.Y_T4)
    P.append(muro("G13", "Parete bagno / disimpegno (porta)", 4, "x", t1[1], XM, t4[0], Z_SOL,
                  porte=[(t1[1], t1[1] + 0.80, G.H_PORTA)]))
    t5 = asse(*G.Y_T5)
    P.append(muro("G14", "Parete disimpegno / wc (porta)", 4, "x", t1[1], XM, t5[0], Z_SOL,
                  porte=[(t1[1], t1[1] + 0.80, G.H_PORTA)]))
    P.append(muro("G15", "Pilastro del portico", 4, "x", G.PIL[0], G.PIL[2], YMN, Z_SOL))
    # --- 5. il solaio a +2,80: pavimento del terrazzo e dello studio, tetto del portico (un pezzo a L)
    sol = [(XC, YS_IN), (XCW, YS_IN), (XCW, YMS), (XM, YMS), (XM, G.Y_MN[1]), (XC, G.Y_MN[1])]
    P.append(piano("G16", "Solaio: terrazzo, studio e portico (a L)", 5, [(x, y, Z_SOL) for x, y in sol],
                   [(round(x - XC, 3), round(y - YS_IN, 3)) for x, y in sol]))
    # --- 7. la scala: pianerottoli e rampe (lastre inclinate)
    zp = G.Z_PIAN - T                                     # sotto il pianerottolo intermedio
    P.append(piano("G20", "Pianerottolo intermedio", 7,
                   [(G.R2[0], G.Y_PIAN[0], zp), (G.R1[1], G.Y_PIAN[0], zp), (G.R1[1], YMN, zp), (G.R2[0], YMN, zp)],
                   A.rett(round(G.R1[1] - G.R2[0], 2), round(YMN - G.Y_PIAN[0], 2))))
    l1 = math.hypot(G.Y_PIAN[0] - G.Y_R1[0], zp)
    P.append(piano("G21", "Prima rampa", 7,
                   [(G.R1[0], G.Y_R1[0], 0), (G.R1[1], G.Y_R1[0], 0), (G.R1[1], G.Y_PIAN[0], zp), (G.R1[0], G.Y_PIAN[0], zp)],
                   A.rett(round(l1, 2), 0.90)))
    l2 = math.hypot(G.Y_PIAN[0] - G.Y_ARR[1], Z_SOL - zp)
    P.append(piano("G22", "Seconda rampa", 7,
                   [(G.R2[0], G.Y_ARR[1], Z_SOL), (G.R2[1], G.Y_ARR[1], Z_SOL), (G.R2[1], G.Y_PIAN[0], zp), (G.R2[0], G.Y_PIAN[0], zp)],
                   A.rett(round(l2, 2), 0.90)))
    P.append(piano("G23", "Pianerottolo d'arrivo", 7,
                   [(G.R2[0], G.Y_ARR[0], Z_SOL), (G.R2[1], G.Y_ARR[0], Z_SOL), (G.R2[1], G.Y_ARR[1], Z_SOL), (G.R2[0], G.Y_ARR[1], Z_SOL)],
                   A.rett(0.90, 1.00)))
    # --- 8. i parapetti in vetro (acetato), alti 0,5 sopra i muri del terrazzo e 1,0 sul bordo dello studio
    hv = G.H_PAR_TERR - G.H_BASSO
    ys = G.Y_SUD[0] + T / 2 - T_VETRO / 2
    P.append(muro("A1", "Vetro sud del terrazzo", 8, "x", 0, G.X_CW[1], ys, hv, z0=G.H_BASSO, t=T_VETRO, mat="acetato"))
    P.append(muro("A2", "Vetro ovest del terrazzo (sopra la cucina)", 8, "y", YS_IN, YMS, XCW + T / 2 - T_VETRO / 2, hv,
                  z0=G.H_BASSO, t=T_VETRO, mat="acetato"))
    P.append(muro("A3", "Vetro est del terrazzo (sopra il recinto)", 8, "y", YS_IN, YMS, T / 2 - T_VETRO / 2, hv,
                  z0=G.H_BASSO, t=T_VETRO, mat="acetato"))
    xv = XM + T / 2 - T_VETRO / 2
    P.append(muro("A4", "Vetro del bordo dello studio, verso sud", 8, "y", YMS + T, G.Y_ARR[0], xv, G.H_PARAP,
                  z0=Z_SOP, t=T_VETRO, mat="acetato"))
    P.append(muro("A5", "Vetro del bordo dello studio, verso nord", 8, "y", G.Y_ARR[1], YMN, xv, G.H_PARAP,
                  z0=Z_SOP, t=T_VETRO, mat="acetato"))
    P.append(muro("A6", "Vetro del pianerottolo d'arrivo, lato sud", 8, "x", XM + T, G.R2[1], G.Y_ARR[0] - T_VETRO, G.H_PARAP,
                  z0=Z_SOP, t=T_VETRO, mat="acetato"))
    P.append(muro("A7", "Vetro del pianerottolo d'arrivo, lato ovest", 8, "y", G.Y_ARR[0], G.Y_ARR[1], G.R2[1], G.H_PARAP,
                  z0=Z_SOP, t=T_VETRO, mat="acetato"))
    # --- 9. i muretti e la vasca
    for cod, k in (("G24", "M1"), ("G25", "M3"), ("G26", "M4"), ("G27", "M2")):
        x1, y1, x2, y2 = G.MURETTI[k]
        a = asse(x1, x2)
        y1 = T if abs(y1 - G.TP) < 1e-9 else y1          # i muretti attaccati al recinto arrivano alla sua faccia interna
        y2 = L - T if abs(y2 - (L - G.TP)) < 1e-9 else y2
        if abs(y2 - (L - G.TP - G.PASS)) < 1e-9:          # M2: il passaggio di 0,80 resta 0,80 dalla faccia interna del recinto
            y2 = L - T - G.PASS
        P.append(muro(cod, "Muretto %s" % k, 9, "y", y1, y2, a[0], G.H_MURETTO))
    vx1, vy1, vx2, vy2 = G.VASCA
    P.append(piano("VA", "Vasca (cartoncino azzurro)", 9, [(vx1, vy1, 0), (vx2, vy1, 0), (vx2, vy2, 0), (vx1, vy2, 0)],
                   A.rett(vx2 - vx1, vy2 - vy1), t=0.03, mat="cartoncino"))
    # --- 10. il tetto: coperchio sopra recinto est, muri sud, nord e ovest
    tt = [(0, YMS), (G.X_EST[1], YMS), (G.X_EST[1], G.Y_MN[1]), (0, G.Y_MN[1])]
    P.append(piano("G28", "Tetto di soggiorno e studio", 10, [(x, y, Z_MURI) for x, y in tt], A.rett(G.X_EST[1], G.Y_MN[1] - YMS)))
    return P


# =====================================================================================
# 3D: facce dei pezzi (spessore per pezzo) e vista a z-buffer
# =====================================================================================
def facce(p):
    z0 = getattr(p, "z0", 0.0)
    t = getattr(p, "t", T)
    if p.kind == "piano":
        bot = [tuple(v) for v in p.d3]
        top = [(x, y, z + t) for x, y, z in bot]
        out = [(top, [], (0, 0, 1)), (bot[::-1], [], (0, 0, -1))]
        n = len(bot)
        for i in range(n):
            a, b = bot[i], bot[(i + 1) % n]
            q = [a, b, (b[0], b[1], b[2] + t), (a[0], a[1], a[2] + t)]
            nx, ny = b[1] - a[1], -(b[0] - a[0])
            l = math.hypot(nx, ny) or 1
            out.append((q, [], (nx / l, ny / l, 0)))
        return out
    if p.kind == "x":
        f = lambda u, v, s: (p.x0 + u, p.y0 + s, z0 + v)
        n1, n2 = (0, -1, 0), (0, 1, 0)
    else:
        f = lambda u, v, s: (p.x0 + s, p.y0 + u, z0 + v)
        n1, n2 = (-1, 0, 0), (1, 0, 0)
    forma = p.piatto()
    hb = lambda s: [[f(u1, v1, s), f(u2, v1, s), f(u2, v2, s), f(u1, v2, s)] for u1, v1, u2, v2 in p.buchi]
    out = [([f(u, v, 0) for u, v in forma], hb(0), n1), ([f(u, v, t) for u, v in forma], hb(t), n2)]
    n = len(forma)
    for i in range(n):
        (u1, v1), (u2, v2) = forma[i], forma[(i + 1) % n]
        q = [f(u1, v1, 0), f(u2, v2, 0), f(u2, v2, t), f(u1, v1, t)]
        nu, nv = v2 - v1, -(u2 - u1)
        l = math.hypot(nu, nv) or 1
        out.append((q, [], (nu / l, 0, nv / l) if p.kind == "x" else (0, nu / l, nv / l)))
    # i lati delle finestre
    for u1, v1, u2, v2 in p.buchi:
        for (a, b, c, d, nn) in (((u1, v1), (u2, v1), None, None, (0, 1)), ((u1, v2), (u2, v2), None, None, (0, -1)),
                                 ((u1, v1), (u1, v2), None, None, (1, 0)), ((u2, v1), (u2, v2), None, None, (-1, 0))):
            q = [f(a[0], a[1], 0), f(b[0], b[1], 0), f(b[0], b[1], t), f(a[0], a[1], t)]
            out.append((q, [], (nn[0], 0, nn[1]) if p.kind == "x" else (0, nn[0], nn[1])))
    return out


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def norm(v):
    l = math.sqrt(dot(v, v))
    return tuple(c / l for c in v)


# vista dall'alto da sud-ovest (x verso ovest, y verso nord: chi guarda sta a x grande e y piccola)
VIEW = norm((0.80, -0.95, 1.55))
_R = norm((VIEW[1], -VIEW[0], 0))
_U = (_R[1] * VIEW[2] - _R[2] * VIEW[1], _R[2] * VIEW[0] - _R[0] * VIEW[2], _R[0] * VIEW[1] - _R[1] * VIEW[0])
LUCE = norm((0.5, -0.4, 0.9))


def proj(p):
    return dot(p, _R), -dot(p, _U)


COLORI = {"cartonlegno": ((236, 236, 236), (232, 96, 96)), "poliplat": ((225, 225, 225), (232, 96, 96)),
          "acetato": ((176, 212, 236), (90, 160, 225)), "cartoncino": ((150, 196, 226), (90, 150, 225))}


# nei passi in cui si lavora dentro la casa, i muri davanti non si disegnano (si vede dentro)
NASCOSTI = {4: ("G02", "G06"), 7: ("G02", "G05", "G17", "G19")}


def vista3d_png(tutti, passo, titolo, path, scala=40, ss=2):
    import numpy as np
    from PIL import Image, ImageDraw, ImageFont
    facc = []
    via = NASCOSTI.get(passo, ())
    for p in tutti:
        if p.passo > passo or p.cod in via:
            continue
        for verts, buchi, n in facce(p):
            if dot(n, VIEW) <= 1e-6:
                continue
            luce = 0.6 + 0.4 * max(0, dot(n, LUCE))
            facc.append((verts, buchi, p.passo == passo, luce, p.cod, p.mat))
    pts = [proj(v) for f in facc for v in f[0]]
    minx, maxx = min(a for a, _ in pts), max(a for a, _ in pts)
    miny, maxy = min(b for _, b in pts), max(b for _, b in pts)
    k = scala * ss
    ox, oy = 30 * ss, 80 * ss
    W, H = int((maxx - minx) * k + 60 * ss), int((maxy - miny) * k + 110 * ss)
    tr = lambda q: ((q[0] - minx) * k + ox, (q[1] - miny) * k + oy)
    zbuf = np.full((H, W), -1e9)
    ids = np.full((H, W), -1, dtype=np.int32)
    col = np.full((H, W, 3), 255, dtype=np.uint8)
    yy, xx = np.mgrid[0:H, 0:W]
    for i, (verts, buchi, nuovo, luce, cod, mat) in enumerate(facc):
        poly = [tr(proj(v)) for v in verts]
        x0, x1 = int(max(0, min(a for a, _ in poly))), int(min(W - 1, max(a for a, _ in poly) + 1))
        y0, y1 = int(max(0, min(b for _, b in poly))), int(min(H - 1, max(b for _, b in poly) + 1))
        if x1 <= x0 or y1 <= y0:
            continue
        m = Image.new("L", (x1 - x0 + 1, y1 - y0 + 1), 0)
        d = ImageDraw.Draw(m)
        d.polygon([(a - x0, b - y0) for a, b in poly], fill=1)
        for b in buchi:
            d.polygon([(a - x0, c - y0) for a, c in (tr(proj(v)) for v in b)], fill=0)
        mask = np.array(m, dtype=bool)
        X = (xx[y0:y1 + 1, x0:x1 + 1] - ox) / k + minx
        Y = (yy[y0:y1 + 1, x0:x1 + 1] - oy) / k + miny
        nv = (sum((verts[j][1] - verts[(j + 1) % len(verts)][1]) * (verts[j][2] + verts[(j + 1) % len(verts)][2]) for j in range(len(verts))),
              sum((verts[j][2] - verts[(j + 1) % len(verts)][2]) * (verts[j][0] + verts[(j + 1) % len(verts)][0]) for j in range(len(verts))),
              sum((verts[j][0] - verts[(j + 1) % len(verts)][0]) * (verts[j][1] + verts[(j + 1) % len(verts)][1]) for j in range(len(verts))))
        if abs(dot(nv, VIEW)) < 1e-9:
            continue
        c = dot(nv, verts[0])
        t = (c - X * dot(nv, _R) + Y * dot(nv, _U)) / dot(nv, VIEW)
        zb = zbuf[y0:y1 + 1, x0:x1 + 1]
        ok = mask & (t > zb + 1e-4)
        zb[ok] = t[ok]
        ids[y0:y1 + 1, x0:x1 + 1][ok] = i
        base = COLORI[mat][1 if nuovo else 0]
        col[y0:y1 + 1, x0:x1 + 1][ok] = [int(cc * luce) for cc in base]
    e = np.zeros((H, W), dtype=bool)
    e[:, 1:] |= ids[:, 1:] != ids[:, :-1]
    e[1:, :] |= ids[1:, :] != ids[:-1, :]
    e2 = e.copy()
    e2[:, 1:] |= e[:, :-1]
    e2[1:, :] |= e[:-1, :]
    col[e2] = (85, 85, 85)
    im = Image.fromarray(col).resize((W // ss, H // ss), Image.LANCZOS)
    d = ImageDraw.Draw(im)
    try:
        fb = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 28, index=1)
        fn = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 19)
        fl = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 19, index=1)
    except OSError:
        fb = fn = fl = ImageFont.load_default()
    d.text((20, 16), titolo, fill=(51, 51, 51), font=fb)
    d.text((im.width - 20, 22), "vista da sud-ovest", fill=(85, 85, 85), font=fn, anchor="ra")
    if via:
        d.text((20, 52), "per far vedere dentro non sono disegnati " + ", ".join(via[:-1]) + " e " + via[-1] + " (già incollati)",
               fill=(85, 85, 85), font=fn)
    # etichette dei pezzi nuovi, al centro della parte che si vede
    for cod in sorted({f[4] for f in facc if f[2]}):
        sel = np.isin(ids, [i for i, f in enumerate(facc) if f[4] == cod])
        if sel.sum() < 30:
            continue
        ys_, xs_ = np.nonzero(sel)
        d.text((xs_.mean() / ss, ys_.mean() / ss), cod, fill=(122, 0, 0), font=fl, anchor="mm", stroke_width=3,
               stroke_fill=(255, 255, 255))
    im.save(path, optimize=True)


A_MOD = A


def pezzi_quotati(P, path, codici=None, colore=("#f6c9c9", None)):
    AA = A_MOD
    """I pezzi con finestre, porte o bordo inclinato, ognuno con le sue quote, come in pianta."""
    codici = codici or ["M02", "M10", "M04", "M09", "M03", "M06", "M07", "M25", "M26", "M11", "M32", "M36"]
    colore = (colore[0], colore[1] or AA.ROSSO)
    sel = [p for c in codici for p in P if p.cod == c]
    s = 34.0
    col_w = 640
    out_parti = []
    x0, y0, riga_h, colonna = 0, 70, 0, 0
    pos = []
    for p in sel:
        w, h = p.bbox()
        pw, ph = w * s + 130, h * s + 120
        if colonna == 1 and pw > col_w:
            colonna, x0, y0 = 0, 0, y0 + riga_h
            riga_h = 0
        pos.append((p, x0 + 70, y0 + 40, pw, ph))
        riga_h = max(riga_h, ph)
        if pw > col_w or colonna == 1:
            colonna, x0, y0, riga_h = 0, 0, y0 + riga_h, 0
        else:
            colonna, x0 = 1, col_w
    W = 2 * col_w + 40
    H = y0 + riga_h + 30
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.0f} {H:.0f}" width="{W:.0f}" height="{H:.0f}">',
           '<rect width="100%" height="100%" fill="#ffffff"/>',
           f'<text x="16" y="30" {FONT} font-size="20" font-weight="bold" fill="#333">I pezzi con porte, finestre o gradini (misure in cm)</text>',
           f'<text x="16" y="54" {FONT} font-size="14" fill="#555">Ogni pezzo è disegnato in piedi, come sarà nel plastico: le misure in basso si contano da sinistra, quelle di lato dal basso.</text>']
    for p, px, py, pw, ph in pos:
        w, h = p.bbox()
        forma = p.piatto()
        T2 = lambda u, v: (px + u * s, py + 26 + (h - v) * s)
        out.append(f'<text x="{px - 50}" y="{py + 6}" {FONT} font-size="15" font-weight="bold" fill="#7a0000">{p.cod}  {p.nome}</text>')
        d = "M " + " L ".join("%.1f %.1f" % T2(u, v) for u, v in forma) + " Z"
        for u1, v1, u2, v2 in p.buchi:
            d += " M " + " L ".join("%.1f %.1f" % T2(u, v) for u, v in [(u1, v1), (u2, v1), (u2, v2), (u1, v2)]) + " Z"
        out.append(f'<path d="{d}" fill="{colore[0]}" fill-rule="evenodd" stroke="{colore[1]}" stroke-width="1.5"/>')
        # catena orizzontale sotto: bordi del pezzo, delle aperture e degli spigoli in alto
        tutti_b = p.buchi + getattr(p, "porte", [])
        xs = sorted({0.0, round(w, 3)} | {round(a, 3) for b in tutti_b for a in (b[0], b[2])} |
                    {round(u, 3) for u, v in forma if 0 < u < w})
        yq = py + 26 + h * s + 26
        corti = 0
        for a, b in zip(xs, xs[1:]):
            A, B = T2(a, 0)[0], T2(b, 0)[0]
            out.append(f'<line x1="{A:.1f}" y1="{yq}" x2="{B:.1f}" y2="{yq}" stroke="#888" stroke-width="0.8"/>')
            # se il tratto e' corto la misura va sotto la linea, a righe alterne
            if B - A > 24:
                out.append(AA._txt((A + B) / 2, yq - 5, num(b - a), 11, False, AA.BLU))
            else:
                out.append(AA._txt((A + B) / 2, yq + 15 + 13 * (corti % 2), num(b - a), 11, False, AA.BLU))
                corti += 1
        for a in xs:
            A = T2(a, 0)[0]
            out.append(f'<line x1="{A - 4:.1f}" y1="{yq + 4}" x2="{A + 4:.1f}" y2="{yq - 4}" stroke="#333" stroke-width="1.2"/>')
            out.append(f'<line x1="{A:.1f}" y1="{yq - 9}" x2="{A:.1f}" y2="{T2(0, 0)[1] + 4:.1f}" stroke="#bbb" stroke-width="0.6" stroke-dasharray="2,2"/>')
        out.append(AA._txt((T2(0, 0)[0] + T2(w, 0)[0]) / 2, yq + 44, "totale " + num(w), 12, True, "#333"))
        # catena verticale a sinistra: davanzali e architravi, e l'altezza del lato sinistro
        hs = sorted({0.0} | {round(v, 3) for b in tutti_b for v in (b[1], b[3])} |
                    {round(v, 3) for u, v in forma if abs(u) < 1e-6})
        xq = px - 22
        corti = 0
        for a, b in zip(hs, hs[1:]):
            A, B = T2(0, a)[1], T2(0, b)[1]
            out.append(f'<line x1="{xq}" y1="{A:.1f}" x2="{xq}" y2="{B:.1f}" stroke="#888" stroke-width="0.8"/>')
            if A - B > 24:
                out.append(AA._txt(xq - 6, (A + B) / 2, num(b - a), 11, False, AA.BLU, -90))
            else:
                out.append(AA._txt(xq - 8 - 14 * (corti % 2), (A + B) / 2 + 4, num(b - a), 10, False, AA.BLU))
                corti += 1
        for a in hs:
            A = T2(0, a)[1]
            out.append(f'<line x1="{xq - 4}" y1="{A + 4:.1f}" x2="{xq + 4}" y2="{A - 4:.1f}" stroke="#333" stroke-width="1.2"/>')
        # altezze dei vertici in alto (bordo inclinato o a gradino)
        angoli_porte = {(round(q, 3), round(pp[3], 3)) for pp in getattr(p, "porte", []) for q in (pp[0], pp[2])}
        for u, v in forma:
            if v > 0 and (round(u, 3), round(v, 3)) not in angoli_porte:
                X, Y = T2(u, v)
                anchor = "start" if u >= w - 1e-6 else ("end" if u <= 1e-6 else "middle")
                dx = 6 if anchor == "start" else (-6 if anchor == "end" else 0)
                out.append(AA._txt(X + dx, Y - 6, "h " + num(v), 11, True, "#333", anchor=anchor))
    out.append("</svg>")
    with open(path, "w") as fh:
        fh.write("\n".join(out))


# =====================================================================================
# Il foglio di cartonlegno 70 x 50: file di pezzi della stessa altezza, attaccati in alto
# =====================================================================================
FILE = [["G04", "G17", "G18", "G19", "G28"],
        ["G02", "G03", "G05", "G06", "G07", "G12"],
        ["G16", "G08", "G09", "G10", "G11", "G13", "G14", "G15", "G24", "G25", "G26", "G27", "G20", "G23", "G21", "G22"]]


def disposizione(P):
    per = {p.cod: p for p in P}
    posti, y = [], 0.0
    for fila in FILE:
        x, hmax = 0.0, 0.0
        for c in fila:
            p = per[c]
            w, h = p.bbox()
            posti.append((p, x, y, w, h))
            x += w
            hmax = max(hmax, h)
        assert x <= 70 + 1e-9, (fila, x)
        y += hmax
    assert y <= 50
    usati = {p.cod for p, *_ in posti}
    mancano = [p.cod for p in P if p.mat == "cartonlegno" and p.cod not in usati]
    assert not mancano, mancano
    return posti, y


def taglio_foglio(P, path):
    posti, fondo = disposizione(P)
    s = 20.0
    o = (40, 96)
    W, H = 70 * s + 80, 50 * s + 150
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.0f} {H:.0f}" width="{W:.0f}" height="{H:.0f}">',
           '<rect width="100%" height="100%" fill="#ffffff"/>',
           f'<text x="16" y="30" {FONT} font-size="20" font-weight="bold" fill="#333">Il foglio di cartonlegno 70 × 50 cm (2 mm): dove tagliare i pezzi del plastico 1:100 (misure in cm)</text>',
           f'<text x="16" y="54" {FONT} font-size="14" fill="#555">Dentro ogni pezzo: il codice e le misure come sta nel foglio (larghezza × altezza). '
           f'I buchi sono finestre; porte e vetrate sono tacche nel bordo in basso. Il verde avanza.</text>',
           f'<rect x="{o[0]}" y="{o[1]}" width="{70 * s}" height="{50 * s}" fill="#eef5ea" stroke="#333" stroke-width="2"/>']
    for x in range(0, 71, 5):
        out.append(A._txt(o[0] + x * s, o[1] - 10, str(x), 12, False, "#666"))
    for y in range(0, 51, 5):
        out.append(A._txt(o[0] - 8, o[1] + y * s + 4, str(y), 12, False, "#666", anchor="end"))
    for p, X, Y, w, h in posti:
        fn = lambda u, v: (o[0] + (X + u) * s, o[1] + (Y + h - v) * s)
        if p.kind == "piano":      # le lastre si disegnano come in pianta (y verso il basso)
            fn = lambda u, v: (o[0] + (X + u) * s, o[1] + (Y + v) * s)
        d = "M " + " L ".join("%.1f %.1f" % fn(u, v) for u, v in p.piatto()) + " Z"
        for u1, v1, u2, v2 in p.buchi:
            d += " M " + " L ".join("%.1f %.1f" % fn(u, v) for u, v in [(u1, v1), (u2, v1), (u2, v2), (u1, v2)]) + " Z"
        out.append(f'<path d="{d}" fill="#f6c9c9" fill-rule="evenodd" stroke="{A.ROSSO}" stroke-width="1.3"/>')
    for p, X, Y, w, h in posti:
        dims = "%s × %s" % (num(w), num(h))
        cx, cy = o[0] + (X + w / 2) * s, o[1] + (Y + h / 2) * s
        if p.cod == "G16":
            cx, cy = o[0] + (X + 2.7) * s, o[1] + (Y + 4.5) * s
        lw, lh = w * s, h * s
        if p.cod in ("G17", "G18"):
            cx = o[0] + (X + 10.5) * s
        if lw >= len(dims) * 6.2 and lh >= 30:
            out.append(A._txt(cx, cy - 3, p.cod, 13, True))
            out.append(A._txt(cx, cy + 12, dims, 11, False, "#333"))
        elif lh >= len(dims) * 6.2 and lw >= 30:
            out.append(A._txt(cx - 3, cy, p.cod, 13, True, rot=-90))
            out.append(A._txt(cx + 12, cy, dims, 11, False, "#333", -90))
        elif lh > lw:
            out.append(A._txt(cx + 3, cy, p.cod + " " + dims.replace(" ", ""), 7.5, True, rot=-90))
        else:
            out.append(A._txt(cx, cy + 3, p.cod + " " + dims.replace(" ", ""), 7.5, True))
    out.append(A._txt(o[0] + 35 * s, o[1] + 33 * s, "avanza tutta la parte verde: in basso una striscia intera di 70 × %s cm" % num(50 - fondo, 1),
                      18, False, "#4c7a3d"))
    out.append(A._txt(o[0] + 35 * s, o[1] + 33 * s + 24, "(tienila per il plastico 1:50 o per rifare un pezzo che si rompe)", 14, False, "#4c7a3d"))
    out.append(f'<text x="16" y="{o[1] + 50 * s + 30}" {FONT} font-size="14" fill="#555">Tra i pezzi non c\'è spazio: due pezzi vicini hanno la linea di taglio in comune. '
               f'I pezzi della stessa fila stanno attaccati al bordo in alto della fila, così le file si staccano con un taglio lungo.</text>')
    out.append("</svg>")
    with open(path, "w") as fh:
        fh.write("\n".join(out))
    return posti, fondo


TITOLI = {1: "Passo 1: la base", 2: "Passo 2: il recinto", 3: "Passo 3: i muri del blocco basso",
          4: "Passo 4: le pareti interne e il pilastro", 5: "Passo 5: il solaio (terrazzo, studio, portico)",
          6: "Passo 6: i muri alti di soggiorno e studio", 7: "Passo 7: la scala",
          8: "Passo 8: i parapetti in vetro", 9: "Passo 9: i muretti e la vasca", 10: "Passo 10: il tetto"}


def controlli(P):
    for p in P:
        w, h = p.bbox()
        for u1, v1, u2, v2 in p.buchi:
            assert 0 <= u1 < u2 <= w and 0 <= v1 < v2 <= h, (p.cod, u1, v1, u2, v2)
    per = {p.cod: p for p in P}
    # il solaio sta sotto il pavimento dello studio e il tetto sopra i muri alti
    assert abs(Z_SOL + T - G.Z_LOFT) < 1e-9 and abs(Z_MURI + T - G.Z_TETTO) < 1e-9
    assert abs(per["G04"].bbox()[1] - Z_MURI) < 1e-9 and abs(per["G17"].bbox()[1] - Z_MURI) < 1e-9


def main():
    P = pezzi()
    controlli(P)
    posti, fondo = taglio_foglio(P, OUT + PRE + "1-taglio-foglio.svg")
    cod = ["G03", "G04", "G06", "G08", "G09", "G10", "G13", "G14", "G17", "G18", "G19"]
    pezzi_quotati(P, OUT + PRE + "2-pezzi-quotati.svg", codici=cod)
    for k, t in TITOLI.items():
        vista3d_png(P, k, t, OUT + PRE + "passo-%02d.png" % k)
    print("fondo delle file: %.2f cm" % fondo)
    visti = set()
    for p in P:
        if p.cod in visti:
            continue
        visti.add(p.cod)
        print("| %s | %s | %s | %s | %d |" % (p.cod, p.nome, p.misura(), p.mat, p.passo))


if __name__ == "__main__":
    main()
