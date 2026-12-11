---
tipo: appunti
corso: Geometria descrittiva
anno: 1
semestre: 1
data: 2026-11-17
tags: [geometria-descrittiva, appunti, teoria]
---

# PR 1 - Gli elementi della prospettiva

> [!info] Note collegate
> Precedente: [[AX 4 - Piani e sezioni in assonometria]] · Successiva: [[PR 2 - Traccia e fuga delle rette]]
>
> Esercizi: [[esercitazioni|Esercitazioni]] · Teoria collegata: [[teoria-omologia]]
>
> Bozze delle lezioni: [[13-la-prospettiva-e-il-metodo-della-pianta]] · [[14-altezze-e-punto-di-misura-in-prospettiva]] · [[16-la-prospettiva-a-occhio-di-formica]]

Capitolo 1 di 8 della teoria della prospettiva. Lezioni: 17, 19 e 24 novembre.

Le cinque pagine raccolgono in ordine logico la teoria della prospettiva spiegata nelle lezioni dal 17 al 26 novembre. Si parte dagli elementi della prospettiva, si passa alla regola che regge tutto (la traccia e la fuga di una retta), poi al metodo della pianta, alle altezze e al punto di misura, e si arriva alla prospettiva a occhio di formica.

La prospettiva non è nel libro della docente: le fonti sono le lezioni. È l'argomento della Prova n. 3, giovedì 17 dicembre.

## 1.1 La prospettiva è una proiezione dal centro proprio (17 novembre)

Ogni metodo di rappresentazione è una proiezione: da un centro partono i raggi proiettanti, che portano i punti dello spazio su un piano (vedi [[teoria-omologia]], «Proiezioni coniche e cilindriche»).

- Se il centro è all'infinito, i raggi sono tutti paralleli: sono le proiezioni cilindriche, cioè le proiezioni ortogonali e l'assonometria.
- Se il centro è proprio, cioè a distanza finita, i raggi partono tutti da un punto: è la proiezione centrale (o conica), e da essa nasce la prospettiva.

Nella prospettiva il centro di proiezione è l'occhio di chi guarda. Per questo la prospettiva è il metodo più vicino a come vediamo, e a una fotografia.

C'è una differenza importante con l'assonometria (ripasso del 24 novembre):

- in assonometria le rette parallele nella realtà restano parallele nel disegno;
- in prospettiva le rette parallele perdono il parallelismo: nel disegno concorrono in un punto, la loro fuga.

La notazione è quella dell'omologia: la prospettiva di un punto A si scrive con l'apice, A′.

## 1.2 Il punto di vista, il quadro e il geometrale (17 novembre)

Gli elementi nello spazio sono tre.

1. Il punto di vista O: è l'occhio dell'osservatore (alla lavagna, «l'omino»). Sta a una certa altezza h da terra e a una certa distanza d dal quadro.
2. Il quadro (o piano di quadro): è un piano verticale, messo tra l'osservatore e l'oggetto. È il foglio da disegno: tutto quello che si disegna sta sul quadro.
3. Il geometrale: è il piano orizzontale di terra, su cui stanno l'osservatore e gli oggetti.

La prospettiva di un punto P è il punto P′ in cui il raggio proiettante OP buca il quadro.

> [!example] Disegno 140 · Gli elementi della prospettiva nello spazio
> ![[b13-spazio-elementi-della-prospettiva.svg|600]]
>
> Il quadro è verticale, il geometrale orizzontale; O sta all'altezza h e alla distanza d dal quadro.
> Il raggio da O al punto P buca il quadro in P′, la prospettiva di P.

## 1.3 L'orizzonte e la fondamentale (17 e 19 novembre)

Sul quadro ci sono due rette orizzontali, che sono il riferimento di ogni prospettiva: per disegnare sul piano di quadro servono orizzonte e fondamentale.

- La fondamentale è la retta in cui il quadro taglia il geometrale. È la traccia del piano geometrale sul quadro, quindi sulla fondamentale le misure sono vere.
- L'orizzonte è la retta in cui il quadro è tagliato dal piano orizzontale che passa per l'occhio, il piano d'orizzonte. Sta sopra la fondamentale, alla distanza h, l'altezza dell'occhio.

La distanza tra orizzonte e fondamentale dice dunque quanto è alto l'osservatore rispetto all'oggetto. Per deciderla si può usare uno schema laterale, in cui si vedono di profilo l'omino, il quadro e l'oggetto (vedi [[PR 4 - Le altezze e il punto di misura]]).

Sul foglio la fondamentale conviene metterla almeno un paio di centimetri sotto l'orizzonte, così si vede bene che cosa succede dentro.

## 1.4 Il punto principale O₀, la distanza e O* (17 novembre)

Il punto O₀ («O con zero») è il punto principale. È il piede della perpendicolare condotta da O al quadro, e sta sull'orizzonte, perché la perpendicolare è orizzontale.

La distanza d tra O e O₀ è la distanza del punto di vista dal quadro.

Sul foglio non si può disegnare O, che sta fuori dal quadro. Allora si ribalta, come si fa con i piani nelle proiezioni ortogonali ([[PO 8 - Il ribaltamento]]):

1. il piano d'orizzonte, che contiene O, gira intorno all'orizzonte, che fa da cerniera;
2. si appoggia sul quadro, come una pagina;
3. O arriva in O* («O asterisco»), sulla verticale di O₀, alla distanza d da O₀.

Con centro in O₀ e raggio uguale alla distanza d si disegna il cerchio di distanza, intero. O* sta sul cerchio.

Il ribaltamento non deforma le figure che stanno nel piano d'orizzonte: per questo in O* si leggono gli angoli veri (vedi [[PR 2 - Traccia e fuga delle rette]]).

> [!example] Disegno 141 · O ribaltato diventa O*: il cerchio di distanza
> ![[b13-spazio-ribaltamento-di-o-e-cerchio-di-distanza.svg|600]]
>
> Il piano d'orizzonte ruota intorno all'orizzonte e si appoggia sul quadro: O descrive un quarto di cerchio e arriva in O*, sotto O₀, alla distanza d.
> Con centro O₀ e raggio d si traccia il cerchio di distanza; le rette da O a 45° arrivano sull'orizzonte proprio sul cerchio, nei punti di distanza.

## 1.5 Sul foglio: la pianta e la prospettiva insieme (17 novembre)

Nel metodo della pianta si disegnano sullo stesso foglio due cose:

- la pianta, cioè la figura vista dall'alto, con la linea del quadro e il punto di vista O;
- la prospettiva, sul quadro, tra orizzonte e fondamentale.

La docente fa coincidere la linea del quadro in pianta con l'orizzonte: è una linea unica, «lunga lunga lunga». Allora O, visto dall'alto, cade proprio dove sta O*. La distanza che si vede in pianta è uguale alla distanza sul quadro.

Il fatto che O e O* coincidano non è una cosa geometrica: è solo una comodità. Si potrebbe disegnare la pianta più in basso, per avere più spazio; l'importante è che il disegno sia chiaro.

Il foglio si imposta così:

1. si traccia l'orizzonte, che è anche la linea del quadro in pianta;
2. si mette la fondamentale sotto, almeno a un paio di centimetri;
3. si segna O₀ e, sotto, alla distanza d, O* (che coincide con O della pianta);
4. con centro O₀ e raggio d si disegna il cerchio di distanza;
5. sopra l'orizzonte si disegna la pianta della figura.

---

## Collegamenti

La prospettiva è la proiezione dal centro proprio vista in [[teoria-omologia]]: proiettando da un centro una figura su un piano si ottiene una prospettività, e la notazione con l'apice (A′) è la stessa dell'omologia. Il ribaltamento del piano d'orizzonte, che porta O in O*, segue la stessa logica dei ribaltamenti dei piani in [[PO 8 - Il ribaltamento]].

Il percorso lezione per lezione è nelle bozze [[13-la-prospettiva-e-il-metodo-della-pianta]], [[14-altezze-e-punto-di-misura-in-prospettiva]] e [[16-la-prospettiva-a-occhio-di-formica]]. Il prossimo passo è la regola che permette di disegnare ogni retta: la traccia e la fuga, in [[PR 2 - Traccia e fuga delle rette]].
