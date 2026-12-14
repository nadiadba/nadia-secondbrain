"""PDF A4 per la consegna dell'esercizio 5 (casa Gaspar): tutti i disegni in scala esatta e SENZA QUOTE,
da stampare al 100% e ridisegnare a matita (chiesto da Nadia il 14/12/2026).

Pagine: 1 pianta della casa originale 1:100 · 2 matrici geometriche e pieni/vuoti 1:200 ·
3 pianta del piano terra della nuova casa 1:100 · 4 pianta del livello +3,00 1:100 · 5 sezioni A-A e B-B 1:100.

Riusa le figure degli script della casa originale (composizione-gaspar.py) e della nuova casa
(composizione-gaspar-nadia.py): le quote e le scritte con misure si tolgono, poi ogni figura si ritaglia
attorno al disegno e si mette sul foglio con la scala giusta (1:100 = 10 mm per metro, 1:200 = 5 mm).
"""
import importlib.util
import os
import re
import subprocess

QUI = os.path.dirname(os.path.abspath(__file__))
BOZZE = "/Users/nadia/Documents/GitHub/nadia-secondbrain/anno-1/semestre-1/composizione-architettonica/bozze/"
PDF = BOZZE + "esercizio-5-disegni-a4-senza-quote.pdf"
SCR = os.environ.get("SCRATCH", "/tmp")


def carica(nome, file):
    spec = importlib.util.spec_from_file_location(nome, os.path.join(QUI, file))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


OR = carica("gaspar", "composizione-gaspar.py")
NU = carica("gaspar_nadia", "composizione-gaspar-nadia.py")

# ------------------------------------------------------------------ niente quote
MISURA = re.compile(r"[+±−-]?\s?\d+(,\d+)?\s*[×x]\s*\d+(,\d+)?(\s*m²)?|[+±−]?\s?\d+,\d+\s*(m²|m|cm)?|\d+\s*m²")
VIA = re.compile(r"alzat|pedat|dav\.|davanzale|^\s*h\s|^\s*\d+\.\s|taglio a|=|pass\.|^\s*\d+\s*$|SEZIONE|lord|parapetto:")


def pulisci(s):
    if VIA.search(s):
        return ""
    s = MISURA.sub(" ", s)
    for _ in range(4):        # le parole rimaste senza numero: "h", "da", "a", "fino a", "+"
        s = re.sub(r"(^|\s)[+±](?=\s|$)", " ", s)
        s = re.sub(r"\bh\b", " ", s)
        s = re.sub(r"\b(fino a|da|a)\s*(?=[)\],;·]|$)", "", s)
        s = re.sub(r",\s*\)", ")", s)
        s = re.sub(r"\(\s*\)", "", s)
        s = re.sub(r"\s{2,}", " ", s).strip(" ,:;·—-")
    return s if re.search(r"[A-Za-zÀ-ú]", s) else ""


fogli, salvati = [], []
for M in (OR, NU):
    t0 = M.SVG.text

    def testo(self, x, y, s, size, *a, _t0=t0, **k):
        s = pulisci(str(s))
        if s:
            _t0(self, x, y, s, size, *a, **k)
    M.SVG.text = testo
    M.SVG.save = lambda self, path, w_attr=None, h_attr=None: salvati.append(self)
    i0 = M.Foglio.__init__

    def init(self, *a, _i0=i0, **k):
        _i0(self, *a, **k)
        fogli.append(self)
    M.Foglio.__init__ = init
    M.Foglio.quota = lambda self, *a, **k: None
    M.Foglio.catena = lambda self, *a, **k: None
    if hasattr(M.Foglio, "livello"):
        M.Foglio.livello = lambda self, *a, **k: None
        M.Foglio.livello_sotto = lambda self, *a, **k: None


def figura(fn):
    """Esegue una funzione di figura e restituisce l'SVG e i fogli (sistemi in metri) che ha usato."""
    fogli.clear()
    salvati.clear()
    fn()
    return salvati[-1], list(fogli)


def ritaglio(S, f, x1, y1, x2, y2, X, Y, mm_m):
    """La parte (x1..x2, y1..y2 in metri del foglio f) messa nella pagina a (X, Y) mm, mm_m millimetri per metro."""
    a, b = f.X(x1), f.Y(y1)
    w, h = (x2 - x1) * f.k, (y2 - y1) * f.k
    return ('<svg x="%.3f" y="%.3f" width="%.3f" height="%.3f" viewBox="%.3f %.3f %.3f %.3f" overflow="hidden">'
            % (X, Y, (x2 - x1) * mm_m, (y2 - y1) * mm_m, a, b, w, h) + "\n".join(S.el) + "</svg>")


# ------------------------------------------------------------------ elementi della pagina (in mm)
FONT = 'font-family="Helvetica, Arial, sans-serif"'


def t(x, y, s, size, anchor="start", weight="normal", col="#1f1f1f", rot=0):
    r = ' transform="rotate(%d %.2f %.2f)"' % (rot, x, y) if rot else ""
    return '<text x="%.2f" y="%.2f" %s font-size="%.2f" fill="%s" text-anchor="%s" font-weight="%s"%s>%s</text>' % (
        x, y, FONT, size, col, anchor, weight, r, s)


def intestazione(titolo, sotto, scala):
    out = ['<rect x="2" y="2" width="104" height="17" fill="none" stroke="#1f1f1f" stroke-width="0.25"/>',
           t(4, 7.5, "Nadia Dell'Abate", 3.4, weight="bold"),
           t(4, 12.5, "Fondamenti di composizione architettonica, canale 1", 2.9),
           t(4, 16.8, "A.A. 2026-27 — esercizio 5", 2.6),
           t(198, 7, titolo, 3.4, "end", "bold"),
           t(198, 12, sotto, 2.9, "end"),
           t(198, 17, "scala %s — stampare al 100%%, senza adattare alla pagina" % scala, 2.8, "end", "bold", "#c62828")]
    return out


def barra(x, y, mm_m, metri=5):
    out = []
    for i in range(metri):
        out.append('<rect x="%.2f" y="%.2f" width="%.2f" height="2.5" fill="%s" stroke="#1f1f1f" stroke-width="0.2"/>'
                   % (x + i * mm_m, y, mm_m, "#1f1f1f" if i % 2 == 0 else "white"))
    for i in range(metri + 1):
        out.append(t(x + i * mm_m, y + 6.3, str(i), 2.6, "middle"))
    out.append(t(x + metri * mm_m + 4, y + 2.4, "%d m = %s cm sul foglio: controlla col righello" % (metri, ("%g" % (metri * mm_m / 10)).replace(".", ",")), 2.6))
    return out


def freccia_nord(cx, cy, verso):
    """verso: (dx, dy) direzione del nord sul foglio."""
    dx, dy = verso
    r = 5.0
    px, py = -dy, dx
    pts = [(cx + dx * r, cy + dy * r), (cx - dx * r * 0.6 + px * r * 0.55, cy - dy * r * 0.6 + py * r * 0.55),
           (cx - dx * r * 0.25, cy - dy * r * 0.25), (cx - dx * r * 0.6 - px * r * 0.55, cy - dy * r * 0.6 - py * r * 0.55)]
    return ['<circle cx="%.2f" cy="%.2f" r="%.2f" fill="none" stroke="#1f1f1f" stroke-width="0.3"/>' % (cx, cy, r + 1.2),
            '<polygon points="%s" fill="#1f1f1f"/>' % " ".join("%.2f,%.2f" % p for p in pts),
            t(cx + dx * (r + 4.2), cy + dy * (r + 4.2) + 1.2, "N", 3.2, "middle", "bold")]


def pagina(el):
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 287" width="200mm" height="287mm">' \
           '<rect width="200" height="287" fill="white"/>' + "\n".join(el) + "</svg>"


def main():
    L = 18.0
    pagine = []

    # 1. casa originale, pianta 1:100 (nord a destra)
    S, ff = figura(OR.fig_pianta)
    f = ff[0]
    el = intestazione("Casa Gaspar — A. Campo Baeza (1990-92)", "azione 1: pianta, senza quote", "1:100")
    el.append(ritaglio(S, f, -0.6, -0.6, L + 0.6, L + 0.6, 4, 40, 10))
    el += freccia_nord(186, 248, (1, 0)) + barra(16, 262, 10)
    el.append(t(16, 276, "Pianta tagliata a 1,20 m: muri neri tagliati, grigi i muri bassi alti 2,00. Il quadrato del recinto è 18 × 18 m = 18 × 18 cm.", 2.4))
    pagine.append(pagina(el))

    # 2. matrici geometriche e pieni/vuoti 1:200
    Sm, fm = figura(OR.fig_matrici)
    Sp, fp = figura(OR.fig_pieni_vuoti)
    el = intestazione("Casa Gaspar — matrici e pieni/vuoti", "azioni 2 e 3: schemi, senza quote", "1:200")
    y0, y1 = 36, 150
    el.append(t(5, y0 - 3, "Matrici geometriche: tre fasce uguali e A-2A-A (a sinistra), doppia simmetria e moduli (a destra)", 2.8, weight="bold"))
    el.append(ritaglio(Sm, fm[0], -0.5, -0.5, L + 0.5, L + 0.5, 3, y0, 5))
    el.append(ritaglio(Sm, fm[1], -0.5, -0.5, L + 0.5, L + 0.5, 102, y0, 5))
    el.append(t(5, y1 - 3, "Pieni e vuoti: il pieno (parte coperta e muri) è 1/3 del quadrato, il vuoto 2/3", 2.8, weight="bold"))
    el.append(ritaglio(Sp, fp[0], -0.5, -0.5, L + 0.5, L + 0.5, 3, y1, 5))
    el.append(ritaglio(Sp, fp[1], -0.5, -0.5, L + 0.5, L + 0.5, 102, y1, 5))
    el += barra(16, 262, 5)
    el.append(t(16, 276, "In 1:200 il quadrato di 18 m diventa 9 cm. Nord a destra, come nella pianta.", 2.4))
    pagine.append(pagina(el))

    # 3. nuova casa, piano terra 1:100 (sud in alto, nord in basso)
    S, ff = figura(NU.fig_pianta_terra)
    el = intestazione("Nuova casa Gaspar — pianta del piano terra", "riprogettazione, senza quote", "1:100")
    el.append(ritaglio(S, ff[0], -0.6, -0.6, L + 0.6, L + 0.6, 4, 40, 10))
    el += freccia_nord(186, 236, (0, 1)) + barra(16, 262, 10)
    el.append(t(16, 276, "Pianta tagliata a 1,20 m. Sud in alto, nord in basso. Rosso = tracce delle sezioni A-A e B-B.", 2.4))
    pagine.append(pagina(el))

    # 4. nuova casa, livello +3,00 1:100
    S, ff = figura(NU.fig_pianta_loft)
    el = intestazione("Nuova casa Gaspar — pianta del livello +3,00", "studio e terrazzo, senza quote", "1:100")
    el.append(ritaglio(S, ff[0], -0.6, -0.6, L + 0.6, L + 0.6, 4, 40, 10))
    el += freccia_nord(186, 236, (0, 1)) + barra(16, 262, 10)
    el.append(t(16, 276, "Pianta tagliata sopra il pavimento dello studio. Sud in alto, nord in basso.", 2.4))
    pagine.append(pagina(el))

    # 5. sezioni A-A e B-B 1:100 (zmax = 7: Z(z) = 7 - z)
    el = intestazione("Nuova casa Gaspar — sezioni A-A e B-B", "riprogettazione, senza quote", "1:100")
    for i, (fn, tit) in enumerate(((NU.fig_sezione_A, "Sezione A-A: si guarda verso est (nord a sinistra, sud a destra)"),
                                   (NU.fig_sezione_B, "Sezione B-B: si guarda verso sud (est a sinistra, ovest a destra)"))):
        S, ff = figura(fn)
        y = 40 + i * 105
        el.append(t(5, y - 4, tit, 2.9, weight="bold"))
        el.append(ritaglio(S, ff[0], -0.8, 0.5, L + 0.8, 7.5, 3, y, 10))
    el += barra(16, 262, 10)
    el.append(t(16, 276, "Nero = tagliato, grigio = visto, azzurro = vetro. Terreno e pavimento a ±0,00.", 2.4))
    pagine.append(pagina(el))

    html = os.path.join(SCR, "disegni-a4.html")
    with open(html, "w") as fh:
        fh.write('<!doctype html><html><head><meta charset="utf-8"><title>PRONTO</title><style>'
                 '@page { size: A4 portrait; margin: 0; } html, body { margin: 0; padding: 0; background: white; }'
                 'body { width: 210mm; } .foglio { width: 210mm; height: 296.9mm; padding: 5mm; box-sizing: border-box; overflow: hidden; page-break-after: always; }'
                 'svg { display: block; }</style></head><body>' +
                 "".join('<div class="foglio">%s</div>' % p for p in pagine) + "</body></html>")
    print("scritto", html)
    r = subprocess.run(["osascript", "-l", "JavaScript", os.path.join(QUI, "..", "html2pdf.js"), html, PDF],
                       capture_output=True, text=True)
    print(r.stdout, r.stderr, PDF)


if __name__ == "__main__":
    main()
