---
tipo: bozza
corso: Geometria descrittiva
anno: 1
semestre: 1
data: 2026-12-01
tags: [geometria-descrittiva, bozza]
---

# La prospettiva a quadro orizzontale

> [!info] Note collegate
> Sbobina: [[17-prospettiva-quadro-orizzontale]]
>
> Bozza precedente: [[16-la-prospettiva-a-occhio-di-formica]] · Bozza successiva: [[18-prospettiva-a-quadro-inclinato-e-centrale]] · Prospettiva, le lezioni prima: [[13-la-prospettiva-e-il-metodo-della-pianta]] · [[14-altezze-e-punto-di-misura-in-prospettiva]]
>
> Argomenti collegati: [[02-proiezioni-e-omologia-schema]] · [[09-ribaltamento-del-piano-generico]] · [[11-assonometria-cavaliera-e-sezioni-dei-solidi]] · [[studio-villa-tugendhat]]

La lezione di martedì 1 dicembre è dedicata alla prospettiva a quadro orizzontale. La registrazione è molto scarsa: dell'ora e venti di lezione restano circa venti minuti di parlato, spesso coperti dal brusio. Si capiscono però i due passaggi principali:

- l'altezza di uno spigolo si trova ribaltando sul foglio la «squadretta» che sta in piedi sul quadro, con dentro lo spigolo;
- tutto il resto si ricava con un'omotetia di centro O₀, senza altri ribaltamenti.

Alla fine la classe prova da sola con una pianta rettangolare.

Si usa quello che si è visto nelle lezioni precedenti (bozze [[13-la-prospettiva-e-il-metodo-della-pianta|13]] e [[14-altezze-e-punto-di-misura-in-prospettiva|14]]):

- O₀, il piede della perpendicolare dall'occhio al quadro;
- O*, l'occhio ribaltato sul quadro, e il cerchio di distanza;
- la fuga delle rette perpendicolari al quadro, che è O₀.

Si usano anche il ribaltamento delle proiezioni ortogonali (bozza [[09-ribaltamento-del-piano-generico|09]]) e l'omotetia (bozza [[02-proiezioni-e-omologia-schema|02]]). Questa prospettiva fa parte di quelle previste per le tavole d'esame. Serve anche per la Prova n. 3 di giovedì 17 dicembre: il 3 dicembre la docente dice che nell'esercitazione del 17 sulle prospettive «ci sono tutte».

## IL QUADRO ORIZZONTALE

### Il quadro coincide con il geometrale

Nella prospettiva a quadro verticale il quadro sta in piedi davanti a chi guarda. Nella prospettiva a quadro orizzontale, invece, il quadro è steso: è orizzontale e coincide con il piano geometrale, quello su cui appoggia la pianta. Chi guarda sta sopra, e guarda verso il basso.

Che cosa cambia?

- La pianta sta sul quadro. Tutto quello che sta sul quadro si disegna in vera grandezza, quindi la pianta si disegna in scala, così com'è. Come dice la docente, «la cosa bella» di questa prospettiva è che si parte da una pianta in scala: se c'è un cerchio resta un cerchio, qualunque cosa sia, la pianta ha la stessa forma.
- L'occhio O sta sopra il quadro, alla distanza d. Il piede della perpendicolare da O al quadro è O₀. Guardato dall'alto, O cade proprio in O₀: è un punto.
- Il cerchio di distanza ha centro O₀ e raggio d, come sempre. È il limite dentro cui il disegno non si deforma.

### Le verticali vanno verso O₀

Gli spigoli verticali di un solido sono perpendicolari al quadro, perché il quadro è orizzontale. Dove hanno la fuga le rette perpendicolari al quadro? La docente ricorda che si sa già dalla prospettiva a quadro verticale: in O₀.

Quindi nella prospettiva a quadro orizzontale:

- il piede di ogni spigolo verticale sta sulla pianta, cioè sul quadro, e resta dov'è;
- lo spigolo in prospettiva sta sulla retta che va dal piede verso O₀;
- la cima dello spigolo sta su quella retta, ma dalla parte opposta a O₀, oltre il piede.

Il punto difficile è proprio questo: si sa che la cima starà su quella retta, ma non si sa dove. Per trovarla serve un ribaltamento.

> [!example] Disegno 1 · Il disegno nello spazio: il solido sul quadro orizzontale e la sua prospettiva
> ![[b17-spazio-solido-quadro-orizzontale.svg|620]]
>
> 1. Il quadro è orizzontale e coincide con il geometrale. Il solido (in nero) appoggia sul quadro; l'occhio O sta sopra O₀, alla distanza d.
> 2. La base del solido sta sul quadro: la sua prospettiva coincide con la pianta.
> 3. I raggi visivi da O per le cime degli spigoli arrivano sul quadro più lontano da O₀ dei piedi. La faccia superiore in prospettiva (in rosso) è più grande della pianta, e gli spigoli verticali diventano segmenti sulle rette che escono da O₀.

### La parte alta cresce

La docente chiede alla classe: il segmento in alto, in prospettiva, crescerà o diminuirà? Crescerà, perché si parte dalla base, che sta sul quadro, e la cima è più vicina all'occhio.

Per vederlo basta guardare di lato il triangolo formato dall'occhio O, da O₀ e dal piede B di uno spigolo. Il raggio che parte da O e passa per la cima L dello spigolo scende fino al quadro e lo tocca in L′, oltre B. Quindi L′ è più lontano da O₀ di B: la cima in prospettiva «esce» verso l'esterno.

Di quanto? I triangoli O O₀ L′ e L B L′ sono simili, perché OO₀ e LB sono tutti e due perpendicolari al quadro. Ne viene che la distanza di L′ da O₀ è la distanza di B da O₀ moltiplicata per

$$
k = \frac{d}{d - h}
$$

dove d è la distanza dell'occhio dal quadro e h è l'altezza dello spigolo. Il numero k è sempre maggiore di 1, perché d − h è minore di d: per questo la parte alta cresce. Più lo spigolo è alto, più cresce.

> [!example] Disegno 2 · Di lato: la squadretta O O₀ B in vera forma
> ![[b17-di-lato-perche-cresce.svg|620]]
>
> 1. O₀B sta sul quadro; OO₀ (la distanza d) e lo spigolo BL (l'altezza h) sono perpendicolari al quadro.
> 2. Il raggio da O per L arriva sul quadro in L′, oltre B: la cima in prospettiva è più lontana da O₀ del piede.
> 3. Questo triangolo, visto così, è proprio la squadretta che si ribalta sul foglio nel capitolo seguente.

## L'ALTEZZA CON IL RIBALTAMENTO DELLA SQUADRETTA

### La squadretta in piedi sul foglio

Il triangolo O O₀ B del disegno precedente sta in un piano perpendicolare al quadro. Sul foglio, che è il quadro visto dall'alto, non si vede: la docente lo dice così, è «come se io avessi sopra il triangolo che non vedo», perché è perpendicolare a chi guarda.

Per lavorarci bisogna ribaltarlo sul foglio. La docente usa l'immagine della squadretta in piedi sul foglio:

- un cateto è la retta O₀B, che sta sul quadro (sul foglio);
- l'altro cateto è la direzione del raggio principale, OO₀, lungo d e perpendicolare al foglio;
- la squadretta contiene anche un altro piccolo segmento: lo spigolo verticale BL, alto h.

Si fa ruotare la squadretta intorno al cateto O₀B, finché non si stende sul foglio. Ruotando, O va in O*. Nella stessa rotazione, e nella stessa direzione, ricade sul foglio anche lo spigolo BL, che arriva in L*. Come dice la docente, insieme alla distanza «si ribalta anche l'altezza che io sto considerando».

> [!example] Disegno 3 · Il disegno nello spazio: la squadretta e il suo ribaltamento
> ![[17-quadro-orizzontale-spazio-squadretta.svg|620]]
>
> 1. La squadretta O O₀ B è in piedi sul quadro, con lo spigolo BL dentro.
> 2. Si ribalta intorno a O₀B: O va in O*, L va in L*.
> 3. La retta O₀B, che è la cerniera, non si muove. Per questo il raggio O*L* incontra O₀B nello stesso punto L′ in cui il raggio vero OL incontrava il quadro.

### Il ribaltamento: O* e l'altezza vera

Sul foglio il ribaltamento si fa così.

1. Si traccia la retta O₀B.
2. In O₀ si manda la perpendicolare a O₀B e si stacca la distanza d: si trova O*. Sta sul cerchio di distanza, perché dista d da O₀.
3. In B si manda la perpendicolare a O₀B, dalla stessa parte di O* (cioè parallelamente a O₀O*), e si stacca l'altezza vera h dello spigolo: si trova L*.
4. Si traccia il raggio da O* a L* e lo si prolunga fino alla retta O₀B: lì c'è L′, la cima dello spigolo in prospettiva.

Perché funziona? Il ribaltamento è una rotazione: non cambia né le lunghezze né gli angoli, quindi la squadretta ribaltata è uguale a quella vera, vista in vera forma. Inoltre i punti della cerniera O₀B restano fermi. Il punto L′ sta sulla cerniera, quindi è lo stesso prima e dopo il ribaltamento.

Da che parte si ribalta? Si può ribaltare da una parte o dall'altra della retta O₀B. La docente dice alla classe «fatelo in basso»: conviene scegliere una parte libera del foglio, così la squadretta ribaltata non si sovrappone alla pianta. L'altezza, poi, «fatela a piacere»: nell'esercizio la si sceglie.

## UN SOLO RIBALTAMENTO, POI L'OMOTETIA

### La parete AB: la cima è parallela alla base

La docente disegna una parete verticale AB. La base AB sta sul quadro, quindi in prospettiva resta dov'è, in vera grandezza. Gli spigoli verticali per A e per B stanno sulle rette che vanno da A e da B verso O₀; la docente le chiama r e s.

La cima L dello spigolo per B si trova con il ribaltamento della squadretta, come si è visto: si trova L′.

Per la cima N dello spigolo per A si potrebbe fare la stessa cosa, con un altro ribaltamento. Ma non serve, perché dal punto di vista geometrico il passaggio dalla base alla cima è un'omotetia:

- il centro dell'omotetia è O₀;
- l'asse è all'infinito.

In un'omotetia le rette corrispondenti sono parallele. Quindi la cima NL della parete è parallela alla base AB, e basta:

1. da L′ mandare la parallela ad AB;
2. prolungare la retta O₀A oltre A;
3. dove le due rette si incontrano c'è N′.

La parete in prospettiva è il quadrilatero A B L′ N′. La cima N′L′ è più lunga della base AB, perché è più vicina all'occhio: è la base ingrandita del fattore k visto prima.

> [!example] Disegno 4 · Il disegno alla lavagna: la parete AB con un ribaltamento e l'omotetia
> ![[17-quadro-orizzontale-parete-omotetia.svg|620]]
>
> 1. La base AB sta sul quadro e resta in vera grandezza.
> 2. L′ si trova con il ribaltamento della squadretta O₀ B O* e del segmento BL*.
> 3. N′ si trova con l'omotetia: da L′ la parallela ad AB fino alla retta O₀A.

### La pianta rettangolare passo per passo

Dopo la parete, la docente chiede di disegnare una pianta rettangolare e di fare «lo stesso ragionamento, sempre». La classe deve tirare su un solido a partire dalla pianta, cioè dal rettangolo visto dall'alto. La docente raccomanda di cominciare da una linea, cioè da una sola costruzione, come si è fatto per la parete, e non da tutto insieme.

Il procedimento è questo, con la pianta ABCD e la faccia superiore EFGH (E sopra A, F sopra B, e così via).

> [!example] Disegno 5 · Passo 1: la pianta in scala, O₀ e il cerchio di distanza
> ![[b17-passo-1.svg|620]]
>
> La pianta ABCD si disegna in scala: sta sul quadro. Si fissa O₀ e si traccia il cerchio di distanza, di centro O₀ e raggio d.

> [!example] Disegno 6 · Passo 2: la squadretta ribaltata
> ![[b17-passo-2.svg|620]]
>
> Si sceglie lo spigolo per B e si traccia la retta O₀B. In O₀ la perpendicolare a O₀B, lunga d, dà O*, sul cerchio di distanza.

> [!example] Disegno 7 · Passo 3: l'altezza ribaltata e la cima F′
> ![[b17-passo-3.svg|620]]
>
> In B la perpendicolare a O₀B, dalla stessa parte di O*, lunga h, dà F*. Il raggio O*F*, prolungato, incontra la retta O₀B in F′.

> [!example] Disegno 8 · Passo 4: l'omotetia di centro O₀
> ![[b17-passo-4.svg|620]]
>
> Da F′ le parallele ad AB e a BC fino alle rette O₀A e O₀C danno E′ e G′; da E′ la parallela a BC fino alla retta O₀D dà H′. Si ripassano gli spigoli visti e si tratteggiano quelli nascosti.

Che cosa si vede alla fine?

- La faccia superiore E′F′G′H′ è un rettangolo come la pianta, solo più grande, perché è un'omotetia della pianta.
- L'occhio guarda dall'alto, quindi la faccia superiore si vede tutta.
- Delle facce laterali si vedono solo quelle rivolte verso O₀. Le altre restano nascoste sotto la faccia superiore, e i loro spigoli si tratteggiano.

Durante l'esercitazione la docente nota che molti hanno calcato troppo: si ripassa scuro solo quello che si vede, il resto resta leggero.

## LA PROSPETTIVA A QUADRO ORIZZONTALE NELLE TAVOLE

Le indicazioni per le tavole d'esame mettono la prospettiva a quadro orizzontale tra le prospettive da usare. Disegnato il cerchio di distanza, si possono fare due cose:

- le prospettive dei vari piani della casa, ridisegnando le relative piante dentro il cerchio;
- una prospettiva vista dall'alto, del volume intero o sezionato, e poi, usando lo stesso O₀, una prospettiva frontale.

Le stesse indicazioni ricordano che la pianta staccata dalle proiezioni ortogonali può servire sia per un'assonometria militare sia per una prospettiva a quadro orizzontale: in tutti e due i casi la pianta resta in vera forma.

## ESERCIZIO-TIPO RISOLTO

L'esercizio è quello che la docente fa fare in classe: una pianta rettangolare, da cui si tira su il solido con un solo ribaltamento e l'omotetia.

> [!example] Esercizio · Il parallelepipedo a quadro orizzontale
> Un parallelepipedo a base rettangolare ABCD (AB = 4 cm, BC = 3 cm) è alto h = 2 cm e appoggia sul geometrale. Il quadro è orizzontale e coincide con il geometrale; l'occhio sta 10 cm sopra il quadro (d = 10 cm). O₀ sta 2 cm a destra e 3,5 cm sopra il vertice B; il lato AB è orizzontale sul foglio, con A a sinistra di B, e C sopra B. Disegna la prospettiva del parallelepipedo e trova le misure della faccia superiore in prospettiva.
>
> ![[b17-esercizio-parallelepipedo.svg|620]]

> [!success]- Soluzione
> Risultato: la faccia superiore E′F′G′H′ è un rettangolo di 5 × 3,75 cm, con i lati paralleli a quelli della pianta: è la pianta ingrandita di 1,25 volte a partire da O₀. F′ sta sulla retta O₀B, 0,5 cm a sinistra e 0,875 cm sotto B. Si vedono la faccia superiore e le facce BC e CD, rivolte verso O₀; le facce AB e DA sono nascoste.
>
> Come si arriva:
> 1. Si disegna la pianta ABCD in scala, 4 × 3 cm, e si segna O₀ 2 cm a destra e 3,5 cm sopra B. Si traccia il cerchio di distanza, di centro O₀ e raggio 10 cm. Perché: la pianta sta sul quadro, quindi è in vera grandezza.
> 2. Si traccia la retta O₀B. In O₀ si manda la perpendicolare a O₀B, verso la parte libera del foglio, e si staccano 10 cm: è O*. Perché: è l'occhio ribaltato insieme alla squadretta O O₀ B.
> 3. In B si manda la perpendicolare a O₀B, dalla stessa parte di O*, e si staccano 2 cm: è F*. Perché: lo spigolo BF ruota insieme alla squadretta e arriva sul foglio in vera grandezza.
> 4. Si traccia il raggio O*F* e lo si prolunga fino alla retta O₀B, oltre B: è F′. Perché: la cerniera O₀B non si muove nel ribaltamento, quindi il punto in cui il raggio la incontra è la cima vera in prospettiva.
> 5. Da F′ si manda la parallela ad AB fino alla retta O₀A (prolungata oltre A): è E′. Da F′ la parallela a BC fino alla retta O₀C: è G′. Da E′ la parallela a BC fino alla retta O₀D: è H′. Perché: il passaggio dalla pianta alla faccia superiore è un'omotetia di centro O₀ e asse all'infinito, quindi i lati corrispondenti sono paralleli.
> 6. Controllo delle misure: k = d / (d − h) = 10 / 8 = 1,25. Quindi E′F′ = 4 × 1,25 = 5 cm e F′G′ = 3 × 1,25 = 3,75 cm. Perché: le distanze da O₀ si moltiplicano tutte per k.
> 7. Si ripassano gli spigoli visti: tutta la faccia superiore, le facce BC e CD, gli spigoli B F′, C G′, D H′. Si tratteggiano gli spigoli AB, DA e A E′, che stanno sotto la faccia superiore. Perché: dall'alto si vedono solo le facce laterali rivolte verso O₀.

## ERRORI DA EVITARE

Le avvertenze di questa lezione:

- le verticali non restano verticali: sono perpendicolari al quadro e vanno verso O₀; la cima di uno spigolo sta oltre il piede, dalla parte opposta a O₀;
- la parte alta cresce, non diminuisce: è più vicina all'occhio;
- per l'altezza si ribalta la squadretta intorno alla retta O₀B; O* sta sulla perpendicolare a O₀B in O₀, e L* sulla perpendicolare in B, dalla stessa parte di O*;
- non si fa un ribaltamento per ogni spigolo: ne basta uno, poi si usa l'omotetia di centro O₀, con le parallele ai lati della pianta;
- si comincia da una linea, una costruzione alla volta;
- non si calca: si ripassa scuro solo quello che si vede, le linee di costruzione restano leggere;
- il disegno deve restare dentro il cerchio di distanza, come in tutte le prospettive.

## Collegamenti

La prospettiva a quadro orizzontale usa gli stessi elementi della prospettiva a quadro verticale delle bozze [[13-la-prospettiva-e-il-metodo-della-pianta|13]] e [[14-altezze-e-punto-di-misura-in-prospettiva|14]]: O₀, O* e il cerchio di distanza, e la fuga in O₀ delle rette perpendicolari al quadro. Solo che qui le rette perpendicolari al quadro sono gli spigoli verticali, e la pianta, che sta sul quadro, non ha più bisogno di essere costruita: è già in vera grandezza. Con il quadro verticale si costruiva la pianta e si misuravano le altezze sulla traccia del piano verticale (come nella [[16-la-prospettiva-a-occhio-di-formica|prospettiva a occhio di formica]]); qui è il contrario, la pianta è gratis e il lavoro è tutto nelle altezze.

La squadretta che si ribalta sul foglio è la stessa idea del [[09-ribaltamento-del-piano-generico|ribaltamento del piano generico]] delle proiezioni ortogonali, dove una squadretta con un cateto sul piano orizzontale si stendeva intorno alla traccia, e del triangolo che dà la direzione di proiezione nella [[11-assonometria-cavaliera-e-sezioni-dei-solidi|cavaliera militare]], anche lei a quadro orizzontale. Il passaggio dalla pianta alla faccia superiore è un'[[02-proiezioni-e-omologia-schema|omotetia]], cioè un'omologia con il centro proprio (O₀) e l'asse all'infinito: la stessa che lega una sezione orizzontale di una piramide alla sua base.

Nelle tavole d'esame questa prospettiva permette di disegnare tutti i piani della casa partendo dalle piante in scala. Per [[studio-villa-tugendhat|Villa Tugendhat]], che ha più livelli, ogni pianta del raccoglitore può diventare una prospettiva dall'alto dentro lo stesso cerchio di distanza.

## Materiale usato

I file della cartella `materiale` da cui viene questa bozza (si aprono solo sul computer dove c'è il materiale).

- [[REDAZIONE TAVOLE E RIEPILOGO ELABORATI D'ESAME   26-27.pdf]]: le indicazioni per le tavole, con la prospettiva a quadro orizzontale (le piante dei vari piani dentro il cerchio di distanza, la vista dall'alto e la prospettiva frontale con lo stesso O₀) e la pianta che serve sia per l'assonometria militare sia per il quadro orizzontale
- [[tavole-anno-scorso-03.jpeg]]: tavola dell'anno scorso sul Padiglione di Barcellona; in basso a sinistra c'è una prospettiva vista dall'alto della pianta, con i muri che si aprono verso l'esterno a partire dalla pianta
