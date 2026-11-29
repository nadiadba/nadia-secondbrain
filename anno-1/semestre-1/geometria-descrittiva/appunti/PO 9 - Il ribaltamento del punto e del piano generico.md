---
tipo: appunti
corso: Geometria descrittiva
anno: 1
semestre: 1
data: 2026-10-27
tags: [geometria-descrittiva, appunti, teoria]
---

# PO 9 - Il ribaltamento del punto e del piano generico

> [!info] Note collegate
> Precedente: [[PO 8 - Il ribaltamento]] · Successiva: [[PO 10 - Intersezione retta-piano e distanze]]
>
> Esercizi: [[esercitazioni|Esercitazioni]] · Teoria collegata: [[teoria-omologia]] · [[PO 6 - La perpendicolarità]]
>
> Bozze delle lezioni: [[08-il-ribaltamento-del-punto]] · [[09-ribaltamento-del-piano-generico]]

Capitolo 9 di 11 della teoria delle proiezioni ortogonali. Lezioni: 27 e 29 ottobre.

## 9.1 La figura nel piano generico (27 e 29 ottobre)

### 9.1.1 Perché serve il ribaltamento (29 ottobre)

Quando una figura sta su un piano generico, né la prima né la seconda proiezione ne mostrano la vera grandezza e forma: il piano è inclinato rispetto a tutti e due i piani di proiezione, e la figura appare deformata in entrambe.

Per conoscerla bisogna ribaltare il piano, cioè farlo ruotare intorno a una sua retta orizzontale finché non si appoggia su π₁ (o su un piano parallelo a π₁).

Si riconosce che il piano è generico ragionando sulle rette dei lati: se nessun lato è orizzontale, frontale o di profilo e la prima proiezione non si riduce a una linea, la figura sta su un piano generico (vedi [[PO 4 - Il piano]], 4.5).

### 9.1.2 Le tracce del piano dalla figura (27 ottobre)

Se di una figura piana si hanno le due proiezioni, si trovano le tracce del piano che la contiene con le condizioni di appartenenza:

1. ogni lato della figura sta su una retta;
2. se la figura appartiene al piano, le tracce di tutte le sue rette appartengono alle tracce del piano;
3. si prolunga la seconda proiezione di una retta r fino alla LT e si trova (T₁ᵣ)₂; con la linea di richiamo si scende sulla prima proiezione della retta, prolungata, fino a T₁ᵣ;
4. le prime tracce di due rette della figura individuano t₁α.

Per ribaltare su π₁ basta la prima traccia: la seconda non serve.

Se un vertice sta su π₁ (la sua seconda proiezione è sulla LT), quel vertice è già la prima traccia delle rette dei due lati che ci passano.

Le tracce però finiscono spesso lontano, fuori dal foglio.

### 9.1.3 La prima traccia è l'orizzontale a quota zero (27 e 29 ottobre)

Le orizzontali di un piano sono le sue rette parallele a π₁, ognuna a quota costante. Di ogni orizzontale si sa che:

- la seconda proiezione o₂ è parallela alla LT;
- la prima proiezione o₁ è parallela a t₁α.

Disegnando orizzontali a quote sempre più basse, le loro prime proiezioni restano parallele a t₁α e le si avvicinano. Quando la quota arriva a zero, l'orizzontale sta su π₁ e coincide con la prima traccia.

Quindi la prima traccia del piano è l'orizzontale a quota zero del piano. Per questo un'orizzontale qualsiasi può fare le veci della traccia:

- sta nel piano, come la traccia;
- ha la stessa direzione della traccia, perché o₁ è parallela a t₁α;
- si può costruire dentro la figura, senza uscire dal foglio.

> [!example] Disegno 59 · Le orizzontali scendono fino alla prima traccia
> ![[09-orizzontali-fino-alla-traccia.svg|600]]
>
> Ogni orizzontale o di α ha o₂ parallela alla LT e o₁ parallela a t₁α; più è bassa, più o₁ si avvicina a t₁α, finché a quota zero coincide con essa.
>
> ![[09-spazio-orizzontali-del-piano.svg|600]]
>
> Nello spazio: le orizzontali sono le rette di α parallele a π₁, una per ogni quota; l'ultima, a quota zero, è t₁α.

### 9.1.4 L'orizzontale costruita dentro la figura (27 ottobre)

L'orizzontale si costruisce in forma tecnica, cioè dai punti della figura, senza le tracce:

1. per un vertice, per esempio C₂, si traccia o₂ parallela alla LT;
2. o₂ incontra il lato opposto A₂B₂ in un punto M₂;
3. M sta sulla retta AB, quindi M₁ sta su A₁B₁, sulla linea di richiamo che scende da M₂;
4. o₁ è la retta che passa per C₁ e per M₁.

Se si sono trovate anche le tracce, o₁ deve risultare parallela a t₁α: è un controllo.

La figura è solo una parte del piano: il piano è la superficie infinita che la contiene. Per questo un'orizzontale del piano non deve per forza passare dentro la figura: basta che stia nello stesso piano.

> [!example] Disegno 60 · La traccia oppure l'orizzontale
> ![[b08-spazio-figura-orizzontale-e-traccia.svg|600]]
>
> Nello spazio: il triangolo sta su α, che si estende fino alle tracce; l'orizzontale o per C è parallela a t₁α, e scendendo a quota zero diventa t₁α.
>
> ![[b08-tracce-o-orizzontale.svg|600]]
>
> Sul foglio: t₁α passa per le prime tracce T₁ᵣ e T₁ₛ delle rette dei lati AB e BC; l'orizzontale per C (o₂ ∥ LT, M₂ su A₂B₂, M₁ su A₁B₁) ha o₁ parallela a t₁α.

## 9.2 Il ribaltamento del punto (27 ottobre)

### 9.2.1 Il principio (27 ottobre)

Quando un piano ruota intorno a una sua traccia, ogni punto descrive un arco di circonferenza che sta su un piano perpendicolare alla traccia, con il centro sulla traccia (vedi [[PO 8 - Il ribaltamento]], 8.3).

Nel piano proiettante in prima il raggio era semplicemente la quota del punto, perché P₁ cadeva sulla traccia.

Nel piano generico P₁ non sta sulla traccia, e la distanza vera di P da t₁α dipende da due misure:

- la distanza di P₁ dalla traccia, che si legge su π₁;
- la quota di P, cioè la distanza di P₂ dalla LT.

Per conoscere il raggio vero bisogna quindi ribaltare la quota.

### 9.2.2 Il piano γ per P, perpendicolare ad α (27 ottobre)

Il piano su cui P ruota è perpendicolare a t₁α e passa per P. È un piano proiettante in prima γ:

- t₁γ passa per P₁;
- t₁γ è perpendicolare a t₁α.

Con questa condizione γ è perpendicolare ad α. Due piani sono perpendicolari se per uno dei due si può condurre una retta perpendicolare all'altro: un'orizzontale o di α ha o₁ ∥ t₁α, quindi o₁ ⊥ t₁γ, e o₂ ∥ LT, quindi o₂ ⊥ t₂γ; perciò o è perpendicolare a γ, e α, che la contiene, è perpendicolare a γ (vedi [[PO 6 - La perpendicolarità]], 6.2.3).

Il punto in cui t₁γ incontra t₁α si chiama H: è il centro dell'arco che P descrive.

La seconda traccia di γ non serve, perché si ribalta su π₁.

### 9.2.3 La retta di massimo pendio (27 ottobre)

α e γ si tagliano lungo una retta m che passa per P e per H. È la retta di α perpendicolare alla prima traccia, e quindi a tutte le orizzontali del piano: si chiama retta di massimo pendio (o di massima pendenza) del piano rispetto a π₁.

Si trova sempre come intersezione tra il piano dato e un piano a esso perpendicolare:

- in forma canonica m₁ è perpendicolare alla prima traccia del piano;
- in forma tecnica m₁ è perpendicolare alla prima proiezione delle orizzontali.

La prima traccia di m sta su t₁α ed è proprio H (nel libro T₁ₘ).

Negli esercizi del libro la pendenza di un piano si indica in prima proiezione con una freccia parallela alla retta di massimo pendio, come per le falde dei tetti.

Per ribaltare il punto non è necessario disegnare la retta di massimo pendio: quello che conta è ribaltare la quota del punto.

### 9.2.4 Il ribaltamento laterale di γ: il triangolo di rotazione (27 ottobre)

Il segmento HP è il raggio della rotazione, ma nelle proiezioni non si vede in vera lunghezza. Per vederlo si ribalta lateralmente γ su π₁, facendolo ruotare intorno a t₁γ, come un piano proiettante in prima (vedi [[PO 8 - Il ribaltamento]], 8.4.1).

Ribaltando γ si ribaltano insieme la retta m e la quota di P:

1. da P₁ si traccia la perpendicolare a t₁γ;
2. con il compasso si prende la quota di P (distanza di P₂ dalla LT) e la si riporta su questa perpendicolare a partire da P₁, segnando le lineette;
3. il punto trovato si chiama P̄ (P soprallineato): è P ribaltato insieme a γ, non ancora il ribaltamento finale.

I segmenti P₁H, P₁P̄ e HP̄ formano il triangolo di rotazione:

- un cateto, P₁H, sta su π₁;
- l'altro cateto, P₁P̄, è la quota ribaltata;
- l'ipotenusa HP̄ è il raggio di rotazione, cioè la distanza vera di P da t₁α.

L'angolo in H del triangolo di rotazione è l'angolo che la retta di massimo pendio, e quindi il piano α, forma con π₁.

Controllo dal libro: anche la retta m si può ribaltare con γ. H resta fermo; la seconda traccia T₂ₘ va su t̄₂γ, perpendicolare a t₁γ nel punto in cui t₁γ incontra la LT, a una distanza uguale alla sua quota, in T̄₂ₘ. P̄ deve cadere sulla retta m̄ = HT̄₂ₘ.

### 9.2.5 La rotazione intorno a t₁α: il punto P\* (27 ottobre)

Ora α ruota intorno a t₁α fino ad appoggiarsi su π₁, e P si muove lungo l'arco che sta su γ, con centro H. Quando α si è abbattuto, P sta su π₁ e insieme su γ, quindi sta su t₁γ:

1. si punta il compasso in H, con raggio HP̄;
2. si riporta il raggio su t₁γ, dalla parte opposta rispetto a P₁ (così il ribaltamento non si sovrappone alla figura);
3. lì c'è P\*, il punto ribaltato.

> [!example] Disegno 61 · Il ribaltamento del punto nello spazio
> ![[b08-spazio-ribaltamento-del-punto.svg|600]]
>
> γ (verde) è proiettante in prima, passa per P ed è perpendicolare ad α; α e γ si tagliano lungo m, da P ad H.
> Arco arancio: γ si stende su π₁ e porta P in P̄. Arco rosso: α ruota intorno a t₁α e P arriva in P\*, con HP\* = HP̄.

> [!example] Disegno 62 · Il ribaltamento del punto sul foglio
> ![[b08-ribaltamento-del-punto.svg|600]]
>
> t₁γ per P₁ perpendicolare a t₁α, H all'incontro; da P₁, perpendicolare a t₁γ, la quota di P (due lineette): P̄.
> Centro H, raggio HP̄: l'arco porta il punto su t₁γ, dalla parte opposta a P₁. Lì c'è P\*.
>
> ![[b08-libro-p45-ribaltamento-del-punto.png|460]]
>
> La stessa costruzione nel libro (p. 45, fig. 49): il piano ausiliario si chiama β, la retta di massimo pendio r e il centro T₁ᵣ; P̄ sta sulla retta ribaltata r̄.

> [!example] Disegno 63 · Il triangolo di rotazione nello spazio
> ![[b09-spazio-ribaltamento-laterale.svg|600]]
>
> Su γ c'è il triangolo B₁HB: HB è la distanza vera di B dall'asse. Abbattendo γ su π₁ (arco arancio) il triangolo si stende in B₁HB̄, con le stesse misure.
> Con il compasso HB̄ si porta su t₁γ e si arriva nello stesso B\* della rotazione vera intorno a t₁α (arco rosso).

## 9.3 Dal punto alla figura (27 e 29 ottobre)

### 9.3.1 Un punto ribaltato, il resto con l'affinità (27 ottobre)

Non serve ripetere la costruzione per ogni vertice. Tra la prima proiezione della figura e il suo ribaltamento c'è l'omologia di ribaltamento, che è un'affinità ortogonale (vedi [[PO 8 - Il ribaltamento]], 8.7):

- l'asse è la retta di intersezione tra il piano della figura e il piano su cui la si porta: qui t₁α;
- il centro è all'infinito, nella direzione perpendicolare all'asse;
- i punti corrispondenti stanno sulle perpendicolari all'asse;
- le rette corrispondenti si incontrano sull'asse.

Nel libro l'asse si scrive u (t₁α ≡ u) e la direzione del centro U∞.

Ribaltato un vertice, gli altri si trovano così:

1. si prolunga il lato che unisce la prima proiezione del vertice ribaltato a quella di un altro vertice fino all'asse: il punto d'incontro è unito, non si muove;
2. la retta che unisce quel punto al vertice ribaltato è la corrispondente del lato;
3. il nuovo vertice ribaltato sta su questa retta e sulla perpendicolare all'asse condotta dalla sua prima proiezione.

Un vertice che sta sull'asse non si muove: coincide con il suo ribaltamento.

> [!example] Disegno 64 · Si ribalta il punto più lontano, poi l'affinità
> ![[b08-ribaltamento-figura-punto-lontano.svg|620]]
>
> B, il vertice più lontano da t₁α, si ribalta come il punto P e dà B\*.
> B₁A₁ incontra l'asse in U: la retta UB\* incontra in A\* la perpendicolare all'asse da A₁. Lo stesso con B₁C₁ e il punto V: si trova C\*.

### 9.3.2 Conviene ribaltare il punto più lontano dall'asse (27 e 29 ottobre)

Dal punto di vista grafico conviene ribaltare il punto più lontano dall'asse di rotazione, perché così si è più precisi.

Ogni costruzione a matita ha una piccola imprecisione, e gli altri punti si trovano con rette che partono da un punto unito sull'asse e passano per il punto ribaltato:

- se il punto ribaltato è vicino all'asse, la retta è decisa da due punti vicini, e prolungandola l'errore aumenta;
- se il punto ribaltato è il più lontano, gli altri punti cadono tra l'asse e lui, e l'errore su di loro diventa più piccolo.

Il primo passo è quindi costruire il piano proiettante in prima passante per il punto più lontano.

> [!example] Disegno 65 · Lo stesso piccolo errore, sul punto vicino o su quello lontano
> ![[b08-punto-vicino-o-lontano.svg|620]]
>
> A sinistra si ribalta A, vicino all'asse: l'errore su B\*, trovato prolungando UA\*, è più del doppio. A destra si ribalta B, lontano: l'errore su A\* si riduce. Il pallino grigio è la posizione giusta.

## 9.4 Il ribaltamento del piano generico in forma canonica (29 ottobre)

In forma canonica il piano si ribalta su π₁ intorno alla sua prima traccia. Il procedimento ha quattro passi, che ripetono il ribaltamento del punto e poi applicano l'affinità.

0. Si trova t₁α dalle prime tracce di due lati (9.1.2) e si individua il vertice più lontano da t₁α, per esempio B.
1. Il piano γ per B: t₁γ per B₁, perpendicolare a t₁α; H è il punto d'incontro.
2. Il ribaltamento laterale di γ: da B₁, perpendicolare a t₁γ, si riporta la quota di B (distanza di B₂ dalla LT, due lineette) e si trova B̄; HB̄ è il raggio.
3. La rotazione: centro H, raggio HB̄, si porta il punto su t₁γ, dalla parte opposta alla figura. Lì c'è B\*.
4. L'affinità di asse t₁α: un lato prolungato fino all'asse dà un punto unito U; la retta UB\* incontra la perpendicolare all'asse condotta dall'altro vertice nel suo ribaltamento.

Il triangolo A\*B\*C\* è la vera grandezza e forma della figura.

> [!example] Disegno 66 · La rotazione della figura nello spazio
> ![[09-spazio-ribaltamento-piano-generico.svg|600]]
>
> Quando α ruota intorno a t₁α, B si muove lungo un arco che sta tutto su γ, con centro H. A ruota su un altro piano perpendicolare a t₁α; C, che sta su π₁, non si muove.

> [!example] Disegno 67 · Forma canonica, passi 1 e 2
> ![[b09-canonica-passo-1.svg|600]]
>
> Passo 1: da B₁, il punto più lontano, t₁γ perpendicolare a t₁α (angolo retto); H all'incontro.
>
> ![[b09-canonica-passo-2.svg|600]]
>
> Passo 2: da B₁, perpendicolare a t₁γ, la quota di B (due lineette): B̄. Il triangolo B₁HB̄ è il triangolo di rotazione.

> [!example] Disegno 68 · Forma canonica, passi 3 e 4
> ![[b09-canonica-passo-3.svg|600]]
>
> Passo 3: centro H, raggio HB̄, fino a t₁γ dalla parte opposta alla figura: B\*.
>
> ![[b09-canonica-passo-4.svg|600]]
>
> Passo 4: A₁B₁ incontra l'asse in U; la retta UB\* incontra la perpendicolare all'asse da A₁ in A\*. C sta sull'asse: C\* ≡ C₁.

## 9.5 Il ribaltamento in forma tecnica, intorno a un'orizzontale (29 ottobre)

### 9.5.1 Qualunque orizzontale può fare da asse (29 ottobre)

Siccome t₁α è l'orizzontale a quota zero, si può ribaltare la figura intorno a qualunque altra orizzontale del piano, senza trovare la traccia e perfino senza la linea di terra.

L'orizzontale o è la retta in cui il piano della figura incontra un piano orizzontale ω alla quota scelta (nel libro o₂ ≡ ω₂). Ribaltando intorno a o, la figura si stende su ω, che è parallelo a π₁: per questo la sua prima proiezione è in vera grandezza.

Conviene scegliere un'orizzontale che passa per il punto più basso della figura, così il ribaltamento non si sovrappone alla prima proiezione. Si può prendere anche un'orizzontale in mezzo alla figura, ma allora le due figure si sovrappongono.

La linea di terra è una convenzione: serve all'inizio, per poi lavorare anche senza, come nel disegno di progetto. Senza LT o₂ si disegna orizzontale nel foglio.

### 9.5.2 Il procedimento: cambia una sola misura (29 ottobre)

1. Per C₂ (il punto più basso) si traccia o₂ orizzontale. Si prolunga A₂B₂ (retta r) fino a o₂: è M₂. Con il richiamo si trova M₁ su r₁. o₁ passa per C₁ e M₁: è l'asse.
2. Per B₁ (il punto più lontano dall'asse) si traccia γ₁ perpendicolare a o₁; H è il punto d'incontro. In forma tecnica si scrive γ₁, la prima proiezione del piano, e non t₁γ.
3. Da B₁, perpendicolare a γ₁, si riporta la quota di B misurata dal piano dell'asse, cioè la distanza di B₂ da o₂ (non dalla LT): si trova B̄.
4. Centro H, raggio HB̄: il punto va su γ₁. Lì c'è B\*.
5. Affinità di asse o₁: r₁ incontra l'asse proprio in M₁, che è un punto unito; la retta M₁B\* incontra la perpendicolare a o₁ condotta da A₁ in A\*. C sta sull'asse: C\* ≡ C₁.

Tutto è identico alla forma canonica. Cambia solo la misura riportata per trovare B̄: la quota si misura rispetto al piano orizzontale che contiene l'asse.

> [!example] Disegno 69 · Il ribaltamento intorno all'orizzontale nello spazio
> ![[b09-spazio-ribaltamento-orizzontale.svg|600]]
>
> L'orizzontale o (arancio) sta su α alla quota di C; α ruota intorno a o fino al piano orizzontale che la contiene.
> La quota di B che conta (tratteggio nero) è quella sopra il piano dell'asse: sul foglio è la distanza di B₂ da o₂.

> [!example] Disegno 70 · Forma tecnica, passo 1: l'asse o
> ![[b09-tecnica-passo-1.svg|600]]
>
> o₂ per C₂, orizzontale; r₂ prolungata incontra o₂ in M₂; da M₂ si scende su r₁ e si trova M₁. o₁ = C₁M₁ è l'asse. La LT non si disegna.

> [!example] Disegno 71 · Forma tecnica, passi 2 e 3
> ![[b09-tecnica-passo-2.svg|600]]
>
> γ₁ per B₁ perpendicolare a o₁, H all'incontro; da B₁ la distanza di B₂ da o₂ (due lineette): B̄.
>
> ![[b09-tecnica-passo-3.svg|600]]
>
> Centro H, raggio HB̄: B\* su γ₁. La retta M₁B\* incontra la perpendicolare a o₁ da A₁ in A\*; C\* ≡ C₁.

## 9.6 La figura con un lato su π₁ e lo sviluppo della piramide (29 ottobre)

### 9.6.1 La squadretta appoggiata con un lato (29 ottobre)

Se un lato della figura sta già su π₁ (le seconde proiezioni dei suoi estremi sono sulla LT), quel lato sta sulla prima traccia del piano ed è l'asse di rotazione: è inutile cercare la traccia.

I punti del lato non si muovono. Si ribalta solo il terzo vertice C, con la stessa costruzione: la quota di C, il piano perpendicolare per C, il raggio di rotazione.

> [!example] Disegno 72 · La squadretta con un lato su π₁
> ![[b09-spazio-squadretta.svg|600]]
>
> Nello spazio: il lato AB sta su π₁ e fa da cerniera; C ruota su un piano perpendicolare ad AB e arriva su π₁ in C\*.
>
> ![[b09-squadretta-foglio.svg|600]]
>
> Sul foglio: t₁γ da C₁ perpendicolare all'asse A₁B₁ (qui H ≡ A₁, perché l'angolo in A è retto); da C₁ la quota di C: C̄; centro H, raggio HC̄: C\*. A\* ≡ A₁, B\* ≡ B₁.

### 9.6.2 Lo sviluppo piano della piramide (29 ottobre)

Lo sviluppo piano di un solido è l'insieme delle sue facce in vera grandezza, disposte una accanto all'altra in modo che, ritagliate e piegate, ricostruiscano il solido.

Se la piramide ha la base su π₁, ogni faccia laterale è un triangolo con un lato per terra, proprio come la squadretta:

- la prima traccia del piano della faccia è il lato di base;
- la faccia si ribalta intorno al lato di base e si ribalta solo il vertice V;
- la quota di V è l'altezza della piramide;
- il raggio di rotazione è l'altezza della faccia triangolare, da V al piede della perpendicolare al lato di base.

Facendo ruotare ogni faccia verso l'esterno della base, base e facce ribaltate formano lo sviluppo.

Bastano due ribaltamenti: dopo due facce si conoscono le vere lunghezze di tutti gli spigoli laterali, e le altre facce si costruiscono con il compasso.

> [!example] Disegno 73 · Una faccia della piramide si abbatte su π₁
> ![[b09-spazio-piramide.svg|600]]
>
> La faccia DEV ruota intorno al lato DE, che sta per terra: V descrive un arco su un piano verticale perpendicolare a DE, con centro H. Il triangolo HV₁V è il triangolo di rotazione, con il cateto V₁V uguale all'altezza della piramide.

---

## Collegamenti

Il ribaltamento del piano generico completa quello dei piani proiettanti di [[PO 8 - Il ribaltamento]]: il piano ausiliario γ è un proiettante in prima, e il suo ribaltamento laterale è il ribaltamento su π₁ già visto. La costruzione di γ viene da [[PO 6 - La perpendicolarità]], e le tracce dalla figura e l'orizzontale dentro la figura da [[PO 5 - L'appartenenza]].

L'ultimo passo di ogni ribaltamento è un'affinità ortogonale, come in [[teoria-omologia]] e nel tutorial [[02-affinita-ortogonale-passo-passo]].

Il ribaltamento della quota servirà subito dopo per misurare le distanze ([[PO 10 - Intersezione retta-piano e distanze]]) e per vedere in vera forma le sezioni dei solidi ([[PO 11 - Le sezioni dei solidi]]).

Il capitolo successivo è [[PO 10 - Intersezione retta-piano e distanze]]. Il capitolo precedente è [[PO 8 - Il ribaltamento]].
