"""Plastico 1:50 della sezione della casa Gaspar di Nadia (esercizio 5 di Composizione).

Per ora: le immagini per scegliere quale "fetta" della casa fare (taglio, parte che si tiene, pianta di riferimento).
Si usa il modello del plastico 1:100 (composizione-gaspar-nadia-plastico.py), tagliato con un piano.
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


PL = carica("plastico", "composizione-gaspar-nadia-plastico.py")
G = PL.G
OUT = G.OUT
VER = "v1"
PRE = "gaspar-nadia-sezione-%s-" % VER


# ---------------------------------------------------------------- taglio dei poligoni
def clip(poly, ax, c, s):
    """Sutherland-Hodgman: tiene la parte con s * (p[ax] - c) >= 0."""
    if not poly:
        return []
    out = []
    n = len(poly)
    for i in range(n):
        a, b = poly[i], poly[(i + 1) % n]
        fa, fb = s * (a[ax] - c), s * (b[ax] - c)
        if fa >= -1e-9:
            out.append(a)
        if (fa > 1e-9 and fb < -1e-9) or (fa < -1e-9 and fb > 1e-9):
            k = fa / (fa - fb)
            out.append(tuple(a[j] + k * (b[j] - a[j]) for j in range(3)))
    return out if len(out) >= 3 else []


def intervalli(poly2, U):
    """Tratti (v1, v2) in cui la retta u = U attraversa il poligono 2D (u, v)."""
    vs = []
    n = len(poly2)
    for i in range(n):
        (u1, v1), (u2, v2) = poly2[i], poly2[(i + 1) % n]
        if (u1 <= U < u2) or (u2 <= U < u1):
            vs.append(v1 + (U - u1) / (u2 - u1) * (v2 - v1))
    vs.sort()
    return [(vs[i], vs[i + 1]) for i in range(0, len(vs) - 1, 2) if vs[i + 1] - vs[i] > 1e-6]


def togli(iv, a, b):
    out = []
    for v1, v2 in iv:
        if b <= v1 or a >= v2:
            out.append((v1, v2))
            continue
        if a > v1:
            out.append((v1, a))
        if b < v2:
            out.append((b, v2))
    return out


def sezioni(p, ax, c):
    """Facce nere dove il piano (asse ax = c) taglia il pezzo p."""
    z0 = getattr(p, "z0", 0.0)
    t = getattr(p, "t", PL.T)
    out = []
    if p.kind == "piano":
        if not p.d3:
            return out
        pol = [(q[1 - ax], q[ax]) for q in p.d3]     # u = l'altra coordinata, v = quella tagliata
        z = p.d3[0][2]
        for a, b in intervalli([(v, u) for u, v in pol], c):
            pts = []
            for w in (a, b):
                q = [0, 0]
                q[ax], q[1 - ax] = c, w
                pts.append(q)
            out.append([(pts[0][0], pts[0][1], z), (pts[1][0], pts[1][1], z), (pts[1][0], pts[1][1], z + t), (pts[0][0], pts[0][1], z + t)])
        return out
    lungo = 0 if p.kind == "x" else 1           # asse lungo il quale corre il muro
    if ax != lungo:
        return out
    o = (p.x0, p.y0)
    U = c - o[lungo]
    iv = intervalli(p.piatto(), U)
    for u1, v1, u2, v2 in p.buchi:
        if u1 < U < u2:
            iv = togli(iv, v1, v2)
    for v1, v2 in iv:
        q = []
        for s_, v in ((0, v1), (t, v1), (t, v2), (0, v2)):
            pt = [0, 0, z0 + v]
            pt[lungo] = c
            pt[1 - lungo] = o[1 - lungo] + s_
            q.append(tuple(pt))
        out.append(q)
    return out


# ---------------------------------------------------------------- vista
def vista(P, taglio, box, view, titolo, sotto, path, scala=40, ss=2, pianta=None, etichette=()):
    """taglio = (asse, valore, verso che si tiene); box = [(asse, valore, verso)] altri limiti senza faccia nera."""
    import numpy as np
    from PIL import Image, ImageDraw, ImageFont
    V = PL.norm(view)
    R = PL.norm((V[1], -V[0], 0))
    U_ = (R[1] * V[2] - R[2] * V[1], R[2] * V[0] - R[0] * V[2], R[0] * V[1] - R[1] * V[0])
    pr = lambda q: (PL.dot(q, R), -PL.dot(q, U_))
    ax, c, s = taglio
    lim = [taglio] + list(box)
    facc = []
    for p in P:
        for verts, buchi, n in PL.facce(p):
            if PL.dot(n, V) <= 1e-6:
                continue
            v2 = verts
            for a_, c_, s_ in lim:
                v2 = clip(v2, a_, c_, s_)
            if not v2:
                continue
            b2 = []
            for b in buchi:
                bb = b
                for a_, c_, s_ in lim:
                    bb = clip(bb, a_, c_, s_)
                if bb:
                    b2.append(bb)
            luce = 0.6 + 0.4 * max(0, PL.dot(n, PL.LUCE))
            facc.append((v2, b2, luce, p.mat, False))
        nc = [0, 0, 0]
        nc[ax] = -s
        if PL.dot(tuple(nc), V) > 0:
            for q in sezioni(p, ax, c):
                for a_, c_, s_ in box:
                    q = clip(q, a_, c_, s_)
                if q:
                    facc.append((q, [], 1.0, p.mat, True))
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
    for i, (verts, buchi, luce, mat, nero) in enumerate(facc):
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
        if nero:
            colore = (40, 40, 40) if mat != "acetato" else (60, 130, 200)
        else:
            colore = [int(q * luce) for q in PL.COLORI[mat][0]]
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
    d.text((20, im.height - 34), sotto, fill=(85, 85, 85), font=fn)
    im.save(path, optimize=True)


def pianta_chiave(path, taglio, box, freccia, px=16):
    """Piccola pianta 18 x 18 con la casa, la parte che si tiene (colorata) e la linea di taglio rossa."""
    from PIL import Image, ImageDraw, ImageFont
    L = G.L
    m = 30
    Wp = int(L * px) + 2 * m
    im = Image.new("RGB", (Wp, Wp + 30), (255, 255, 255))
    d = ImageDraw.Draw(im)
    P = lambda x, y: (m + x * px, m + y * px)      # sud in alto, est a sinistra: x verso destra, y verso il basso
    # parte tenuta
    rng = {0: [0, L], 1: [0, L]}
    for a_, c_, s_ in [taglio] + list(box):
        if s_ > 0:
            rng[a_][0] = max(rng[a_][0], c_)
        else:
            rng[a_][1] = min(rng[a_][1], c_)
    d.rectangle([P(rng[0][0], rng[1][0]), P(rng[0][1], rng[1][1])], fill=(250, 214, 200))
    d.rectangle([P(0, 0), P(L, L)], outline=(40, 40, 40), width=3)
    d.polygon([P(x, y) for x, y in G.SAGOMA], outline=(40, 40, 40), fill=None, width=2)
    # studio
    d.rectangle([P(0, G.Y_MS[0]), P(G.X_SOG[0], G.Y_MN[1])], outline=(40, 40, 40), width=1)
    d.line([P(0, G.Y_MS[0]), P(G.X_SOG[0], G.Y_MN[1])], fill=(150, 150, 150), width=1)
    d.line([P(0, G.Y_MN[1]), P(G.X_SOG[0], G.Y_MS[0])], fill=(150, 150, 150), width=1)
    x1, y1, x2, y2 = G.VASCA
    d.rectangle([P(x1, y1), P(x2, y2)], outline=(90, 150, 225), fill=(205, 228, 245))
    ax, c, s = taglio
    a, b = (P(c, -0.8), P(c, L + 0.8)) if ax == 0 else (P(-0.8, c), P(L + 0.8, c))
    d.line([a, b], fill=(214, 40, 40), width=3)
    fx, fy = freccia
    ff = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 15)
    for q in (a, b):
        q2 = (q[0] + fx * 22, q[1] + fy * 22)
        d.line([q, q2], fill=(214, 40, 40), width=3)
        d.polygon([(q2[0] + fx * 8, q2[1] + fy * 8), (q2[0] - fy * 6, q2[1] - fx * 6), (q2[0] + fy * 6, q2[1] + fx * 6)], fill=(214, 40, 40))
    d.text((m + L * px / 2, 8), "SUD", fill=(85, 85, 85), font=ff, anchor="mt")
    d.text((m + L * px / 2, m + L * px + 6), "NORD", fill=(85, 85, 85), font=ff, anchor="mt")
    d.text((Wp / 2, Wp + 12), "studio = rettangolo con la croce", fill=(85, 85, 85), font=ff, anchor="mt")
    im.save(path)


E_BB = [("studio +3,00", (2.8, 9.6, 4.3)), ("camera 2", (2.0, 9.6, 1.3)), ("wc", (4.7, 9.6, 1.6)),
        ("scala", (6.6, 9.6, 0.9)), ("soggiorno: doppia altezza", (11.0, 9.6, 3.2)), ("passaggio a ovest", (17.0, 9.6, 1.0))]
E_AA = [("studio +3,00", (4.8, 10.0, 4.0)), ("scala", (6.2, 10.0, 0.9)), ("terrazzo", (3.0, 6.2, 3.3)),
        ("garage", (5.0, 15.5, 0.6)), ("patio camera 1", (5.0, 2.5, 0.6)), ("portico", (3.5, 11.9, 0.6))]
OPZIONI = [
    ("1", "Opzione 1: sezione B-B, solo la casa", ((1, 10.0, -1)), [(1, 4.9, 1)], (0.32, 1.0, 0.62), (0, -1),
     "Taglio a y = 10 per tutto il quadrato; si tiene la casa fino alla facciata sud. Nero = tagliato."),
    ("2", "Opzione 2: sezione A-A", ((0, 6.3, -1)), [], (1.0, 0.35, 0.62), (-1, 0),
     "Taglio a x = 6,30 lungo la scala; si tiene la parte verso lo studio (est). Nero = tagliato."),
    ("3", "Opzione 3: sezione B-B con il patio sud", ((1, 10.0, -1)), [], (0.32, 1.0, 0.75), (0, -1),
     "Taglio a y = 10; si tiene tutta la metà sud fino al recinto, con patii, muretti e vasca. Nero = tagliato."),
]


def main():
    P = PL.pezzi()
    tmp = os.path.join(OUT, "_chiave.png")
    for n, titolo, taglio, box, view, freccia, sotto in OPZIONI:
        pianta_chiave(tmp, taglio, box, freccia)
        path = os.path.join(OUT, PRE + "opzione-%s.png" % n)
        et = E_AA if taglio[0] == 0 else E_BB + ([("patio privato", (13.5, 2.0, 0.4))] if not box else [])
        vista(P, taglio, box, view, titolo, sotto, path, pianta=tmp, etichette=et)
        print(path)
    os.remove(tmp)


if __name__ == "__main__":
    main()
