---
tipo: appunti
corso: Geometria descrittiva
anno: 1
semestre: 1
data: 2026-12-01
tags: [geometria-descrittiva, appunti, teoria]
---

# PR 7 - La prospettiva a quadro orizzontale

> [!info] Note collegate
> Precedente: [[PR 6 - La prospettiva centrale di una stanza]] · Successiva: [[PR 8 - La prospettiva a quadro inclinato]]
>
> Esercizi: [[esercitazioni|Esercitazioni]] · Teoria collegata: [[teoria-omologia]] · [[PO 9 - Il ribaltamento del punto e del piano generico]]
>
> Bozze delle lezioni: [[17-la-prospettiva-a-quadro-orizzontale]]

Capitolo 7 di 8 della teoria della prospettiva. Lezione: 1 dicembre.

Si usano gli elementi di sempre: O₀, O*, il cerchio di distanza e la fuga in O₀ delle rette perpendicolari al quadro (vedi [[PR 1 - Gli elementi della prospettiva]] e [[PR 2 - Traccia e fuga delle rette]]). Servono anche il ribaltamento con la squadretta ([[PO 9 - Il ribaltamento del punto e del piano generico]]) e l'omotetia ([[teoria-omologia]]).

La registrazione della lezione è molto scarsa, ma si capiscono i due passaggi principali:

- l'altezza di uno spigolo si trova ribaltando sul foglio la «squadretta» che sta in piedi sul quadro, con dentro lo spigolo;
- tutto il resto si ricava con un'omotetia di centro O₀, senza altri ribaltamenti.

## 7.1 Il quadro coincide con il geometrale (1 dicembre)

Nella prospettiva a quadro verticale il quadro sta in piedi davanti a chi guarda. Nella prospettiva a quadro orizzontale il quadro è steso: coincide con il piano geometrale, quello su cui appoggia la pianta. Chi guarda sta sopra, e guarda verso il basso.

Che cosa cambia?

- La pianta sta sul quadro, quindi si disegna in scala, così com'è, in vera grandezza. Come dice la docente, «la cosa bella» di questa prospettiva è che si parte da una pianta in scala: se c'è un cerchio resta un cerchio.
- L'occhio O sta sopra il quadro, alla distanza d. Il piede della perpendicolare da O al quadro è O₀; guardato dall'alto, O cade proprio in O₀.
- Il cerchio di distanza ha centro O₀ e raggio d, come sempre.

## 7.2 Le verticali vanno verso O₀ e la parte alta cresce (1 dicembre)

Gli spigoli verticali di un solido sono perpendicolari al quadro, perché il quadro è orizzontale. Le rette perpendicolari al quadro hanno la fuga in O₀: lo si sa già dalla prospettiva a quadro verticale.

Quindi:

- il piede di ogni spigolo verticale sta sulla pianta, cioè sul quadro, e resta dov'è;
- lo spigolo in prospettiva sta sulla retta che va dal piede verso O₀;
- la cima dello spigolo sta su quella retta, ma dalla parte opposta a O₀, oltre il piede.

La parte alta, in prospettiva, cresce: si parte dalla base, che sta sul quadro, e la cima è più vicina all'occhio.

> [!example] Disegno 182 · Il solido sul quadro orizzontale, nello spazio
> ![[b17-spazio-solido-quadro-orizzontale.svg|600]]
>
> Il solido appoggia sul quadro; l'occhio O sta sopra O₀, alla distanza d. La base sta sul quadro: la sua prospettiva coincide con la pianta.
> I raggi da O per le cime arrivano sul quadro più lontano da O₀ dei piedi: la faccia superiore in prospettiva (in rosso) è più grande della pianta.

Di quanto cresce? Si guarda di lato il triangolo formato da O, O₀ e dal piede B di uno spigolo BL alto h.

1. Il raggio da O per la cima L arriva sul quadro in L′, oltre B.
2. I triangoli O O₀ L′ e L B L′ sono simili, perché OO₀ e LB sono tutti e due perpendicolari al quadro.
3. Quindi la distanza di L′ da O₀ è la distanza di B da O₀ moltiplicata per

$$
k = \frac{d}{d - h}
$$

Il numero k è sempre maggiore di 1, perché d − h è minore di d: per questo la parte alta cresce. Più lo spigolo è alto, più cresce.

> [!example] Disegno 183 · Di lato: perché la parte alta cresce
> ![[b17-di-lato-perche-cresce.svg|600]]
>
> O₀B sta sul quadro; OO₀ (lunga d) e lo spigolo BL (alto h) sono perpendicolari al quadro.
> Il raggio da O per L arriva sul quadro in L′, oltre B. Questo triangolo è proprio la squadretta che si ribalta in 7.3.

## 7.3 L'altezza con il ribaltamento della squadretta (1 dicembre)

Il triangolo O O₀ B sta in un piano perpendicolare al quadro. Sul foglio, che è il quadro visto dall'alto, non si vede: è «come se io avessi sopra il triangolo che non vedo», dice la docente.

Per lavorarci bisogna ribaltarlo sul foglio. È come una squadretta in piedi sul foglio:

- un cateto è la retta O₀B, che sta sul quadro;
- l'altro cateto è OO₀, lungo d e perpendicolare al foglio;
- la squadretta contiene anche lo spigolo verticale BL, alto h.

Si fa ruotare la squadretta intorno al cateto O₀B finché non si stende sul foglio. O va in O*; nella stessa rotazione lo spigolo BL arriva in L*. Insieme alla distanza «si ribalta anche l'altezza che io sto considerando».

> [!example] Disegno 184 · La squadretta e il suo ribaltamento, nello spazio
> ![[17-quadro-orizzontale-spazio-squadretta.svg|600]]
>
> La squadretta O O₀ B è in piedi sul quadro, con lo spigolo BL dentro. Si ribalta intorno a O₀B: O va in O*, L va in L*.
> La cerniera O₀B non si muove: per questo il raggio O*L* la incontra nello stesso punto L′ del raggio vero OL.

Sul foglio la costruzione è:

1. si traccia la retta O₀B;
2. in O₀ si manda la perpendicolare a O₀B e si stacca la distanza d: si trova O*, che sta sul cerchio di distanza;
3. in B si manda la perpendicolare a O₀B, dalla stessa parte di O*, e si stacca l'altezza vera h: si trova L*;
4. si traccia il raggio da O* a L* e lo si prolunga fino alla retta O₀B: lì c'è L′, la cima dello spigolo in prospettiva.

Perché funziona? Il ribaltamento è una rotazione: non cambia lunghezze e angoli, e i punti della cerniera O₀B restano fermi. L′ sta sulla cerniera, quindi è lo stesso prima e dopo il ribaltamento.

Da che parte si ribalta? Si sceglie una parte libera del foglio («fatelo in basso»), così la squadretta ribaltata non si sovrappone alla pianta.

> [!example] Disegno 185 · Il ribaltamento di O e dell'altezza, sul foglio
> ![[17-quadro-orizzontale-ribaltamento-o-asterisco.svg|600]]
>
> In O₀ la perpendicolare a O₀B lunga d dà O*, sul cerchio di distanza; in B la perpendicolare dalla stessa parte, lunga h, dà L*.
> Il raggio O*L*, prolungato, incontra la retta O₀B in L′: è più lontano da O₀ di B.

## 7.4 Un solo ribaltamento, poi l'omotetia (1 dicembre)

Per una parete verticale AB:

- la base AB sta sul quadro e resta dov'è, in vera grandezza;
- gli spigoli verticali per A e per B stanno sulle rette che vanno da A e da B verso O₀;
- la cima L dello spigolo per B si trova con la squadretta: L′.

Per la cima N dello spigolo per A non serve un altro ribaltamento. Il passaggio dalla base alla cima è un'omotetia:

- il centro è O₀;
- l'asse è all'infinito.

In un'omotetia le rette corrispondenti sono parallele. Quindi la cima NL è parallela alla base AB:

1. da L′ si manda la parallela ad AB;
2. si prolunga la retta O₀A oltre A;
3. dove le due rette si incontrano c'è N′.

La parete in prospettiva è il quadrilatero A B L′ N′. La cima N′L′ è più lunga della base: è la base ingrandita del fattore k.

> [!example] Disegno 186 · La parete AB: un ribaltamento e l'omotetia
> ![[17-quadro-orizzontale-parete-omotetia.svg|600]]
>
> La base AB resta in vera grandezza. L′ si trova con la squadretta O₀ B O* e il segmento BL*.
> N′ si trova con l'omotetia: da L′ la parallela ad AB fino alla retta O₀A.

## 7.5 La pianta rettangolare passo per passo (1 dicembre)

Dopo la parete, la docente fa disegnare una pianta rettangolare con «lo stesso ragionamento, sempre». Si comincia da una linea, cioè da una sola costruzione, e non da tutto insieme.

La pianta è ABCD; la faccia superiore è EFGH (E sopra A, F sopra B, e così via).

> [!example] Disegno 187 · Passo 1: la pianta in scala e il cerchio di distanza
> ![[b17-passo-1.svg|600]]
>
> La pianta ABCD si disegna in scala: sta sul quadro. Si fissa O₀ e si traccia il cerchio di distanza, di centro O₀ e raggio d.

> [!example] Disegno 188 · Passo 2: la squadretta ribaltata
> ![[b17-passo-2.svg|600]]
>
> Si sceglie lo spigolo per B e si traccia la retta O₀B. In O₀ la perpendicolare a O₀B, lunga d, dà O*.

> [!example] Disegno 189 · Passo 3: l'altezza ribaltata e la cima F′
> ![[b17-passo-3.svg|600]]
>
> In B la perpendicolare a O₀B, dalla stessa parte di O*, lunga h, dà F*. Il raggio O*F*, prolungato, incontra la retta O₀B in F′.

> [!example] Disegno 190 · Passo 4: l'omotetia di centro O₀
> ![[b17-passo-4.svg|600]]
>
> Da F′ le parallele ad AB e a BC fino alle rette O₀A e O₀C danno E′ e G′; da E′ la parallela a BC fino alla retta O₀D dà H′. Si ripassano gli spigoli visti e si tratteggiano quelli nascosti.

Che cosa si vede alla fine?

- La faccia superiore E′F′G′H′ è un rettangolo come la pianta, solo più grande, perché è un'omotetia della pianta.
- L'occhio guarda dall'alto, quindi la faccia superiore si vede tutta.
- Delle facce laterali si vedono solo quelle rivolte verso O₀; gli spigoli delle altre si tratteggiano.

Non si calca: si ripassa scuro solo quello che si vede, il resto resta leggero.

## 7.6 Il quadro orizzontale nelle tavole (1 dicembre)

Le indicazioni per le tavole d'esame mettono la prospettiva a quadro orizzontale tra quelle da usare. Disegnato il cerchio di distanza, si possono fare:

- le prospettive dei vari piani della casa, ridisegnando le relative piante dentro il cerchio;
- una prospettiva vista dall'alto, del volume intero o sezionato, e poi, con lo stesso O₀, una prospettiva frontale.

La pianta staccata dalle proiezioni ortogonali serve sia per un'assonometria militare sia per una prospettiva a quadro orizzontale: in tutti e due i casi resta in vera forma.

---

## Collegamenti

Con il quadro verticale ([[PR 3 - Il metodo della pianta]], [[PR 6 - La prospettiva centrale di una stanza]]) si costruiva la pianta e si misuravano le altezze sulla traccia del piano verticale; qui è il contrario: la pianta è già in vera grandezza e il lavoro è tutto nelle altezze. Le rette perpendicolari al quadro, che là erano le rette di profondità, qui sono gli spigoli verticali, ma la loro fuga resta O₀.

La squadretta che si ribalta è la stessa idea del ribaltamento del piano generico in [[PO 9 - Il ribaltamento del punto e del piano generico]], e la pianta in vera forma ricorda la [[AX 2 - La cavaliera militare]], anche lei a quadro orizzontale. Il passaggio dalla pianta alla faccia superiore è un'omotetia ([[teoria-omologia]]): un'omologia con il centro proprio, O₀, e l'asse all'infinito. Nella [[PR 8 - La prospettiva a quadro inclinato]] le verticali avranno di nuovo una fuga propria, Fz, ma fuori dalla pianta.

La lezione è nella bozza [[17-la-prospettiva-a-quadro-orizzontale]]. Per [[studio-villa-tugendhat|Villa Tugendhat]], che ha più livelli, ogni pianta può diventare una prospettiva dall'alto dentro lo stesso cerchio di distanza.
