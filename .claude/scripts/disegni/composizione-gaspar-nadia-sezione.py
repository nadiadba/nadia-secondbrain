"""Plastico 1:50 della sezione della casa Gaspar di Nadia (esercizio 5 di Composizione).

Scelta di Nadia (14/12): la meta' sud del quadrato, tagliata lungo la sezione B-B spostata a y = 10,50
(taglia studio, camera 2, wc, le due rampe e il soggiorno), con patii, muretti e vasca. Tutto in Poliplat da 5 mm
(= 0,25 m in scala), da un foglio 70 x 50; vetri in acetato, vasca in cartoncino azzurro.

Le coordinate dei pezzi sono gia' in centimetri del plastico (metri veri x 2), arrotondate al millimetro.
Stesse convenzioni del plastico 1:100 (composizione-gaspar-nadia-plastico.py): x dal filo est verso ovest,
y dal filo sud verso nord; la faccia esterna dei muri sta al suo posto, i tramezzi a cavallo dell'asse.
"""
import importlib.util
import os

QUI = os.path.dirname(os.path.abspath(__file__))


def carica(nome, file):
    spec = importlib.util.spec_from_file_location(nome, os.path.join(QUI, file))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


PL = carica("plastico", "composizione-gaspar-nadia-plastico.py")
G = PL.G
A = PL.A
OUT = G.OUT
VER = "v2"          # v2 (14/12) = foglio di taglio come l'ha disposto Nadia nella pagina web
PRE = "gaspar-nadia-sezione-%s-" % VER
FONT = PL.FONT
num = G.num
al_mm = PL.al_mm


def c(m):
    """Metri veri -> centimetri del plastico 1:50, al millimetro."""
    return al_mm(2 * m)


T = 0.5                  # Poliplat 5 mm
T_VETRO = 0.1            # acetato (solo per il disegno 3D)
Y_TAGLIO = 10.50         # la sezione B-B spostata un po' a nord (scelta di Nadia, 14/12)
LL = c(G.L)              # 36
YC = c(Y_TAGLIO)         # 21: il bordo tagliato del plastico
XC = T                                   # faccia interna del recinto est
YS = c(G.Y_SUD[0])                       # 10,2 faccia esterna del muro sud del blocco basso
YS_IN = YS + T                           # 10,7
XCW_F = c(G.X_CW[1])                     # 20,6 faccia esterna del muro della cucina
XCW = XCW_F - T                          # 20,1
YMS = c(G.Y_MS[0])                       # 14,4 faccia sud del muro sud di soggiorno e studio
YMS_IN = YMS + T                         # 14,9
XE_F = c(G.X_EST[1])                     # 31,7 faccia esterna del muro ovest del soggiorno
XE = XE_F - T                            # 31,2
XM_F = c(G.X_SOG[0])                     # 11,7 faccia del muro sotto il bordo dello studio, verso il soggiorno
XM = XM_F - T                            # 11,2
H_CINTA = c(G.H_CINTA)                   # 7
H_BASSO = c(G.H_BASSO)                   # 7
Z_SOP = c(G.Z_LOFT)                      # 6: pavimento di studio e terrazzo (sopra il solaio)
Z_SOL = Z_SOP - T                        # 5,5: sotto il solaio (il solaio e' spesso come il Poliplat)
Z_MURI = c(G.Z_SOFF)                     # 12: i muri alti arrivano sotto il tetto
H_AP = c(G.H_AP)                         # 4
H_PORTA = c(G.H_PORTA)                   # 4,2
# la scala: alzata = spessore del Poliplat (5 mm = 0,25), pedata 8 mm (0,40): 12 alzate invece di 17,
# stessa pendenza di quella vera (17,6 / 28). 5 gradini + pianerottolo, 5 gradini + arrivo.
N_G = 5
PED = 0.8
Y_PIAN0 = c(G.Y_PIAN[0])                 # 22,7 bordo del pianerottolo intermedio (oltre il taglio)
Z1 = (N_G + 1) * T                       # 3: sopra il pianerottolo intermedio
R1 = (c(G.R1[0]), c(G.R1[1]))            # 13,9 - 15,7
R2 = (c(G.R2[0]), c(G.R2[1]))            # 11,7 - 13,5
Y_ARR = (Y_PIAN0 - N_G * PED - 2.0, Y_PIAN0 - N_G * PED)   # 16,7 - 18,7 pianerottolo d'arrivo (1,00 vero)
assert abs(Z1 + N_G * T + T - Z_SOP) < 1e-9 and abs(R2[0] - XM_F) < 1e-9


def asse(a, b):
    """Tramezzo o muretto a cavallo dell'asse tra a e b (metri veri): (inizio, fine) in cm, spesso T."""
    x = al_mm(a + b - T / 2)
    return x, x + T


def muro(*a, **k):
    k.setdefault("t", T)
    k.setdefault("mat", "poliplat")
    return PL.muro(*a, **k)


def piano(cod, nome, passo, pts, z, forma=None, t=T, mat="poliplat"):
    if forma is None:
        x0, y0 = min(x for x, _ in pts), min(y for _, y in pts)
        forma = [(round(x - x0, 3), round(y - y0, 3)) for x, y in pts]
    return PL.piano(cod, nome, passo, [(x, y, z) for x, y in pts], forma, t=t, mat=mat)


def rett(x1, y1, x2, y2):
    return [(x1, y1), (x2, y1), (x2, y2), (x1, y2)]


def pezzi():
    P = []
    # --- 1. la base
    P.append(piano("S01", "Base", 1, rett(0, 0, LL, YC), -T))
    # --- 2. il recinto (il lato nord non c'e': e' oltre il taglio)
    P.append(muro("S02", "Muro di cinta sud", 2, "x", 0, LL, 0, H_CINTA))
    u1 = YMS - XC
    P.append(muro("S03", "Muro di cinta est (sale dove c'è lo studio)", 2, "y", XC, YC, 0, H_CINTA,
                  alto=[(YC - XC, Z_MURI), (u1, Z_MURI), (u1, H_CINTA), (0, H_CINTA)]))
    P.append(muro("S04", "Muro di cinta ovest", 2, "y", XC, YC, LL - T, H_CINTA))
    # --- 3. il blocco basso (camera 1, bagno, cucina): muri pieni alti come il recinto
    P.append(muro("S05", "Muro sud del blocco basso", 3, "x", XC, XCW_F, YS, H_BASSO,
                  porte=[(c(2.11), c(3.31), H_AP), (c(7.24), c(8.04), H_AP)],
                  finestre=[(c(5.25), c(6.25), c(1.60), c(2.20)), (c(8.77), c(9.77), c(1.00), c(2.20))]))
    P.append(muro("S06", "Muro ovest della cucina", 3, "y", YS_IN, YMS, XCW, H_BASSO))
    # --- 4. le pareti sotto il solaio
    P.append(muro("S07", "Muro sotto il bordo dello studio (passaggio)", 4, "y", YMS_IN, YC, XM, Z_SOP,
                  porte=[(YMS_IN, c(8.30), Z_SOL)]))
    t1 = asse(*G.X_T1)            # 8,9 - 9,4
    t2 = asse(*G.X_T2)            # 13,6 - 14,1
    t3 = asse(*G.Y_T3)            # 16,3 - 16,8
    t4 = asse(*G.Y_T4)            # 14,2 - 14,7
    t5 = asse(*G.Y_T5)            # 18,2 - 18,7
    P.append(muro("S08", "Parete camere / bagno, disimpegno e wc (2 porte)", 4, "y", YS_IN, YC, t1[0], Z_SOL,
                  porte=[(t4[1], t3[0], H_PORTA), (t3[1], t5[0], H_PORTA)]))
    P.append(muro("S09", "Parete bagno / cucina", 4, "y", YS_IN, YMS, t2[0], Z_SOL))
    P.append(muro("S10", "Parete camera 1 / camera 2", 4, "x", XC, t1[0], t3[0], Z_SOL))
    P.append(muro("S11", "Parete bagno / disimpegno (porta)", 4, "x", t1[1], XM, t4[0], Z_SOL,
                  porte=[(t1[1], t1[1] + 1.4, H_PORTA)]))
    P.append(muro("S12", "Parete disimpegno / wc (porta)", 4, "x", t1[1], XM, t5[0], Z_SOL,
                  porte=[(t1[1], t1[1] + 1.4, H_PORTA)]))
    # --- 5. il solaio: pavimento del terrazzo e dello studio (a L)
    P.append(piano("S13", "Solaio: terrazzo e studio (a L)", 5,
                   [(XC, YS_IN), (XCW, YS_IN), (XCW, YMS), (XM, YMS), (XM, YC), (XC, YC)], Z_SOL))
    # --- 6. i muri alti di soggiorno e studio
    L, uS = XE_F - XC, XM - XC
    f = [(uS, 0)]
    pt = []
    for a, b, hh in ((c(7.49), c(9.49), c(2.40)), (c(10.78), c(12.78), H_AP), (c(13.28), c(15.28), H_AP)):
        f += [(a - XC, 0), (a - XC, hh), (b - XC, hh), (b - XC, 0)]
        pt.append((a - XC, 0, b - XC, hh))
    f += [(L, 0), (L, Z_MURI), (0, Z_MURI), (0, Z_SOP)]
    a, b = c(1.78) - XC, c(3.78) - XC
    f += [(a, Z_SOP), (a, c(5.40)), (b, c(5.40)), (b, Z_SOP), (uS, Z_SOP)]
    pt.append((a, Z_SOP, b, c(5.40)))
    P.append(PL.pezzo("S14", "Muro sud di soggiorno e studio", 6, "x", XC, YMS, f, [], pt, t=T, mat="poliplat"))
    L, u1 = YC - YMS_IN, c(8.915) - YMS_IN          # la vetrata ovest e' tagliata: la tacca arriva al bordo
    P.append(PL.pezzo("S15", "Muro ovest del soggiorno (vetrata tagliata)", 6, "y", XE, YMS_IN,
                      [(0, 0), (u1, 0), (u1, H_AP), (L, H_AP), (L, Z_MURI), (0, Z_MURI)], [], [(u1, 0, L, H_AP)],
                      t=T, mat="poliplat"))
    # --- 7. la scala. Ogni gradino e' un rettangolo di Poliplat lungo due pedate: meta' si vede, meta' sta
    # sotto il gradino sopra. Il taglio a 10,50 lascia 3 gradini della prima rampa e 4 della seconda.
    gradini = {"S16": [], "S17": []}
    y0 = Y_PIAN0 - N_G * PED                 # 18,7 piede della prima rampa (sale verso nord)
    for k in range(N_G):
        a, b = y0 + k * PED, min(y0 + (k + 2) * PED, YC)
        if a < YC - 1e-9:
            gradini["S16"].append((al_mm(a), al_mm(b), k * T))
    for k in range(N_G):                     # seconda rampa: sale verso sud, contro il muro S07
        a, b = Y_PIAN0 - (k + 2) * PED, min(Y_PIAN0 - k * PED, YC)
        if a < YC - 1e-9:
            gradini["S17"].append((al_mm(a), al_mm(b), Z1 + k * T))
    for cod, nome, (x1, x2) in (("S16", "Gradini della prima rampa", R1), ("S17", "Gradini della seconda rampa", R2)):
        for a, b, z in gradini[cod]:
            g = piano(cod, nome, 7, rett(x1, a, x2, b), z)
            g.foglio = False
            P.append(g)
        lun = [round(b - a, 3) for a, b, z in sorted(gradini[cod], key=lambda q: q[2])]
        s = piano(cod, nome + " (%d)" % len(lun), 99, [], 0, forma=A.rett(round(sum(lun), 3), round(x2 - x1, 3)))
        s.tagli = [round(sum(lun[:i]), 3) for i in range(1, len(lun))]
        s.lunghezze = lun
        P.append(s)
    P.append(piano("S18", "Pianerottolo d'arrivo", 7, rett(R2[0], Y_ARR[0], R2[1], Y_ARR[1]), Z_SOL))
    # --- 8. i vetri (acetato): parapetto del terrazzo (da 3,50 a 4,00) e del bordo dello studio (1,00)
    hv = c(G.H_PAR_TERR) - H_BASSO
    P.append(muro("A1", "Vetro sud del terrazzo", 8, "x", 0, XCW_F, YS + T / 2 - T_VETRO / 2, hv, z0=H_BASSO, t=T_VETRO, mat="acetato"))
    P.append(muro("A2", "Vetro ovest del terrazzo (sopra la cucina)", 8, "y", YS_IN, YMS, XCW + T / 2 - T_VETRO / 2, hv,
                  z0=H_BASSO, t=T_VETRO, mat="acetato"))
    P.append(muro("A3", "Vetro est del terrazzo (sopra il recinto)", 8, "y", YS_IN, YMS, T / 2 - T_VETRO / 2, hv,
                  z0=H_BASSO, t=T_VETRO, mat="acetato"))
    xv, hp = XM + T / 2 - T_VETRO / 2, c(G.H_PARAP)
    P.append(muro("A4", "Vetro del bordo dello studio, verso sud", 8, "y", YMS_IN, Y_ARR[0], xv, hp, z0=Z_SOP, t=T_VETRO, mat="acetato"))
    P.append(muro("A5", "Vetro del bordo dello studio, verso il taglio", 8, "y", Y_ARR[1], YC, xv, hp, z0=Z_SOP, t=T_VETRO, mat="acetato"))
    P.append(muro("A6", "Vetro del pianerottolo d'arrivo, lato sud", 8, "x", XM_F, R2[1], Y_ARR[0] - T_VETRO, hp, z0=Z_SOP, t=T_VETRO, mat="acetato"))
    P.append(muro("A7", "Vetro del pianerottolo d'arrivo, lato ovest", 8, "y", Y_ARR[0], Y_ARR[1], R2[1], hp, z0=Z_SOP, t=T_VETRO, mat="acetato"))
    # --- 9. i due muretti del lato sud e la vasca
    for cod, k in (("S19", "M1"), ("S20", "M3")):
        x1, y1, x2, y2 = G.MURETTI[k]
        a = asse(x1, x2)
        P.append(muro(cod, "Muretto %s" % k, 9, "y", T, c(y2), a[0], c(G.H_MURETTO)))
    vx1, vy1, vx2, vy2 = (c(v) for v in G.VASCA)
    P.append(piano("VA", "Vasca (cartoncino azzurro)", 9, rett(vx1, vy1, vx2, vy2), 0, t=0.05, mat="cartoncino"))
    # --- 10. il tetto
    P.append(piano("S21", "Tetto di soggiorno e studio", 10, rett(0, YMS, XE_F, YC), Z_MURI))
    return P


# =====================================================================================
# 3D: vista dal lato del taglio (da nord), con i pezzi nuovi in rosso o il taglio in nero
# =====================================================================================
def vista(P, view, titolo, sotto, path, passo=99, nero=False, scala=22, ss=2, pianta=None, etichette=()):
    import numpy as np
    from PIL import Image, ImageDraw, ImageFont
    V = PL.norm(view)
    R = PL.norm((V[1], -V[0], 0))
    U_ = (R[1] * V[2] - R[2] * V[1], R[2] * V[0] - R[0] * V[2], R[0] * V[1] - R[1] * V[0])
    pr = lambda q: (PL.dot(q, R), -PL.dot(q, U_))
    facc = []
    for p in P:
        if p.passo > passo or (p.kind == "piano" and not p.d3):
            continue
        for verts, buchi, n in PL.facce(p):
            if PL.dot(n, V) <= 1e-6:
                continue
            luce = 0.6 + 0.4 * max(0, PL.dot(n, PL.LUCE))
            taglio = nero and n[1] > 0.99 and all(abs(v[1] - YC) < 1e-6 for v in verts)
            facc.append((verts, buchi, luce, p.mat, p.passo == passo and not nero, taglio))
    pts = [pr(v) for f in facc for v in f[0]]
    minx, maxx = min(a for a, _ in pts), max(a for a, _ in pts)
    miny, maxy = min(b for _, b in pts), max(b for _, b in pts)
    k = scala * ss
    ox, oy = 30 * ss, 70 * ss
    W, H = int((maxx - minx) * k + 60 * ss), int((maxy - miny) * k + 100 * ss)
    tr = lambda q: ((q[0] - minx) * k + ox, (q[1] - miny) * k + oy)
    zbuf = np.full((H, W), -1e9)
    ids = np.full((H, W), -1, dtype=np.int32)
    col = np.full((H, W, 3), 255, dtype=np.uint8)
    yy, xx = np.mgrid[0:H, 0:W]
    for i, (verts, buchi, luce, mat, nuovo, taglio) in enumerate(facc):
        poly = [tr(pr(v)) for v in verts]
        x0, x1 = int(max(0, min(a for a, _ in poly))), int(min(W - 1, max(a for a, _ in poly) + 1))
        y0, y1 = int(max(0, min(b for _, b in poly))), int(min(H - 1, max(b for _, b in poly) + 1))
        if x1 <= x0 or y1 <= y0:
            continue
        m = Image.new("L", (x1 - x0 + 1, y1 - y0 + 1), 0)
        d = ImageDraw.Draw(m)
        d.polygon([(a - x0, b - y0) for a, b in poly], fill=1)
        for b in buchi:
            d.polygon([(a - x0, cc - y0) for a, cc in (tr(pr(v)) for v in b)], fill=0)
        mask = np.array(m, dtype=bool)
        X = (xx[y0:y1 + 1, x0:x1 + 1] - ox) / k + minx
        Y = (yy[y0:y1 + 1, x0:x1 + 1] - oy) / k + miny
        nv = [0.0, 0.0, 0.0]
        for j in range(len(verts)):
            a, b = verts[j], verts[(j + 1) % len(verts)]
            nv[0] += (a[1] - b[1]) * (a[2] + b[2])
            nv[1] += (a[2] - b[2]) * (a[0] + b[0])
            nv[2] += (a[0] - b[0]) * (a[1] + b[1])
        if abs(PL.dot(nv, V)) < 1e-9:
            continue
        cc = PL.dot(nv, verts[0])
        tt = (cc - X * PL.dot(nv, R) + Y * PL.dot(nv, U_)) / PL.dot(nv, V)
        zb = zbuf[y0:y1 + 1, x0:x1 + 1]
        ok = mask & (tt > zb + 1e-4)
        zb[ok] = tt[ok]
        ids[y0:y1 + 1, x0:x1 + 1][ok] = i
        if taglio:
            colore = (40, 40, 40) if mat != "acetato" else (60, 130, 200)
        else:
            colore = [int(q * luce) for q in PL.COLORI[mat][1 if nuovo else 0]]
        col[y0:y1 + 1, x0:x1 + 1][ok] = colore
    e = np.zeros((H, W), dtype=bool)
    e[:, 1:] |= ids[:, 1:] != ids[:, :-1]
    e[1:, :] |= ids[1:, :] != ids[:-1, :]
    e2 = e.copy()
    e2[:, 1:] |= e[:, :-1]
    e2[1:, :] |= e[:-1, :]
    col[e2] = (85, 85, 85)
    im = Image.fromarray(col).resize((W // ss, H // ss), Image.LANCZOS)
    fl = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 17, index=1)
    de = ImageDraw.Draw(im)
    for testo, q in etichette:
        a, b = tr(pr(q))
        de.text((a / ss, b / ss), testo, fill=(122, 0, 0), font=fl, anchor="mm", stroke_width=3, stroke_fill=(255, 255, 255))
    if pianta:
        pi = Image.open(pianta)
        big = Image.new("RGB", (im.width + pi.width + 30, max(im.height, pi.height + 70)), (255, 255, 255))
        big.paste(im, (0, 0))
        big.paste(pi, (im.width + 10, 70))
        im = big
    d = ImageDraw.Draw(im)
    fb = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 28, index=1)
    fn = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 19)
    d.text((20, 16), titolo, fill=(51, 51, 51), font=fb)
    d.text((im.width - 20, 22), "vista dal lato del taglio (da nord)", fill=(85, 85, 85), font=fn, anchor="ra")
    if sotto:
        d.text((20, im.height - 34), sotto, fill=(85, 85, 85), font=fn)
    im.save(path, optimize=True)


def pianta_chiave(path, px=16):
    """Piccola pianta 18 x 18 con la casa, la parte che diventa plastico (colorata) e la linea di taglio."""
    from PIL import Image, ImageDraw, ImageFont
    L = G.L
    m = 30
    Wp = int(L * px) + 2 * m
    im = Image.new("RGB", (Wp, Wp + 30), (255, 255, 255))
    d = ImageDraw.Draw(im)
    P = lambda x, y: (m + x * px, m + y * px)      # sud in alto, est a sinistra
    d.rectangle([P(0, 0), P(L, Y_TAGLIO)], fill=(250, 214, 200))
    d.rectangle([P(0, 0), P(L, L)], outline=(40, 40, 40), width=3)
    d.polygon([P(x, y) for x, y in G.SAGOMA], outline=(40, 40, 40), fill=None, width=2)
    d.rectangle([P(0, G.Y_MS[0]), P(G.X_SOG[0], G.Y_MN[1])], outline=(40, 40, 40), width=1)
    d.line([P(0, G.Y_MS[0]), P(G.X_SOG[0], G.Y_MN[1])], fill=(150, 150, 150), width=1)
    d.line([P(0, G.Y_MN[1]), P(G.X_SOG[0], G.Y_MS[0])], fill=(150, 150, 150), width=1)
    x1, y1, x2, y2 = G.VASCA
    d.rectangle([P(x1, y1), P(x2, y2)], outline=(90, 150, 225), fill=(205, 228, 245))
    a, b = P(-0.8, Y_TAGLIO), P(L + 0.8, Y_TAGLIO)
    d.line([a, b], fill=(214, 40, 40), width=3)
    ff = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 15)
    fb = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 16, index=1)
    for q in (a, b):
        q2 = (q[0], q[1] - 22)
        d.line([q, q2], fill=(214, 40, 40), width=3)
        d.polygon([(q2[0], q2[1] - 8), (q2[0] - 6, q2[1]), (q2[0] + 6, q2[1])], fill=(214, 40, 40))
    d.text((a[0] + 4, a[1] + 4), "B", fill=(214, 40, 40), font=fb)
    d.text((b[0] - 14, b[1] + 4), "B", fill=(214, 40, 40), font=fb)
    d.text((m + L * px / 2, 8), "SUD", fill=(85, 85, 85), font=ff, anchor="mt")
    d.text((m + L * px / 2, m + L * px + 6), "NORD", fill=(85, 85, 85), font=ff, anchor="mt")
    d.text((Wp / 2, Wp + 12), "taglio a 10,50 dal recinto sud · studio = croce", fill=(85, 85, 85), font=ff, anchor="mt")
    im.save(path)


VISTA = (0.30, 1.0, 0.80)
E_TUTTO = [("studio +3,00", (5.0, 20.0, 8.0)), ("camera 2", (4.0, 20.0, 2.0)), ("wc", (10.3, 20.0, 3.0)),
           ("scala", (14.2, 20.5, 1.6)), ("soggiorno (doppia altezza)", (22.0, 20.0, 6.5)),
           ("vasca", (28.1, 6.1, 0.3)), ("passaggio a ovest", (33.8, 20.0, 1.0))]


# =====================================================================================
# Il foglio di Poliplat 70 x 50: posizione di ogni pezzo (angolo in alto a sinistra, cm)
# =====================================================================================
# disposizione scelta da Nadia nella pagina web del foglio (14/12): (x, y, quarti di giro in senso orario)
POSTI = {"S01": (0, 0, 0), "S02": (0, 21, 0), "S03": (49.5, 38, 0), "S04": (3.7, 43, 2), "S05": (24.2, 43, 0),
         "S06": (0, 43, 2), "S07": (36, 22.3, 0), "S08": (3.7, 37.5, 2), "S09": (0, 37.5, 2), "S10": (14, 37.5, 2),
         "S11": (40.3, 35.1, 0), "S12": (47, 35, 0), "S13": (36, 0, 0), "S14": (51.4, 11.8, 1), "S15": (36, 10.3, 2),
         "S16": (31.4, 30.3, 0), "S17": (24.2, 33.2, 0), "S18": (35.2, 35.1, 0), "S19": (22.4, 39, 0), "S20": (30.5, 39, 0),
         "S21": (63.4, 6.3, 3)}


def geo_foglio(p, rot):
    """Il pezzo come si disegna sul foglio (y verso il basso; i muri in piedi, le lastre come in pianta), ruotato."""
    w, h = p.bbox()
    fl = (lambda u, v: (u, v)) if p.kind == "piano" else (lambda u, v: (u, h - v))
    poly = [fl(u, v) for u, v in p.piatto()]
    holes = [[fl(u, v) for u, v in [(a, b), (c, b), (c, d), (a, d)]] for a, b, c, d in p.buchi]
    tagli = [[fl(u, 0), fl(u, h)] for u in getattr(p, "tagli", [])]
    for _ in range(rot):
        f = lambda q, h=h: (h - q[1], q[0])
        poly, holes, tagli = [f(q) for q in poly], [[f(q) for q in hh] for hh in holes], [[f(q) for q in l] for l in tagli]
        w, h = h, w
    return w, h, poly, holes, tagli


def dentro(x, y, poly):
    c = False
    j = len(poly) - 1
    for i in range(len(poly)):
        (xi, yi), (xj, yj) = poly[i], poly[j]
        if (yi > y) != (yj > y) and x < (xj - xi) * (y - yi) / (yj - yi) + xi:
            c = not c
        j = i
    return c


def centro_etichetta(w, h, poly, holes):
    """Il punto del pezzo piu' lontano dai bordi (dove la scritta ci sta meglio)."""
    best, bp = -1, (w / 2, h / 2)
    n = 24
    for i in range(1, n):
        for j in range(1, n):
            x, y = w * i / n, h * j / n
            if not dentro(x, y, poly) or any(dentro(x, y, hh) for hh in holes):
                continue
            d = min(abs(x - 0) / 2.5, abs(w - x) / 2.5, abs(y), abs(h - y))     # la scritta e' larga: in x conta meno
            for k, (x1, y1) in enumerate(poly):
                x2, y2 = poly[k - 1]
                for e in [((x1, y1), (x2, y2))] + [((hh[m][0], hh[m][1]), hh[m - 1]) for hh in holes for m in range(len(hh))]:
                    (a1, b1), (a2, b2) = e
                    L2 = (a2 - a1) ** 2 + (b2 - b1) ** 2 or 1e-9
                    t = max(0, min(1, ((x - a1) * (a2 - a1) + (y - b1) * (b2 - b1)) / L2))
                    d = min(d, (((x - a1 - t * (a2 - a1)) / 2.5) ** 2 + (y - b1 - t * (b2 - b1)) ** 2) ** 0.5)
            if d > best:
                best, bp = d, (x, y)
    return bp


def disposizione(P):
    per = {p.cod: p for p in P if getattr(p, "foglio", True) and p.mat == "poliplat"}
    assert set(per) == set(POSTI), (set(per) ^ set(POSTI))
    posti = []
    occ = {}
    for cod, (x, y, rot) in POSTI.items():
        w, h, poly, holes, tagli = geo_foglio(per[cod], rot)
        posti.append((per[cod], x, y, w, h, (poly, holes, tagli)))
        assert x >= -1e-9 and y >= -1e-9 and x + w <= 70 + 1e-9 and y + h <= 50 + 1e-9, cod
        for i in range(int(round(x * 10)), int(round((x + w) * 10))):       # nessun pezzo sopra un altro (al mm)
            for j in range(int(round(y * 10)), int(round((y + h) * 10))):
                if dentro((i + 0.5) / 10 - x, (j + 0.5) / 10 - y, poly):
                    assert (i, j) not in occ, (cod, occ.get((i, j)))
                    occ[(i, j)] = cod
    return posti, max(y + h for p, x, y, w, h, g in posti)


def taglio_foglio(P, path):
    posti, fondo = disposizione(P)
    s = 20.0
    o = (40, 96)
    W, H = 70 * s + 80, 50 * s + 400
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.0f} {H:.0f}" width="{W:.0f}" height="{H:.0f}">',
           '<rect width="100%" height="100%" fill="#ffffff"/>',
           f'<text x="16" y="30" {FONT} font-size="20" font-weight="bold" fill="#333">Il foglio di Poliplat 70 × 50 cm (5 mm): dove tagliare i pezzi del plastico 1:50 della sezione (misure in cm)</text>',
           f'<text x="16" y="54" {FONT} font-size="14" fill="#555">Dentro ogni pezzo: il codice e le misure come sta nel foglio (larghezza × altezza). '
           f'I buchi sono finestre; porte e vetrate sono tacche nel bordo in basso. Il verde avanza.</text>',
           f'<rect x="{o[0]}" y="{o[1]}" width="{70 * s}" height="{50 * s}" fill="#eef5ea" stroke="#333" stroke-width="2"/>']
    for x in range(0, 71, 5):
        out.append(A._txt(o[0] + x * s, o[1] - 10, str(x), 12, False, "#666"))
    for y in range(0, 51, 5):
        out.append(A._txt(o[0] - 8, o[1] + y * s + 4, str(y), 12, False, "#666", anchor="end"))
    for p, X, Y, w, h, (poly, holes, tagli) in posti:
        fn = lambda q: (o[0] + (X + q[0]) * s, o[1] + (Y + q[1]) * s)
        d = "M " + " L ".join("%.1f %.1f" % fn(q) for q in poly) + " Z"
        for hh in holes:
            d += " M " + " L ".join("%.1f %.1f" % fn(q) for q in hh) + " Z"
        out.append(f'<path d="{d}" fill="#f6c9c9" fill-rule="evenodd" stroke="{A.ROSSO}" stroke-width="1.3"/>')
        for l in tagli:
            a, b = fn(l[0]), fn(l[1])
            out.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="{A.ROSSO}" stroke-width="0.8" stroke-dasharray="3,2"/>')
    for p, X, Y, w, h, (poly, holes, tagli) in posti:
        dims = "%s × %s" % (num(w, 1), num(h, 1))
        ex, ey = centro_etichetta(w, h, poly, holes)
        cx, cy = o[0] + (X + ex) * s, o[1] + (Y + ey) * s
        lw, lh = w * s, h * s
        if lw >= len(dims) * 6.2 and lh >= 30:
            out.append(A._txt(cx, cy - 3, p.cod, 13, True))
            out.append(A._txt(cx, cy + 12, dims, 11, False, "#333"))
        elif lh >= len(dims) * 6.2 and lw >= 30:
            out.append(A._txt(cx - 3, cy, p.cod, 13, True, rot=-90))
            out.append(A._txt(cx + 12, cy, dims, 11, False, "#333", -90))
        elif lh > lw:
            out.append(A._txt(cx + 3, cy, p.cod + " " + dims.replace(" ", ""), 7.5, True, rot=-90))
        else:
            out.append(A._txt(cx, cy + 3, p.cod + " " + dims.replace(" ", ""), 9, True))
    # dettaglio ingrandito dei gradini
    strisce = [(p, X, Y, w, h) for p, X, Y, w, h, g in posti if getattr(p, "tagli", None)]
    z = 4 * s
    ix, iy = o[0] + 20, o[1] + 50 * s + 120
    out.append(f'<rect x="{ix - 20:.0f}" y="{iy - 46:.0f}" width="{70 * s:.0f}" height="{1.8 * z + 110:.0f}" fill="#ffffff" stroke="#999" stroke-width="1" stroke-dasharray="4,3"/>')
    out.append(A._txt(ix, iy - 24, "Dettaglio ingrandito 4 volte: le strisce dei gradini S16 e S17. Misure in mm.", 14, True, "#333", anchor="start"))
    for r, (p, X, Y, w, h) in enumerate(strisce):
        yy = iy
        u = 0
        ix0 = ix
        ix = ix0 + r * (3.8 * z + 260)
        for i, lp in enumerate(p.lunghezze):
            out.append(f'<rect x="{ix + u * z:.1f}" y="{yy:.1f}" width="{lp * z:.1f}" height="{h * z:.1f}" fill="#f6c9c9" stroke="{A.ROSSO}" stroke-width="1.3"/>')
            out.append(A._txt(ix + (u + lp / 2) * z, yy + h / 2 * z - 2, str(i + 1), 13, True))
            out.append(A._txt(ix + (u + lp / 2) * z, yy + h / 2 * z + 14, num(lp * 10, 0), 11, False, A.BLU))
            u += lp
        out.append(A._txt(ix + w * z + 12, yy + h / 2 * z - 4, "%s: %d gradini" % (p.cod, len(p.lunghezze)), 13, True, "#7a0000", anchor="start"))
        out.append(A._txt(ix + w * z + 12, yy + h / 2 * z + 14, "striscia %s × %s mm" % (num(w * 10, 0), num(h * 10, 0)), 12, False, "#333", anchor="start"))
        ix = ix0
    out.append(f'<text x="16" y="{o[1] + 50 * s + 30}" {FONT} font-size="14" fill="#555">Tra i pezzi non c\'è spazio: due pezzi vicini hanno la linea di taglio in comune. '
               f'Disposizione scelta da Nadia: i pezzi girati si disegnano come nello schema; prima i pezzi grandi, poi i piccoli.</text>')
    out.append("</svg>")
    with open(path, "w") as fh:
        fh.write("\n".join(out))
    return posti, fondo


# =====================================================================================
# Lo schema della scala: i gradini visti di fianco (da ovest), ingranditi, misure in mm
# =====================================================================================
def schema_scala(P, path):
    k = 80.0                     # 1 cm del plastico = 80 px (8 volte)
    gr = [p for p in P if p.cod in ("S16", "S17", "S18") and p.passo == 7]
    y_min = 15.8
    W, H = int((YC - y_min) * k + 420), 980
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',
           '<rect width="100%" height="100%" fill="#ffffff"/>',
           f'<text x="16" y="30" {FONT} font-size="20" font-weight="bold" fill="#333">La scala nel plastico 1:50, vista di fianco e ingrandita 8 volte (misure in mm)</text>',
           f'<text x="16" y="54" {FONT} font-size="14" fill="#555">Ogni gradino è un rettangolo di Poliplat largo 18 mm. L\'alzata è lo spessore del Poliplat (5 mm), la pedata che si vede è 8 mm.</text>',
           f'<text x="16" y="74" {FONT} font-size="14" fill="#555">In blu: la lunghezza del pezzo e quanto resta tra il pezzo e il bordo tagliato. «sotto a 35» = la faccia di sotto del pezzo sta a 35 mm sopra la base.</text>']
    for cod, titolo, by, zb, zt in (("S16", "Prima rampa (S16): parte dal pavimento del soggiorno", 150, 0, 1.5),
                                    ("S17", "Seconda rampa (S17) e pianerottolo d'arrivo (S18): attaccati al muro S07", 480, 3.0, Z_SOP)):
        bx = 120
        Xf = lambda y: bx + (y - y_min) * k
        Zf = lambda zz, zt=zt, by=by: by + (zt + 0.3 - zz) * k
        out.append(A._txt(16, by - 22, titolo, 15, True, "#7a0000", anchor="start"))
        out.append(f'<line x1="{Xf(YC):.1f}" y1="{Zf(zt + 0.3):.1f}" x2="{Xf(YC):.1f}" y2="{Zf(zb - 0.6):.1f}" stroke="#c62828" stroke-width="1.5" stroke-dasharray="6,4"/>')
        out.append(A._txt(Xf(YC) + 8, Zf(zb) + 4, "bordo tagliato", 12, True, "#c62828", anchor="start"))
        if cod == "S16":
            out.append(f'<rect x="{Xf(y_min):.1f}" y="{Zf(0):.1f}" width="{(YC - y_min) * k:.1f}" height="{0.5 * k:.1f}" fill="#e1e1e1" stroke="#777"/>')
            out.append(A._txt(Xf(y_min) + 8, Zf(0) + 25, "base S01 (pavimento del soggiorno)", 12, False, "#555", anchor="start"))
        else:
            out.append(f'<rect x="{Xf(y_min):.1f}" y="{Zf(Z_SOP):.1f}" width="{(YC - y_min) * k:.1f}" height="{(Z_SOP - zb + 0.4) * k:.1f}" fill="#f4f4f4" stroke="#bbb" stroke-dasharray="3,3"/>')
            out.append(A._txt(Xf(y_min) + 8, Zf(zb - 0.4) - 26, "muro S07 dietro i gradini", 12, False, "#777", anchor="start"))
            out.append(A._txt(Xf(y_min) + 8, Zf(zb - 0.4) - 10, "(il suo bordo in alto è a 60 mm dalla base)", 11, False, "#777", anchor="start"))
        sel = sorted([p for p in gr if p.cod == cod or (cod == "S17" and p.cod == "S18")], key=lambda p: p.d3[0][2])
        for n, p in enumerate(sel):
            ys = [v[1] for v in p.d3]
            a, b, zz = min(ys), max(ys), p.d3[0][2]
            fill = "#f6c9c9" if p.cod != "S18" else "#f3dcc0"
            out.append(f'<rect x="{Xf(a):.1f}" y="{Zf(zz + T):.1f}" width="{(b - a) * k:.1f}" height="{T * k:.1f}" fill="{fill}" stroke="{A.ROSSO}" stroke-width="1.3"/>')
            nome = ("gradino %d" % (n + 1)) if p.cod != "S18" else "S18"
            out.append(A._txt(Xf((a + b) / 2), Zf(zz + T / 2) - 2, nome, 12, True))
            out.append(A._txt(Xf((a + b) / 2), Zf(zz + T / 2) + 14, "%s mm" % num((b - a) * 10, 0), 11, True, A.BLU))
            if YC - b > 1e-6:
                out.append(f'<line x1="{Xf(b):.1f}" y1="{Zf(zz + T / 2):.1f}" x2="{Xf(YC):.1f}" y2="{Zf(zz + T / 2):.1f}" stroke="{A.BLU}" stroke-width="0.8" stroke-dasharray="2,2"/>')
                out.append(A._txt(Xf((b + YC) / 2), Zf(zz + T / 2) - 4, num((YC - b) * 10, 0), 11, False, A.BLU))
            out.append(A._txt(Xf(a) - 6, Zf(zz) - 3, "sotto a %s" % num(zz * 10, 0), 11, False, "#333", anchor="end"))
        if cod == "S16":
            out.append(A._txt(16, Zf(-0.5) + 46, "Si incolla dal basso: il gradino 1 sulla base, il 2 sopra l'1 e il 3 sopra il 2, sempre spinti contro il bordo tagliato.", 13, False, "#333", anchor="start"))
        else:
            out.append(A._txt(16, Zf(3.0) + 70, "Si incolla dall'alto: prima S18 (a filo con il pavimento dello studio), poi il gradino 4 sotto S18, il 3 sotto il 4,", 13, False, "#333", anchor="start"))
            out.append(A._txt(16, Zf(3.0) + 90, "il 2 sotto il 3 e l'1 sotto il 2. Ognuno si incolla anche di fianco al muro S07, che lo regge (gradini a sbalzo).", 13, False, "#333", anchor="start"))
    out.append("</svg>")
    with open(path, "w") as fh:
        fh.write("\n".join(out))


TITOLI = {1: "Passo 1: la base", 2: "Passo 2: il recinto", 3: "Passo 3: i muri del blocco basso",
          4: "Passo 4: le pareti sotto il solaio", 5: "Passo 5: il solaio (terrazzo e studio)",
          6: "Passo 6: i muri alti di soggiorno e studio", 7: "Passo 7: la scala",
          8: "Passo 8: i vetri", 9: "Passo 9: i muretti e la vasca", 10: "Passo 10: il tetto"}


def etichette_passo(P, n):
    """Il codice di ogni pezzo nuovo, al centro del pezzo (una volta per codice)."""
    out, visti = [], set()
    for p in P:
        if p.passo != n or p.cod in visti:
            continue
        visti.add(p.cod)
        if p.kind == "piano":
            ps = [v for q in P if q.cod == p.cod and q.passo == n for v in q.d3]
            x = sum(v[0] for v in ps) / len(ps)
            y = sum(v[1] for v in ps) / len(ps)
            zz = max(v[2] for v in ps) + T
            if p.cod == "S13":
                x, y = 5.0, 18.0
            out.append((p.cod, (x, y, zz)))
        else:
            w, h = p.bbox()
            z0 = getattr(p, "z0", 0.0)
            if p.kind == "x":
                out.append((p.cod, (p.x0 + w / 2, p.y0 + T, z0 + h * 0.6)))
            else:
                out.append((p.cod, (p.x0 + T, p.y0 + w / 2, z0 + h * 0.6)))
    return out


def controlli(P):
    for p in P:
        w, h = p.bbox()
        for u1, v1, u2, v2 in p.buchi:
            assert 0 <= u1 < u2 <= w and 0 <= v1 < v2 <= h, (p.cod, u1, v1, u2, v2)
    tondo = lambda v: abs(v * 10 - round(v * 10)) < 1e-6
    for p in P:
        if p.mat != "poliplat" or p.passo > 10:
            continue
        vv = [c_ for q in p.piatto() for c_ in q] + [c_ for b in p.buchi for c_ in b] + [c_ for b in p.porte for c_ in b]
        vv += [p.x0, p.y0] if p.kind != "piano" else [c_ for q in p.d3 for c_ in q]
        assert all(tondo(v) for v in vv), (p.cod, [v for v in vv if not tondo(v)])
    per = {p.cod: p for p in P}
    assert abs(per["S03"].bbox()[1] - Z_MURI) < 1e-9 and abs(per["S14"].bbox()[1] - Z_MURI) < 1e-9
    assert abs(Z_SOL + T - Z_SOP) < 1e-9


def main():
    P = pezzi()
    controlli(P)
    posti, fondo = taglio_foglio(P, OUT + PRE + "1-taglio-foglio.svg")
    PL.pezzi_quotati(P, OUT + PRE + "2-pezzi-quotati.svg", codici=["S03", "S05", "S07", "S08", "S11", "S12", "S14", "S15"], s=26.0)
    schema_scala(P, OUT + PRE + "3-scala.svg")
    tmp = OUT + "_chiave.png"
    pianta_chiave(tmp)
    vista(P, VISTA, "Il plastico 1:50: la sezione B-B a 10,50 con la metà sud", "Nero = tagliato · azzurro = vetro",
          OUT + PRE + "0-insieme.png", nero=True, pianta=tmp, etichette=E_TUTTO)
    os.remove(tmp)
    for k, t in TITOLI.items():
        vista(P, VISTA, t, "", OUT + PRE + "passo-%02d.png" % k, passo=k, etichette=etichette_passo(P, k))
    print("fondo: %.1f cm" % fondo)
    visti = set()
    for p in P:
        if p.cod in visti or not getattr(p, "foglio", True):
            continue
        visti.add(p.cod)
        w, h = p.bbox()
        print("| %s | %s | %s × %s | %s | %d |" % (p.cod, p.nome, num(w, 1), num(h, 1), p.mat, p.passo if p.passo < 99 else 7))


if __name__ == "__main__":
    main()
