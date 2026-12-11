---
tipo: appunti
corso: Geometria descrittiva
anno: 1
semestre: 1
data: 2026-11-19
tags: [geometria-descrittiva, appunti, teoria]
---

# PR 4 - Le altezze e il punto di misura

> [!info] Note collegate
> Precedente: [[PR 3 - Il metodo della pianta]] · Successiva: [[PR 5 - La prospettiva a occhio di formica]]
>
> Esercizi: [[esercitazioni|Esercitazioni]] · Teoria collegata: [[teoria-omologia]]
>
> Bozze delle lezioni: [[14-altezze-e-punto-di-misura-in-prospettiva]] · [[16-la-prospettiva-a-occhio-di-formica]]

Capitolo 4 di 8 della teoria della prospettiva. Lezioni: 19, 24 e 26 novembre.

## 4.1 Le altezze con lo schema laterale (19 novembre)

Per capire la logica delle altezze si usa uno schema laterale. Serve a capire che cosa succede; poi si usa un sistema più rapido (4.2).

Nello schema laterale si vedono di profilo:

- l'omino, con l'occhio O all'altezza h;
- il piano di quadro, che di lato è una linea verticale;
- il solido, dietro il quadro.

L'omino traguarda lo spigolo superiore di una faccia del solido: il raggio dall'occhio allo spigolo buca il quadro a una certa altezza. Lo stesso per lo spigolo di base.

Sul quadro resta quindi un tratto (alla lavagna è rosso) che non è la dimensione vera dello spigolo, ma è la dimensione che lo spigolo ha nel disegno. Va misurato dalla fondamentale in su.

- Il tratto rosso sta sul piano di quadro, anche se per chiarezza lo si disegna spostato di lato.
- Si può mettere dove si vuole, a destra o a sinistra, perché poi si porta in orizzontale sul quadro, fino alla verticale dello spigolo in prospettiva.
- Bisogna stare attenti a quale spigolo è riferito.
- Lo spigolo che sta sul quadro ha invece la sua altezza vera, perché sta già sul foglio.

Bastano due raggi, uno per la faccia anteriore e uno per la faccia posteriore, non quattro. Per chiudere il solido si usa la regola delle fughe: il lato superiore e il lato inferiore di una faccia verticale sono paralleli, quindi hanno la stessa fuga.

> [!example] Disegno 148 · Le altezze con lo schema laterale
> ![[14-prospettiva-altezze-schema-laterale.svg|600]]
>
> Dall'occhio si traguardano lo spigolo superiore e lo spigolo di base: i due raggi bucano il quadro a due altezze, e il tratto rosso tra le due è l'altezza dello spigolo nel disegno.
> La misura si porta in orizzontale sulla verticale dello spigolo in prospettiva; lo spigolo per B′, che sta sul quadro, ha l'altezza vera.

## 4.2 Le altezze sulla traccia del piano verticale (24 e 26 novembre)

La regola, dettata dalla docente il 26 novembre:

«La traccia del piano verticale è una retta verticale che si eleva dalla fondamentale a partire dalla traccia della retta di base del piano che sto considerando.»

Il ragionamento è questo.

- Ogni faccia verticale del solido sta in un piano verticale α.
- La retta di base della faccia, r, sta sul geometrale; la sua traccia Tᵣ′ è sulla fondamentale, e si trova prolungando r′ fino alla fondamentale.
- Il piano α taglia il quadro lungo una retta verticale che parte da Tᵣ′: è la traccia del piano, tα.
- Sulla traccia del piano le misure sono vere, perché la traccia sta sul quadro.
- Lo spigolo superiore della faccia è parallelo a r: ha la stessa fuga Fᵣ, e la sua traccia è proprio l'estremo dell'altezza vera H staccata su tα.

> [!example] Disegno 149 · Sulla traccia del piano verticale le altezze sono vere, nello spazio
> ![[b14-spazio-altezza-sulla-traccia-del-piano.svg|600]]
>
> La faccia AB sta nel piano verticale α, che taglia il quadro lungo la verticale tα, partendo da Tᵣ.
> Lo spigolo superiore, prolungato, arriva su tα all'altezza vera H: sul quadro le misure non si deformano.

Sul foglio la costruzione è:

1. si prolunga r′ fino alla fondamentale e si trova Tᵣ′;
2. da Tᵣ′ si alza la traccia del piano tα, verticale e lunga (niente «mozziconi di rette»);
3. su tα si stacca l'altezza vera H, dalla fondamentale in su;
4. si unisce l'estremo di H con la fuga Fᵣ: questa retta è la prospettiva dello spigolo superiore;
5. dove incontra le verticali alzate da A′ e da B′ ci sono le cime dei due spigoli della faccia;
6. per le altre facce si fa lo stesso, oppure si chiude con le fughe: dalla cima dello spigolo per B′ si va verso la fuga dell'altra direzione e ci si ferma sulla verticale di C′.

> [!example] Disegno 150 · Le altezze sulla traccia del piano, sul foglio
> ![[b14-altezze-sulla-traccia-del-piano.svg|600]]
>
> Da Tᵣ′ sale tα; su di essa si stacca H vera e l'estremo si unisce con Fᵣ, trovando le cime per A′ e B′.
> Le altre cime si trovano con le fughe; lo spigolo nascosto è tratteggiato.

## 4.3 La prospettiva senza pianta (19 novembre)

Con il metodo della pianta servono lo schema in pianta e tutti i riferimenti delle proiezioni ortogonali. Si può invece lavorare direttamente sul piano di quadro, con due strumenti:

- O*, dove si leggono gli angoli veri (vedi [[PR 2 - Traccia e fuga delle rette]], 2.7);
- il punto di misura, che porta sul disegno le lunghezze vere.

Senza la pianta si scelgono direttamente sul quadro la fuga Fᵣ della prima retta e la sua traccia, e poi il punto A′ su r′. Il solido sta tutto tra orizzonte e fondamentale: se A′ è troppo vicino all'orizzonte viene schiacciato. Bisogna fare delle prove, perché non si vede subito se il disegno viene bene o storto.

## 4.4 Il punto di misura (19 novembre)

### 4.4.1 Che cos'è (19 novembre)

Ogni retta del geometrale ha il suo punto di misura. Per la retta r si chiama Mᵣ («M di r») e si trova così:

1. si punta il compasso nella fuga Fᵣ;
2. si apre fino a O*;
3. si riporta O* sull'orizzonte: lì c'è Mᵣ.

Il punto Mᵣ sta quindi sull'orizzonte, a distanza FᵣO* da Fᵣ.

Il punto di misura serve a portare le misure su r′:

- la fondamentale è sul quadro, quindi sulla fondamentale le misure sono vere;
- proiettando dal punto di misura, un punto di r′ va sulla fondamentale, e un punto della fondamentale torna su r′.

Ogni retta si misura solo con il suo punto di misura: per un segmento sulla retta s si usa Mₛ, trovato allo stesso modo con il compasso puntato in Fₛ.

### 4.4.2 Perché funziona (19 novembre)

Si vede in pianta.

1. Il triangolo Fᵣ O Mᵣ è isoscele, perché FᵣMᵣ = FᵣO.
2. Se A è un punto di r e Aᵣ è il punto della linea del quadro a distanza TᵣA dalla traccia, anche il triangolo Tᵣ A Aᵣ è isoscele, con i lati paralleli a quelli del primo.
3. Quindi la retta AAᵣ è parallela a OMᵣ: è una retta del geometrale che ha la traccia in Aᵣ e la fuga in Mᵣ.
4. Sul foglio, dunque, A′ sta sulla retta che unisce Mᵣ con Aᵣ.

> [!example] Disegno 151 · In pianta: perché il punto di misura funziona
> ![[b14-pianta-perche-funziona-il-punto-di-misura.svg|600]]
>
> L'arco di centro Fᵣ per O dà Mᵣ; l'arco di centro Tᵣ per A dà Aᵣ, con TᵣAᵣ uguale alla lunghezza vera TᵣA.
> AAᵣ è parallela a OMᵣ (in verde): per questo, sul foglio, A′, Aᵣ e Mᵣ sono allineati.

## 4.5 Il punto di misura passo per passo (19 novembre)

L'esempio della lezione: un oggetto visto di facciata, con il lato destro ben visibile, disegnato senza pianta.

> [!example] Disegno 152 · Passo 1: le rette di riferimento e A′
> ![[b14-punto-di-misura-passo-1.svg|600]]
>
> Si disegnano orizzonte, fondamentale, O₀ e, sotto, O* alla distanza d. Si sceglie la fuga Fᵣ sull'orizzonte e la traccia Tᵣ′ sulla fondamentale: r′ le congiunge. Si sceglie A′ su r′.

> [!example] Disegno 153 · Passo 2: il punto di misura
> ![[b14-punto-di-misura-passo-2.svg|600]]
>
> Centro in Fᵣ, raggio FᵣO*: si riporta O* sull'orizzonte e si trova Mᵣ.

> [!example] Disegno 154 · Passo 3: dalla prospettiva alla fondamentale
> ![[b14-punto-di-misura-passo-3.svg|600]]
>
> Da Mᵣ si proietta A′ sulla fondamentale: Aᵣ. Da Aᵣ si riporta sulla fondamentale la misura vera di AB e si trova Bᵣ.

Le misure si riportano dalla parte della fuga, cioè dalla parte opposta al punto di misura: andando verso la fuga i punti si allontanano. Se il disegno viene troppo piccolo, le misure si possono raddoppiare.

> [!example] Disegno 155 · Passo 4: dalla fondamentale alla prospettiva
> ![[b14-punto-di-misura-passo-4.svg|600]]
>
> Si riproietta Bᵣ da Mᵣ: dove la retta incontra r′ c'è B′. A′B′ è la prospettiva di AB.

> [!example] Disegno 156 · Passo 5: la retta perpendicolare con l'angolo in O*
> ![[b14-punto-di-misura-passo-5.svg|600]]
>
> La retta s forma un angolo di 90° con r in B. Si unisce O* con Fᵣ, si costruisce l'angolo retto e si trova Fₛ sull'orizzonte. s′ è la retta B′Fₛ.

## 4.6 Chiudere la figura (19 e 26 novembre)

Riassumendo, per disegnare un rettangolo ABCD senza pianta:

1. si sceglie r′ (traccia e fuga Fᵣ) e A′ su r′;
2. in O* si costruisce l'angolo di 90° con O*Fᵣ e si trova Fₛ;
3. con Mᵣ si trova B′ su r′;
4. si considera B appartenente anche alla retta s: si proietta B′ da Mₛ sulla fondamentale, si stacca BC e si riproietta, trovando C′;
5. D′ è l'incontro della retta A′Fₛ con la retta C′Fᵣ.

La figura si chiude sulle fughe, non sui punti di misura: rette parallele hanno lo stesso punto di fuga. All'inizio si ha solo A′: B′ non si può disegnare prima di averlo costruito.

---

## Collegamenti

Il punto di misura e la lettura degli angoli in O* sono due conseguenze dello stesso ribaltamento del piano d'orizzonte ([[PR 1 - Gli elementi della prospettiva]]); il triangolo isoscele del punto di misura è parente del raggio di rotazione in [[PO 8 - Il ribaltamento]]: in entrambi i casi un compasso riporta una lunghezza vera. La traccia del piano verticale ha lo stesso significato delle tracce dei piani in [[PO 4 - Il piano]]: la retta in cui un piano taglia il piano di proiezione, dove le misure non si deformano.

Il percorso delle lezioni è nella bozza [[14-altezze-e-punto-di-misura-in-prospettiva]]. Le stesse costruzioni si usano nella [[PR 5 - La prospettiva a occhio di formica]], dove però le altezze si misurano dall'orizzonte, nella [[PR 6 - La prospettiva centrale di una stanza]], dove i punti di misura delle rette di profondità sono i punti di distanza, e nella [[PR 8 - La prospettiva a quadro inclinato]], dove il punto di misura Mz serve anche per le altezze.
