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
VER = "v5"          # v5 (13/12) = porta pedonale di G03 in mezzo ai due limoni; v4 (13/12) = tutte le misure al millimetro, pedata 3 mm; v3 (13/12) = dettaglio ingrandito dei gradini sul foglio; v2 (13/12) = scala gradino per gradino invece delle rampe lisce
PRE = "gaspar-nadia-plastico-%s-" % VER
T = 0.2                 # cartonlegno
T_BASE = 0.5            # Poliplat della base
T_VETRO = 0.05          # acetato
FONT = A.FONT
num = A.num

# linee del plastico (faccia verso fuori ferma, spessore 0,2)
def al_mm(v):
    """Arrotonda al millimetro (0,1 cm), per eccesso dal mezzo millimetro: Nadia taglia al millimetro (13/12)."""
    return math.floor(v * 10 + 0.5 + 1e-6) / 10


XC = T                                  # faccia interna del recinto est
YS_IN = al_mm(G.Y_SUD[0]) + T                  # 5,3 faccia interna del muro sud del blocco basso
XCW = al_mm(G.X_CW[1]) - T                     # 10,1 faccia interna del muro della cucina
YMS = al_mm(G.Y_MS[0])                         # 7,2 faccia sud del muro sud di soggiorno e studio
YMN = al_mm(G.Y_MN[1]) - T                     # 12,5 faccia interna del muro nord
XE = al_mm(G.X_EST[1]) - T                     # 15,6 faccia interna del muro ovest del soggiorno
XM = al_mm(G.X_SOG[0]) - T                     # 5,63 muro sotto il bordo dello studio (faccia sul soggiorno a 5,83)
YMP = al_mm(G.Y_MP[1]) - T                     # 10,87 muro camera 2 / wc sul portico (faccia sul portico a 11,07)
Z_SOL = G.H_INT                         # 2,80 sotto il solaio
Z_SOP = G.Z_LOFT                        # 3,00 sopra il solaio (terrazzo e studio)
Z_MURI = G.Z_SOFF                       # 6,00 i muri alti arrivano sotto il tetto
Z_TETTO = G.Z_TETTO                     # 6,20
# la scala: alzata = spessore del cartonlegno
N_G1, N_G2 = 7, 6                       # gradini delle due rampe (+ pianerottolo, + arrivo = 15 alzate)
Z1 = (N_G1 + 1) * T                     # 1,60 sopra il pianerottolo intermedio
PED1 = PED2 = 0.3                       # pedata 3 mm (la vera e' 28 cm): un numero intero di millimetri
Y_PIAN0 = al_mm(G.Y_PIAN[0])            # 11,4 bordo del pianerottolo intermedio
Y_R1_0 = Y_PIAN0 - N_G1 * PED1          # 9,3 piede della prima rampa
Y_ARR = (Y_PIAN0 - N_G2 * PED2 - 1.0, Y_PIAN0 - N_G2 * PED2)   # 8,6 - 9,6 pianerottolo d'arrivo
R1 = (al_mm(G.R1[0]), al_mm(G.R1[1]))   # 6,9 - 7,8
R2 = (al_mm(G.R2[0]), al_mm(G.R2[1]))   # 5,8 - 6,7
assert abs(Z1 + N_G2 * T + T - G.Z_LOFT) < 1e-9


def asse(a, b):
    """Tramezzo o muretto a cavallo dell'asse tra a e b: restituisce (inizio, fine) spesso T."""
    c = (a + b) / 2
    return al_mm(c - T / 2), al_mm(c - T / 2) + T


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
    if mat == "cartonlegno":           # tutto al millimetro
        a1, a2, c0 = al_mm(a1), al_mm(a2), al_mm(c0)
        porte = [(al_mm(a), al_mm(b), hh) for a, b, hh in porte]
        finestre = [(al_mm(a), al_mm(b), z1, z2) for a, b, z1, z2 in finestre]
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
    a1, a2 = XC, XE + T
    porte = [(al_mm(a), al_mm(b), hh) for a, b, hh in porte]
    aperture_studio = [(al_mm(a), al_mm(b), z2) for a, b, z2 in aperture_studio]
    finestre = [(al_mm(a), al_mm(b), z1, z2) for a, b, z1, z2 in finestre]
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
    pts3 = [(al_mm(x), al_mm(y), z) for x, y, z in pts3]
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
    # porta pedonale larga 1,00 in mezzo tra i due limoni del patio d'ingresso (chiesto da Nadia il 13/12)
    X_PED = (G.ALBERI[1][0] + G.ALBERI[2][0]) / 2
    P.append(muro("G03", "Muro di cinta nord (cancello e porta)", 2, "x", 0, L, L - T, G.H_CINTA,
                  porte=[(4.94, 7.74, G.H_AP), (X_PED - 0.50, X_PED + 0.50, G.H_AP)]))
    # est: alto 3,50, ma dove c'e' lo studio (da 7,18 a 12,65) sale fino sotto il tetto
    a1, a2 = T, L - T
    u1, u2 = YMS - a1, YMN + T - a1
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
                  porte=[(t1[1], t1[1] + 0.70, G.H_PORTA)]))
    t5 = asse(*G.Y_T5)
    P.append(muro("G14", "Parete disimpegno / wc (porta)", 4, "x", t1[1], XM, t5[0], Z_SOL,
                  porte=[(t1[1], t1[1] + 0.70, G.H_PORTA)]))
    P.append(muro("G15", "Pilastro del portico", 4, "x", G.PIL[0], G.PIL[2], YMN, Z_SOL))
    # --- 5. il solaio a +2,80: pavimento del terrazzo e dello studio, tetto del portico (un pezzo a L)
    sol = [(XC, YS_IN), (XCW, YS_IN), (XCW, YMS), (XM, YMS), (XM, YMN + T), (XC, YMN + T)]
    P.append(piano("G16", "Solaio: terrazzo, studio e portico (a L)", 5, [(x, y, Z_SOL) for x, y in sol],
                   [(round(x - XC, 3), round(y - YS_IN, 3)) for x, y in sol]))
    # --- 7. la scala, gradino per gradino (scelta di Nadia, 13/12): ogni gradino e' un rettangolino di
    # cartonlegno, quindi l'alzata e' lo spessore del cartonlegno (2 mm). Ogni gradino e' lungo due pedate:
    # meta' si vede, meta' sta sotto il gradino sopra (e' la parte dove si incolla); l'ultimo va sotto il pianerottolo.
    # 3,00 / 0,2 = 15 alzate invece delle 17 vere: 7 gradini + il pianerottolo intermedio, 6 gradini + l'arrivo.
    P.append(piano("G20", "Pianerottolo intermedio", 7,
                   [(R2[0], Y_PIAN0, Z1 - T), (R1[1], Y_PIAN0, Z1 - T), (R1[1], YMN, Z1 - T), (R2[0], YMN, Z1 - T)],
                   A.rett(round(R1[1] - R2[0], 2), round(YMN - Y_PIAN0, 2))))
    for k in range(N_G1):            # prima rampa: si sale verso nord, dal piede a 9,11
        y = Y_R1_0 + k * PED1
        g = piano("G21", "Gradini della prima rampa (7)", 7,
                  [(R1[0], y, k * T), (R1[1], y, k * T), (R1[1], y + 2 * PED1, k * T), (R1[0], y + 2 * PED1, k * T)],
                  A.rett(0.90, round(2 * PED1, 3)))
        g.foglio = False
        P.append(g)
    for k in range(N_G2):            # seconda rampa: si sale verso sud, dal bordo del pianerottolo (11,35)
        y = Y_PIAN0 - (k + 2) * PED2
        g = piano("G22", "Gradini della seconda rampa (6)", 7,
                  [(R2[0], y, Z1 + k * T), (R2[1], y, Z1 + k * T), (R2[1], y + 2 * PED2, Z1 + k * T), (R2[0], y + 2 * PED2, Z1 + k * T)],
                  A.rett(0.90, round(2 * PED2, 3)))
        g.foglio = False
        P.append(g)
    # sul foglio i gradini si disegnano come una striscia larga 0,9 da tagliare a pezzetti
    for cod, nome, n, ped in (("G21", "Gradini della prima rampa (7)", N_G1, PED1), ("G22", "Gradini della seconda rampa (6)", N_G2, PED2)):
        s = piano(cod, nome, 99, [], A.rett(round(n * 2 * ped, 2), 0.90))
        s.tagli = [round(i * 2 * ped, 3) for i in range(1, n)]
        P.append(s)
    P.append(piano("G23", "Pianerottolo d'arrivo", 7,
                   [(R2[0], Y_ARR[0], Z_SOL), (R2[1], Y_ARR[0], Z_SOL), (R2[1], Y_ARR[1], Z_SOL), (R2[0], Y_ARR[1], Z_SOL)],
                   A.rett(0.90, 1.00)))
    # --- 8. i parapetti in vetro (acetato), alti 0,5 sopra i muri del terrazzo e 1,0 sul bordo dello studio
    hv = G.H_PAR_TERR - G.H_BASSO
    ys = G.Y_SUD[0] + T / 2 - T_VETRO / 2
    P.append(muro("A1", "Vetro sud del terrazzo", 8, "x", 0, XCW + T, ys, hv, z0=G.H_BASSO, t=T_VETRO, mat="acetato"))
    P.append(muro("A2", "Vetro ovest del terrazzo (sopra la cucina)", 8, "y", YS_IN, YMS, XCW + T / 2 - T_VETRO / 2, hv,
                  z0=G.H_BASSO, t=T_VETRO, mat="acetato"))
    P.append(muro("A3", "Vetro est del terrazzo (sopra il recinto)", 8, "y", YS_IN, YMS, T / 2 - T_VETRO / 2, hv,
                  z0=G.H_BASSO, t=T_VETRO, mat="acetato"))
    xv = XM + T / 2 - T_VETRO / 2
    P.append(muro("A4", "Vetro del bordo dello studio, verso sud", 8, "y", YMS + T, Y_ARR[0], xv, G.H_PARAP,
                  z0=Z_SOP, t=T_VETRO, mat="acetato"))
    P.append(muro("A5", "Vetro del bordo dello studio, verso nord", 8, "y", Y_ARR[1], YMN, xv, G.H_PARAP,
                  z0=Z_SOP, t=T_VETRO, mat="acetato"))
    P.append(muro("A6", "Vetro del pianerottolo d'arrivo, lato sud", 8, "x", XM + T, R2[1], Y_ARR[0] - T_VETRO, G.H_PARAP,
                  z0=Z_SOP, t=T_VETRO, mat="acetato"))
    P.append(muro("A7", "Vetro del pianerottolo d'arrivo, lato ovest", 8, "y", Y_ARR[0], Y_ARR[1], R2[1], G.H_PARAP,
                  z0=Z_SOP, t=T_VETRO, mat="acetato"))
    # --- 9. i muretti e la vasca
    for cod, k in (("G24", "M1"), ("G25", "M3"), ("G26", "M4"), ("G27", "M2")):
        x1, y1, x2, y2 = G.MURETTI[k]
        a = asse(x1, x2)
        y1 = T if abs(y1 - G.TP) < 1e-9 else al_mm(y1)          # i muretti attaccati al recinto arrivano alla sua faccia interna
        if abs(y2 - (L - G.TP - G.PASS)) < 1e-9:          # M2: il passaggio di 0,80 resta 0,80 dalla faccia interna del recinto
            y2 = L - T - G.PASS
        y2 = L - T if abs(y2 - (L - G.TP)) < 1e-9 else al_mm(y2)
        P.append(muro(cod, "Muretto %s" % k, 9, "y", y1, y2, a[0], G.H_MURETTO))
    vx1, vy1, vx2, vy2 = G.VASCA
    P.append(piano("VA", "Vasca (cartoncino azzurro)", 9, [(vx1, vy1, 0), (vx2, vy1, 0), (vx2, vy2, 0), (vx1, vy2, 0)],
                   A.rett(vx2 - vx1, vy2 - vy1), t=0.03, mat="cartoncino"))
    # --- 10. il tetto: coperchio sopra recinto est, muri sud, nord e ovest
    tt = [(0, YMS), (XE + T, YMS), (XE + T, YMN + T), (0, YMN + T)]
    P.append(piano("G28", "Tetto di soggiorno e studio", 10, [(x, y, Z_MURI) for x, y in tt], A.rett(XE + T, YMN + T - YMS)))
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
    per = {p.cod: p for p in P if getattr(p, "foglio", True)}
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
        for u in getattr(p, "tagli", []):      # la striscia dei gradini: dove tagliarla
            a, b = fn(u, 0), fn(u, h)
            out.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="{A.ROSSO}" stroke-width="0.8" stroke-dasharray="3,2"/>')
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
    # dettaglio ingrandito delle strisce dei gradini
    strisce = [(p, X, Y, w, h) for p, X, Y, w, h in posti if getattr(p, "tagli", None)]
    if strisce:
        z = 4 * s                                   # ingrandimento 4 volte
        ix, iy = o[0] + 30 * s, o[1] + 20 * s
        out.append(f'<rect x="{ix - 20:.0f}" y="{iy - 50:.0f}" width="{4.48 * z + 260:.0f}" height="{2 * 0.9 * z + 150:.0f}" fill="#ffffff" stroke="#999" stroke-width="1" stroke-dasharray="4,3"/>')
        out.append(A._txt(ix, iy - 26, "Dettaglio ingrandito 4 volte: le strisce dei gradini (a destra della terza fila). Misure in mm.", 14, True, "#333", anchor="start"))
        for r, (p, X, Y, w, h) in enumerate(strisce):
            yy = iy + r * (0.9 * z + 50)
            n = len(p.tagli) + 1
            lp = w / n
            for i in range(n):
                out.append(f'<rect x="{ix + i * lp * z:.1f}" y="{yy:.1f}" width="{lp * z:.1f}" height="{0.9 * z:.1f}" fill="#f6c9c9" stroke="{A.ROSSO}" stroke-width="1.3"/>')
                out.append(A._txt(ix + (i + 0.5) * lp * z, yy + 0.45 * z - 2, str(i + 1), 13, True))
                out.append(A._txt(ix + (i + 0.5) * lp * z, yy + 0.45 * z + 14, num(lp * 10, 1), 11, False, A.BLU))
            out.append(A._txt(ix + w * z + 12, yy + 0.45 * z - 4, "%s: %d gradini" % (p.cod, n), 13, True, "#7a0000", anchor="start"))
            out.append(A._txt(ix + w * z + 12, yy + 0.45 * z + 14, "striscia %s × 9 mm" % num(w * 10, 1), 12, False, "#333", anchor="start"))
    out.append(A._txt(o[0] + 35 * s, o[1] + 37 * s, "avanza tutta la parte verde: in basso una striscia intera di 70 × %s cm" % num(50 - fondo, 1),
                      18, False, "#4c7a3d"))
    out.append(A._txt(o[0] + 35 * s, o[1] + 37 * s + 24, "(tienila per il plastico 1:50 o per rifare un pezzo che si rompe)", 14, False, "#4c7a3d"))
    out.append(f'<text x="16" y="{o[1] + 50 * s + 30}" {FONT} font-size="14" fill="#555">Tra i pezzi non c\'è spazio: due pezzi vicini hanno la linea di taglio in comune. '
               f'I pezzi della stessa fila stanno attaccati al bordo in alto della fila, così le file si staccano con un taglio lungo.</text>')
    out.append("</svg>")
    with open(path, "w") as fh:
        fh.write("\n".join(out))
    return posti, fondo


# =====================================================================================
# Lo schema della scala (misure in mm, ingrandito)
# =====================================================================================
def schema_scala(path):
    p1, p2 = PED1 * 10, PED2 * 10            # pedate in mm
    a = T * 10                                # alzata = cartonlegno, 2 mm
    W, H = 1500, 1640
    o = []
    ROSA, BORDO, GR, BL = "#f6c9c9", A.ROSSO, "#d6d6d6", A.BLU

    def R(x, y, w, h, fill=ROSA, col=BORDO, sw=1.2, extra=""):
        o.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="{col}" stroke-width="{sw}" {extra}/>')

    def Ln(x1, y1, x2, y2, col="#333", sw=1, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{sw}"{d}/>')

    def Tx(x, y, t, size=13, bold=False, col="#333", anchor="middle", rot=0):
        o.append(A._txt(x, y, t, size, bold, col, rot, anchor))

    def Q(x1, x2, y, lab, sotto=False, col=BL):          # quota orizzontale
        Ln(x1, y, x2, y, "#888", 0.8)
        for x in (x1, x2):
            Ln(x - 4, y + 4, x + 4, y - 4, "#333", 1.2)
        Tx((x1 + x2) / 2, y + (16 if sotto else -5), lab, 12, False, col)

    def QV(y1, y2, x, lab, col=BL):                      # quota verticale, testo a sinistra
        Ln(x, y1, x, y2, "#888", 0.8)
        for y in (y1, y2):
            Ln(x - 4, y + 4, x + 4, y - 4, "#333", 1.2)
        Tx(x - 7, (y1 + y2) / 2, lab, 12, False, col, rot=-90)

    righe = ('<defs><pattern id="righe" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
             '<line x1="0" y1="0" x2="0" y2="6" stroke="#c99" stroke-width="2"/></pattern>'
             '<pattern id="muro" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
             '<line x1="0" y1="0" x2="0" y2="6" stroke="#999" stroke-width="1.5"/></pattern></defs>')
    Tx(16, 32, "La scala del soggiorno, gradino per gradino (misure in mm, disegni ingranditi)", 21, True, anchor="start")
    Tx(16, 56, "Ogni gradino è un rettangolino di cartonlegno: l'alzata è lo spessore del cartonlegno (2 mm). "
               "Ogni gradino è lungo due pedate: metà si vede, metà sta sotto il gradino di sopra ed è la parte dove si incolla.", 13, False, "#555", "start")

    # --- 1. il pezzo di un gradino
    k = 22
    Tx(16, 100, "1. Il pezzo di un gradino (visto dall'alto)", 16, True, anchor="start")
    x0 = 60
    for nome, p_, n, cod in (("prima rampa", p1, N_G1, "G21"), ("seconda rampa", p2, N_G2, "G22")):
        y0 = 130
        R(x0, y0, 9 * k, p_ * k, "#fbe3e3")
        R(x0, y0 + p_ * k, 9 * k, p_ * k, "url(#righe)")
        Tx(x0 + 4.5 * k, y0 + p_ * k / 2 + 5, "si vede (pedata)", 12)
        Tx(x0 + 4.5 * k, y0 + 1.5 * p_ * k + 5, "si incolla qui sotto il gradino di sopra", 11, False, "#7a0000")
        Q(x0, x0 + 9 * k, y0 + 2 * p_ * k + 22, "9", True)
        Ln(x0 + 9 * k + 18, y0, x0 + 9 * k + 18, y0 + 2 * p_ * k, "#888", 0.8)
        for yy, lab in ((y0 + p_ * k / 2, num(p_, 1)), (y0 + 1.5 * p_ * k, num(p_, 1))):
            Tx(x0 + 9 * k + 24, yy + 4, lab, 12, False, BL, "start")
        for yy in (y0, y0 + p_ * k, y0 + 2 * p_ * k):
            Ln(x0 + 9 * k + 14, yy + 4, x0 + 9 * k + 22, yy - 4, "#333", 1.2)
        Tx(x0 + 4.5 * k, y0 + 2 * p_ * k + 62, f"{cod}: {nome}, {n} pezzi da 9 × {num(2 * p_, 1)} mm", 13, True, "#7a0000")
        Tx(x0 + 4.5 * k, y0 + 2 * p_ * k + 80, f"pedata {num(p_, 1)} + incollaggio {num(p_, 1)}, spessi 2 mm (alzata)", 12, False, "#555")
        x0 += 330
    # testo a destra
    tx = 720
    for i, t in enumerate(["La scala vera ha 17 alzate da 17,6 cm (in scala 1,76 mm).",
                           "Il cartonlegno è spesso 2 mm, quindi nel plastico ogni alzata è 2 mm",
                           "e le alzate sono 15: 7 gradini + il pianerottolo intermedio (16 mm),",
                           "poi 6 gradini + il pianerottolo d'arrivo (30 mm, a filo dello studio).",
                           "La pedata è 3 mm in tutte e due le rampe (la vera è 28 cm, in scala 2,8 mm):",
                           "la prima rampa viene lunga 21 mm, la seconda 18 mm.",
                           "I gradini si tagliano da due strisce larghe 9 mm (G21 e G22 sul foglio)."]):
        Tx(tx, 150 + i * 21, t, 13, False, "#333", "start")

    # --- 2. la prima rampa di fianco
    k = 13
    Tx(16, 380, "2. La prima rampa vista di fianco (da est): si sale verso nord", 16, True, anchor="start")
    bx, by = 90, 800                     # piede della rampa, pavimento
    Ln(bx - 60, by, bx + 36 * k, by, "#333", 1.5)
    Tx(bx - 55, by + 18, "pavimento", 11, False, "#555", "start")
    for i in range(N_G1):
        R(bx + i * p1 * k, by - (i + 1) * a * k, 2 * p1 * k, a * k)
        Tx(bx + (i + 0.5) * p1 * k, by - (i + 1) * a * k - 6, str(i + 1), 11, True, "#7a0000")
    lx = bx + N_G1 * p1 * k
    R(lx, by - (N_G1 + 1) * a * k, 11 * k, a * k, "#e7e7e7", "#555")
    Tx(lx + 5.5 * k, by - (N_G1 + 1) * a * k - 6, "G20 pianerottolo", 12, True, "#333")
    R(lx + 11 * k, by - 19 * k, 2 * k, 19 * k, "url(#muro)", "#555")
    Tx(lx + 12 * k, by - 19 * k - 8, "G18", 12, True, "#333")
    Q(bx, bx + p1 * k, by + 22, num(p1, 1), True)
    Q(bx, lx, by + 48, "7 pedate = %s" % num(N_G1 * p1, 1), True)
    Q(lx, lx + 11 * k, by + 48, "11", True)
    QV(by, by - a * k, bx - 20, "2")
    QV(by, by - (N_G1 + 1) * a * k, bx - 40, "16")
    Tx(bx + 10, by - 290, "ogni gradino si appoggia per metà", 12, False, "#555", "start")
    Tx(bx + 10, by - 274, "su quello sotto; il 7° va sotto il pianerottolo", 12, False, "#555", "start")

    # --- 3. la seconda rampa di fianco
    Tx(720, 380, "3. La seconda rampa vista di fianco (da ovest): si sale verso sud", 16, True, anchor="start")
    bx, by = 740, 800
    z0 = by - (N_G1 + 1) * a * k          # quota 16 mm
    Ln(bx - 20, by, bx + 40 * k, by, "#333", 1.5)
    R(bx, z0, 11 * k, a * k, "#e7e7e7", "#555")
    Tx(bx + 5.5 * k, z0 + a * k + 16, "G20", 12, True, "#333")
    s0 = bx + 11 * k
    for i in range(N_G2):
        R(s0 + i * p2 * k, z0 - (i + 1) * a * k, 2 * p2 * k, a * k)
        Tx(s0 + (i + 0.5) * p2 * k, z0 - (i + 1) * a * k - 6, str(i + 1), 11, True, "#7a0000")
    ax = s0 + N_G2 * p2 * k
    R(ax, z0 - (N_G2 + 1) * a * k, 10 * k, a * k, "#e7e7e7", "#555")
    Tx(ax + 5 * k, z0 - (N_G2 + 1) * a * k - 8, "G23 arrivo (incollato a G08)", 12, True, "#333")
    Q(s0, s0 + p2 * k, by + 22, num(p2, 1), True)
    Q(s0, ax, by + 48, "6 pedate = %s" % num(N_G2 * p2, 1), True)
    Q(ax, ax + 10 * k, by + 48, "10", True)
    Q(bx, s0, by + 48, "11", True)
    QV(by, z0, bx - 16, "16")
    QV(by, z0 - (N_G2 + 1) * a * k, bx - 36, "30")
    Tx(s0 + 10, z0 + 60, "anche qui ogni gradino si appoggia per metà su quello sotto;", 12, False, "#555", "start")
    Tx(s0 + 10, z0 + 76, "il 1° tocca il bordo di G20, il 6° va sotto G23;", 12, False, "#555", "start")
    Tx(s0 + 10, z0 + 92, "tutti si incollano anche di fianco a G08", 12, False, "#555", "start")

    # --- 4. la pianta della scala
    k = 9.5
    Tx(16, 930, "4. La scala in pianta (sud in alto, est a sinistra), con le distanze dai muri", 16, True, anchor="start")
    ox, oy = 330 - XM * 10 * k, 980 - (YMS + T) * 10 * k + 10 * k
    X = lambda xm: ox + xm * 10 * k           # xm in cm del plastico
    Y = lambda ym: oy + ym * 10 * k
    R(X(XM), Y(YMS), (XM + T - XM) * 10 * k, (YMN - YMS + T) * 10 * k, "url(#muro)", "#555")
    Tx(X(XM) - 8, Y(10.0), "G08", 12, True, "#333", "end")
    R(X(XM), Y(YMS), (R1[1] + 0.6 - XM) * 10 * k, T * 10 * k, "url(#muro)", "#555")
    Tx(X(R1[1] + 0.7), Y(YMS) + 14, "G17", 12, True, "#333", "start")
    R(X(XM), Y(YMN), (R1[1] + 0.6 - XM) * 10 * k, T * 10 * k, "url(#muro)", "#555")
    Tx(X(R1[1] + 0.7), Y(YMN) + 14, "G18", 12, True, "#333", "start")
    R(X(R2[0]), Y(Y_ARR[0]), 9 * k, 10 * k, "#e7e7e7", "#555")
    Tx(X(R2[0]) + 4.5 * k, Y(Y_ARR[0]) + 5 * k + 4, "G23", 12, True, "#333")
    R(X(R2[0]), Y(Y_PIAN0), 20 * k, 11 * k, "#e7e7e7", "#555")
    Tx(X(R2[0]) + 10 * k, Y(Y_PIAN0) + 5.5 * k + 4, "G20", 12, True, "#333")
    for i in range(N_G1):                     # pedate viste della prima rampa
        y1 = Y_R1_0 + i * PED1
        R(X(R1[0]), Y(y1), 9 * k, PED1 * 10 * k)
        Tx(X(R1[0]) + 4.5 * k, Y(y1) + PED1 * 5 * k + 4, str(i + 1), 10, True, "#7a0000")
    for i in range(N_G2):
        y2 = Y_PIAN0 - (i + 1) * PED2
        R(X(R2[0]), Y(y2), 9 * k, PED2 * 10 * k)
        Tx(X(R2[0]) + 4.5 * k, Y(y2) + PED2 * 5 * k + 4, str(i + 1), 10, True, "#7a0000")
    # quote
    Q(X(XM + T), X(R2[1]), Y(YMS) - 30, "9")
    Q(X(R2[1]), X(R1[0]), Y(YMS) - 30, "2")
    Q(X(R1[0]), X(R1[1]), Y(YMS) - 30, "9")
    Ln(X(XM + T), Y(YMS) - 26, X(XM + T), Y(YMS), "#bbb", 0.6, "2,2")
    for xx in (R2[1], R1[0], R1[1]):
        Ln(X(xx), Y(YMS) - 26, X(xx), Y(Y_ARR[0]), "#bbb", 0.6, "2,2")
    def catena(xq, pts, labs, destra=True):
        for (u, v), lab in zip(zip(pts, pts[1:]), labs):
            Ln(xq, Y(u), xq, Y(v), "#888", 0.8)
            for yy in (Y(u), Y(v)):
                Ln(xq - 4, yy + 4, xq + 4, yy - 4, "#333", 1.2)
            if destra:
                Tx(xq + 8, (Y(u) + Y(v)) / 2 + 4, lab, 12, False, BL, "start")
            else:
                Tx(xq - 8, (Y(u) + Y(v)) / 2 + 4, lab, 12, False, BL, "end")
        for u in pts:
            Ln(min(xq, X(R1[1])), Y(u), max(xq, X(XM)), Y(u), "#ddd", 0.6, "2,2")
    mm = lambda v: num(v * 10, 1)
    catena(X(R1[1]) + 40, [YMS + T, Y_R1_0, Y_PIAN0, YMN],
           [mm(Y_R1_0 - YMS - T), "%s prima rampa" % mm(Y_PIAN0 - Y_R1_0), "%s G20" % mm(YMN - Y_PIAN0)])
    catena(X(XM) - 40, [YMS + T, Y_ARR[0], Y_ARR[1], Y_PIAN0, YMN],
           [mm(Y_ARR[0] - YMS - T), "%s G23" % mm(Y_ARR[1] - Y_ARR[0]), "%s seconda rampa" % mm(Y_PIAN0 - Y_ARR[1]), "%s G20" % mm(YMN - Y_PIAN0)], destra=False)
    # frecce: si sale
    Tx(X(R1[0]) + 4.5 * k, Y(Y_R1_0) - 6, "piede", 11, False, "#555")
    Tx(X(R2[0]) + 4.5 * k, Y(Y_ARR[0]) - 6, "studio +3,00", 11, False, "#555")

    # --- 5. come montarla
    tx, ty = 800, 970
    Tx(tx, ty, "5. Come montarla", 16, True, anchor="start")
    passi = ["1. Taglia le strisce G21 e G22 (larghe 9 mm) a rettangolini da 6 mm: 7 per la prima rampa, 6 per la seconda.",
             "2. Incolla G23 contro G08, a filo con la sua testa: il lato di sopra a 30 mm da terra,",
             "    da %s a %s mm dalla faccia di G17." % (mm(Y_ARR[0] - YMS - T), mm(Y_ARR[1] - YMS - T)),
             "3. Prima rampa: il gradino 1 va sul pavimento, a %s mm da G17 e tra 11 e 20 mm da G08." % mm(Y_R1_0 - YMS - T),
             "    Il 2 va sopra il 1, spostato verso nord di 3 mm; e così via fino al 7.",
             "4. G20 si appoggia sulla metà libera del gradino 7 e si incolla anche a G08 e G18:",
             "    il suo lato di sopra viene a 16 mm da terra.",
             "5. Seconda rampa, contro G08: il gradino 1 si incolla a G08 e al bordo di G20,",
             "    con il lato di sotto a 16 mm da terra (a filo del lato di sopra di G20).",
             "    Il 2 va sopra il 1, spostato verso sud di 3 mm; e così via fino al 6,",
             "    che finisce sotto G23. Se ci va stretto, carteggia un pelo la sua testa.",
             "6. Pochissima vinilica, data con uno stuzzicadenti, e una pinzetta: i pezzi sono piccoli."]
    for i, t in enumerate(passi):
        Tx(tx, ty + 28 + i * 21, t, 13, False, "#333", "start")
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',
           '<rect width="100%" height="100%" fill="#ffffff"/>', righe] + o + ["</svg>"]
    with open(path, "w") as fh:
        fh.write("\n".join(svg))


TITOLI = {1: "Passo 1: la base", 2: "Passo 2: il recinto", 3: "Passo 3: i muri del blocco basso",
          4: "Passo 4: le pareti interne e il pilastro", 5: "Passo 5: il solaio (terrazzo, studio, portico)",
          6: "Passo 6: i muri alti di soggiorno e studio", 7: "Passo 7: la scala",
          8: "Passo 8: i parapetti in vetro", 9: "Passo 9: i muretti e la vasca", 10: "Passo 10: il tetto"}


def controlli(P):
    for p in P:
        w, h = p.bbox()
        for u1, v1, u2, v2 in p.buchi:
            assert 0 <= u1 < u2 <= w and 0 <= v1 < v2 <= h, (p.cod, u1, v1, u2, v2)
    # tutte le misure dei pezzi di cartonlegno al millimetro (Nadia non riesce a tagliare piu' preciso)
    tondo = lambda v: abs(v * 10 - round(v * 10)) < 1e-6
    for p in P:
        if p.mat != "cartonlegno" or p.passo > 10:
            continue
        vv = [c for q in p.piatto() for c in q] + [c for b in p.buchi for c in b] + [c for b in p.porte for c in b]
        vv += [p.x0, p.y0] if p.kind != "piano" else [c for q in p.d3 for c in q[:2]]
        assert all(tondo(v) for v in vv), (p.cod, [v for v in vv if not tondo(v)])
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
    schema_scala(OUT + PRE + "3-scala.svg")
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
