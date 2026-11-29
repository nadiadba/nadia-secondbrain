---
tipo: appunti
corso: Geometria descrittiva
anno: 1
semestre: 1
data: 2026-11-24
tags: [geometria-descrittiva, appunti, teoria]
---

# AX 4 - Piani e sezioni in assonometria

> [!info] Note collegate
> Precedente: [[AX 3 - La cavaliera frontale]] · Successiva: [[PR 1 - Gli elementi della prospettiva]]
>
> Esercizi: [[esercitazioni|Esercitazioni]] · Teoria collegata: [[PO 11 - Le sezioni dei solidi]] · [[PO 7 - Figure piane e solidi]] · [[AX 2 - La cavaliera militare]]
>
> Bozze delle lezioni: [[11-assonometria-cavaliera-e-sezioni-dei-solidi]] · [[15-sezioni-di-prisma-e-piramide-e-desargues]]

Capitolo 4 di 4 della teoria dell'assonometria. Lezioni: 10 e 24 novembre.

## 4.1 Le tracce dei piani in assonometria (10 e 24 novembre)

Le sezioni si risolvono trovando le intersezioni tra i piani. Per trovarle bisogna prima saper costruire i piani: è la cosa da saper fare prima ancora della sezione.

In assonometria i piani di riferimento sono i tre piani coordinati: il piano orizzontale xy (π₁) e i due piani verticali xz (π₂) e yz (π₃). Le tracce di un piano su di essi si scrivono con l'apice: t₁′α, t₂′α, t₃′α.

Il consiglio della docente è mettere sempre le lettere, perché aiuta moltissimo.

## 4.2 Riconoscere i piani delle facce (24 novembre)

### 4.2.1 Le facce verticali (24 novembre)

Per un piano verticale si prende lo spigolo di base della faccia, quello che sta a terra: il piano verticale lascia sul piano orizzontale la sua traccia, che sta proprio lì.

Ogni faccia laterale di un prisma retto dà quindi un piano proiettante in prima: la prima traccia passa per lo spigolo di base, e le altre tracce sono verticali, parallele a z′.

### 4.2.2 La faccia orizzontale (24 novembre)

Per il piano orizzontale della faccia superiore si considerano gli spigoli superiori:

- ogni spigolo superiore appartiene al piano, quindi la sua traccia sta sulla traccia del piano;
- un piano orizzontale ha le tracce sui piani verticali di riferimento, e queste tracce sono parallele all'asse x e all'asse y;
- quindi basta trovare due sole tracce, prolungando gli spigoli superiori fino ai piani di riferimento, e da lì costruire le parallele agli assi.

## 4.3 La regola delle sezioni (10 e 24 novembre)

Dopo aver affettato il solido con un piano, il risultato è una figura piana, e quella figura piana appartiene al piano secante. I suoi vertici stanno sugli spigoli del solido.

La regola è questa: le sezioni dei solidi si risolvono costruendo, di volta in volta, le intersezioni tra il piano secante e i piani che contengono le facce del solido. «Di volta in volta» significa una faccia alla volta.

Per ogni faccia:

1. si considera il piano che contiene la faccia;
2. si trova la retta di intersezione tra questo piano e il piano secante;
3. si cercano i punti in cui la retta di intersezione incontra gli spigoli della faccia che si sta considerando: quelli, e solo quelli, sono i punti della sezione.

Unendo i punti trovati faccia per faccia si ottiene la sezione.

Il terzo passaggio è quello in cui si sbaglia più facilmente. Sul disegno la retta di intersezione può sembrare che incontri altri spigoli, ma si sovrappone soltanto: contano solo gli spigoli della faccia che si sta considerando. Di quello che succede dentro la faccia non si sa nulla, ma la faccia ha i suoi spigoli, e sono quelli che aiutano.

Quando il solido è disposto parallelamente ai piani coordinati, le rette di intersezione su due facce opposte sono parallele tra loro, perché sono parallele le due facce.

## 4.4 Perché le sezioni si studiano in assonometria (10 novembre)

Gli esercizi sulle sezioni sono sempre accoppiati, in assonometria e in proiezioni ortogonali.

La sezione è la stessa nei due disegni, e cambia solo la sequenza delle operazioni. Nell'assonometria però la sezione si vede, mentre nelle proiezioni ortogonali non si percepisce.

Per questo conviene studiare bene le sezioni in assonometria, che sono più facili, e da lì passare alle proiezioni ortogonali.

## 4.5 Il parallelepipedo tagliato da un piano parallelo alla linea di terra (10 novembre)

Il piano secante α è parallelo alla linea di terra, cioè all'asse x: t₁′α e t₂′α sono parallele a x′, e t₃′α sta su π₃ e taglia y′ e z′.

La sequenza delle operazioni è questa:

1. si disegna il piano β che contiene la faccia anteriore del solido, cioè le sue tracce t₁′β (parallela a x′) e t₃′β (parallela a z′);
2. si trova la retta r in cui β incontra α: parte dal punto in cui t₃′α incontra t₃′β ed è parallela a x′; la sua proiezione assonometrica è r′;
3. si cercano i punti in cui r′ incontra gli spigoli della faccia anteriore: sono 1 e 2.

Poi si costruisce il piano γ della faccia posteriore e si ripete lo stesso ragionamento: la retta m′ incontra gli spigoli della faccia in 3 e 4.

I piani delle facce laterali non servono: sul fianco la retta di intersezione non può che passare da 4 a 1, e sull'altro da 2 a 3.

> [!example] Disegno 111 · Il piano parallelo alla LT taglia il parallelepipedo, nello spazio
> ![[b11-spazio-sezione-piano-parallelo-lt.svg|600]]
>
> α (in rosa) taglia il piano frontale δ della faccia anteriore lungo r, parallela alla LT, che incontra gli spigoli verticali in 1 e 2; sulla faccia posteriore la retta m dà 3 e 4.
> La sezione 1-2-3-4 è inclinata; la parte del solido sopra α (in grigio) si elimina.

> [!example] Disegno 112 · La stessa sezione in cavaliera militare (10 novembre, in aula)
> ![[b11-sezione-cavaliera-piano-parallelo-lt.svg|600]]
>
> Il piano β della faccia anteriore (t₁′β, t₃′β) incontra α lungo r′, parallela a x′, che dà 1 e 2; il piano γ della faccia posteriore dà m′ con 3 e 4.
> La sezione si ripassa con un segno forte e si campisce; la parte di solido sopra il piano si elimina.

## 4.6 Come si disegna la sezione (10 novembre)

Il disegno deve essere pulito, e si deve capire che cosa sono le cose disegnate:

- il solido e la sezione si disegnano con un segno nero e forte;
- le costruzioni si fanno con un filo leggero;
- la sezione si ripassa e si campisce con un tratteggio ordinato e fitto.

Le misure vanno tenute proporzionate. Conviene vedere prima dove passa il piano secante e decidere di conseguenza l'altezza del solido: se il solido è troppo basso il piano non lo taglia, e se il piano lo taglia poco sotto la faccia superiore non serve disegnarlo altissimo.

---

## Collegamenti

Le tracce dei piani e le loro intersezioni sono quelle delle proiezioni ortogonali, dal [[PO 4 - Il piano|piano]] all'[[PO 5 - L'appartenenza|appartenenza]]; le facce dei solidi e i loro piani sono riassunti in [[PO 7 - Figure piane e solidi]]. Il disegno del solido in assonometria segue la [[AX 2 - La cavaliera militare|cavaliera militare]] e la [[AX 3 - La cavaliera frontale|cavaliera frontale]].

Le stesse sezioni, risolte in proiezioni ortogonali ([[PO 11 - Le sezioni dei solidi]]) con la terza proiezione, con i piani verticali e con la piramide e il teorema di Desargues, sono nelle bozze [[11-assonometria-cavaliera-e-sezioni-dei-solidi]] e [[15-sezioni-di-prisma-e-piramide-e-desargues]]. Il libro della docente ha le sezioni in cavaliera militare nelle applicazioni 3 e 4 delle proiezioni assonometriche (allegato, pp. 166-173) e nelle applicazioni 24 e 25 delle proiezioni ortogonali (pp. 124-131), dove il prisma tagliato da un piano generico è risolto in proiezioni ortogonali e in cavaliera militare.

Le sezioni dei solidi sono la base geometrica delle piante e delle sezioni architettoniche che si disegnano per la casa da studiare ([[studio-villa-tugendhat|Villa Tugendhat]]).
