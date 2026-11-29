---
tipo: appunti
corso: Geometria descrittiva
anno: 1
semestre: 1
data: 2026-11-10
tags: [geometria-descrittiva, appunti, teoria]
---

# AX 1 - Principi e assonometria ortogonale

> [!info] Note collegate
> Precedente: [[PO 11 - Le sezioni dei solidi]] · Successiva: [[AX 2 - La cavaliera militare]]
>
> Esercizi: [[esercitazioni|Esercitazioni]] · Teoria collegata: [[teoria-omologia]] · [[PO 8 - Il ribaltamento]]
>
> Bozze delle lezioni: [[11-assonometria-cavaliera-e-sezioni-dei-solidi]]

Capitolo 1 di 4 della teoria dell'assonometria. Lezione: 10 novembre (l'assonometria ortogonale era cominciata il 5 novembre, ma quella parte non è registrata).

Le quattro pagine raccolgono in ordine logico la teoria dell'assonometria spiegata nelle lezioni dal 5 al 24 novembre. Si parte da che cos'è un'assonometria e da come si distinguono l'ortogonale e l'obliqua; poi si studiano le due assonometrie oblique che si usano davvero, la cavaliera militare e la cavaliera frontale, ciascuna con i suoi due metodi; infine si vede come si riconoscono i piani delle facce e come si costruiscono le sezioni dei solidi in assonometria.

L'assonometria è l'argomento della Prova n. 2 (giovedì 26 novembre).

## 1.1 Gli elementi dell'assonometria (10 novembre)

L'assonometria è una proiezione cilindrica, cioè con il centro di proiezione all'infinito: i raggi proiettanti sono tutti paralleli tra loro.

Per ogni assonometria bisogna sempre immaginare tre cose:

- la terna degli assi x, y, z, ortogonali tra loro, che si incontrano nell'origine O: è il sistema di riferimento a cui è riferito l'oggetto;
- il piano di quadro, cioè il piano su cui si proietta, che è il foglio da disegno;
- la direzione di proiezione, con cui l'oggetto e gli assi si proiettano sul quadro.

Gli assi proiettati sul quadro si chiamano assi assonometrici e si scrivono con l'apice: x′, y′, z′, con l'origine in O′. Anche i punti proiettati hanno l'apice: P′ è la proiezione assonometrica di P.

Nello spazio le unità di misura su x, y e z sono uguali. Sugli assi assonometrici, invece, possono cambiare: ogni assonometria si costruisce sapendo di quanto cambia l'unità di misura su ciascun asse.

Gli elementi ribaltati sul quadro si scrivono con l'asterisco, come nel ribaltamento: x\*, y\*, z\*, O\*, e l'unità vera ribaltata u\*.

## 1.2 Assonometria ortogonale e assonometria obliqua (10 novembre)

Le assonometrie si distinguono in base alla direzione di proiezione rispetto al quadro:

- se la direzione è perpendicolare al quadro, l'assonometria è ortogonale;
- se la direzione è obliqua rispetto al quadro, l'assonometria è obliqua.

Gli aggettivi «ortogonale» e «obliqua» si riferiscono quindi alla direzione di proiezione rispetto al quadro, non all'angolo tra gli assi.

> [!example] Disegno 100 · La direzione di proiezione, ortogonale e obliqua
> ![[ap-ax-direzione-ortogonale-obliqua.svg|600]]
>
> Schema proposto, non disegnato a lezione: il quadro è visto di taglio, come una linea.
> A sinistra i raggi sono perpendicolari al quadro (assonometria ortogonale); a destra sono paralleli tra loro ma inclinati (assonometria obliqua).

Le assonometrie che si usano sono tre famiglie:

- l'assonometria ortogonale, con il quadro in posizione generica rispetto agli assi;
- la cavaliera militare, obliqua, con il quadro che coincide con il piano orizzontale: la pianta resta vera;
- la cavaliera frontale, obliqua, con il quadro che coincide con un piano verticale: il prospetto resta vero.

> [!example] Disegno 101 · Lo stesso cubo in tre assonometrie
> ![[ap-ax-tre-assonometrie-cubo.svg|600]]
>
> Schema proposto, non disegnato a lezione.
> Nell'ortogonale isometrica tutti gli spigoli si accorciano allo stesso modo; nella cavaliera militare la faccia superiore (in grigio) resta un quadrato vero e si riduce solo l'altezza; nella cavaliera frontale resta vera la faccia davanti (in azzurro) e si riduce solo la profondità.

## 1.3 Il triangolo delle tracce e l'ortocentro (10 novembre)

Nell'assonometria ortogonale il quadro è in posizione generica rispetto alla terna degli assi, e la direzione di proiezione è perpendicolare al quadro.

Il quadro taglia i tre assi in tre punti, X, Y e Z. Il triangolo che li unisce si chiama triangolo delle tracce.

Proprio perché la proiezione è ortogonale, la proiezione dell'origine, O′, cade nell'ortocentro del triangolo delle tracce, cioè nel punto in cui si incontrano le sue altezze.

Per trovarlo:

1. dai vertici del triangolo si mandano le perpendicolari ai lati opposti;
2. dove si incontrano c'è O′;
3. gli assi assonometrici x′, y′, z′ sono le rette che da O′ vanno ai vertici: stanno quindi sulle altezze del triangolo.

È una condizione importante, perché permette di capire quale assonometria si può disegnare.

> [!example] Disegno 102 · Il quadro taglia i tre assi
> ![[b11-spazio-ortogonale-triangolo-tracce.svg|600]]
>
> Il quadro (in blu) taglia gli assi in X, Y e Z: XYZ è il triangolo delle tracce.
> La proiettante da O, perpendicolare al quadro, lo buca in O′, che è l'ortocentro di XYZ; O′X, O′Y, O′Z sono gli assi x′, y′, z′.

## 1.4 Isometria, dimetria, trimetria (10 novembre)

Nell'assonometria ortogonale le unità di misura subiscono sempre un accorciamento e mai un allungamento, proprio perché la proiezione è ortogonale.

Di quanto si accorciano dipende dalla forma del triangolo delle tracce:

- triangolo equilatero: l'accorciamento è uguale su tutti e tre gli assi, e l'assonometria è isometrica;
- triangolo isoscele: l'accorciamento è uguale su due assi e diverso sul terzo, e l'assonometria è dimetrica;
- triangolo scaleno: l'accorciamento è diverso su tutti e tre gli assi, e l'assonometria è trimetrica.

La docente disegna quasi sempre un triangolo scaleno, oppure un isoscele un po' più largo, con una variazione più piccola sugli assi.

## 1.5 Gli accorciamenti con il ribaltamento dei piani coordinati (10 novembre)

Trovato O′, bisogna trovare di quanto si accorcia l'unità di misura su ogni asse. Il procedimento si basa sul [[PO 8 - Il ribaltamento|ribaltamento]].

Ognuna delle tre facce del triedro è un triangolo rettangolo in O che ha un lato sul quadro: per la faccia xOy è il lato XY.

Si ribalta la faccia sul quadro facendola ruotare intorno a XY, che fa da cerniera:

- il vertice ribaltato O\* sta sulla perpendicolare a XY condotta da O′, perché nel ribaltamento ogni punto si muove su un piano perpendicolare alla cerniera;
- O\* vede il lato XY sotto un angolo retto, perché l'angolo in O è di 90 gradi: quindi sta sulla semicirconferenza che ha XY come diametro.

O\*X e O\*Y sono gli assi ribaltati x\* e y\*, e su di loro le misure sono vere.

Si prende l'unità di misura vera, la si segna su x\* e su y\* (u\*x e u\*y) e la si riporta sugli assi assonometrici con le perpendicolari alla cerniera XY: si trovano le unità accorciate u′x e u′y.

Tra la faccia ribaltata e la sua proiezione c'è infatti un'affinità ortogonale, che ha per asse la cerniera e il centro all'infinito nella direzione perpendicolare all'asse (vedi [[teoria-omologia]]).

Per l'asse z si fa lo stesso con un'altra faccia, per esempio yOz, ribaltata intorno al lato YZ: si trova z\* e da lì l'unità accorciata u′z.

Nell'assonometria dimetrica basterebbe ribaltare un solo piano verticale, perché le unità su x′ e y′ sono uguali; il ribaltamento del piano orizzontale serve comunque per disegnare la pianta, che è legata alla pianta assonometrica da un'affinità ortogonale (libro della docente, applicazione 13, p. 207).

> [!example] Disegno 103 · Il triangolo delle tracce e i ribaltamenti (come nella scheda della docente)
> ![[b11-ortogonale-ribaltamento-piani-coordinati.svg|600]]
>
> La semicirconferenza di diametro XY e il prolungamento di z′ danno O\*; su x\* e y\* si segna l'unità vera e la si riporta su x′ e y′ con le perpendicolari a XY.
> Con la faccia yOz si trova allo stesso modo u′z. Le tre unità accorciate sono diverse: il triangolo è scaleno e l'assonometria è trimetrica.

## 1.6 L'assonometria obliqua generica e il teorema di Pohlke (10 novembre)

Se la direzione di proiezione è obliqua e il quadro è in posizione generica rispetto alla terna degli assi, l'assonometria si chiama obliqua generica, e non si usa mai.

Il motivo è che, non essendo ortogonale la proiezione, O′ non è più l'ortocentro del triangolo delle tracce. Bisognerebbe fare un'operazione in più:

- trovare l'affinità tra il ribaltamento e il quadro, che in questo caso non è ortogonale ma obliqua, e cercarne la direzione;
- oppure considerare la proiezione ortogonale del centro di proiezione.

Non è un'operazione complicata, ma richiede più passaggi.

Le assonometrie oblique che si usano, e moltissimo, sono quelle in cui il quadro coincide con uno dei piani coordinati: la cavaliera militare e la cavaliera frontale.

In queste il triangolo delle tracce non serve. Vale infatti il teorema di Pohlke: la terna degli assi si può disegnare in qualunque modo, con le unità di misura che si vogliono, ed esisterà sempre una direzione di proiezione che la genera.

---

## Collegamenti

L'assonometria ortogonale si regge sul ribaltamento e sull'omologia di ribaltamento di [[PO 8 - Il ribaltamento]]: le facce del triedro si ribaltano sul quadro intorno ai lati del triangolo delle tracce, e tra la faccia ribaltata e la sua proiezione c'è un'affinità ortogonale, la stessa di [[teoria-omologia]] e del tutorial [[02-affinita-ortogonale-passo-passo]].

L'idea dei tre centri di proiezione all'infinito è quella del metodo di Monge ([[PO 1 - Il metodo di Monge]]), dove il triedro si disegnava già alla lavagna con un'assonometria particolare. Il percorso della lezione è nella bozza [[11-assonometria-cavaliera-e-sezioni-dei-solidi]].

Il prossimo passo è la cavaliera militare, la più usata delle assonometrie oblique.
