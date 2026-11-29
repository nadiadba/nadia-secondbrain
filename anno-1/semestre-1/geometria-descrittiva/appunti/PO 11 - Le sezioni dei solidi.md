---
tipo: appunti
corso: Geometria descrittiva
anno: 1
semestre: 1
data: 2026-11-10
tags: [geometria-descrittiva, appunti, teoria]
---

# PO 11 - Le sezioni dei solidi

> [!info] Note collegate
> Precedente: [[PO 10 - Intersezione retta-piano e distanze]] · Successiva: —
>
> Esercizi: [[esercitazioni|Esercitazioni]] · Teoria collegata: [[teoria-omologia]] · [[PO 7 - Figure piane e solidi]]
>
> Bozze delle lezioni: [[10-intersezione-retta-piano-e-segno-di-sezione]] · [[11-assonometria-cavaliera-e-sezioni-dei-solidi]] · [[15-sezioni-di-prisma-e-piramide-e-desargues]]

Capitolo 11 di 11 della teoria delle proiezioni ortogonali. Lezioni: 5, 10 e 24 novembre.

## 11.1 La regola delle sezioni (10 e 24 novembre)

### 11.1.1 La sezione è una figura piana del piano secante (10 e 24 novembre)

Tagliando un solido con un piano, il piano secante, si ottiene la sezione: una figura piana, che appartiene al piano secante e ha i vertici sugli spigoli del solido.

Le sezioni dei solidi si risolvono costruendo, di volta in volta, le intersezioni tra il piano secante e i piani che contengono le facce del solido. «Di volta in volta» significa una faccia alla volta.

Per ogni faccia:

1. si individua il piano che contiene la faccia;
2. si trova la retta di intersezione tra questo piano e il piano secante (vedi [[PO 10 - Intersezione retta-piano e distanze]], 10.1);
3. si guarda dove questa retta incontra gli spigoli della faccia che si sta considerando: quelli, e solo quelli, sono i punti della sezione.

Unendo i punti trovati faccia per faccia si ottiene la sezione.

Il terzo passaggio è quello in cui si sbaglia più facilmente: sul disegno la retta può sembrare incontrare anche altri spigoli, ma lì si sovrappone soltanto. Contano solo gli spigoli della faccia che si sta considerando.

Prima della sezione bisogna quindi saper riconoscere e costruire i piani delle facce. Mettere sempre le lettere aiuta moltissimo.

### 11.1.2 I piani delle facce (24 novembre)

- Una faccia laterale verticale di un prisma sta su un piano verticale: il suo spigolo di base, che sta su π₁, è la prima traccia del piano. Se il prisma è ruotato in pianta il piano è proiettante in prima (t₂ perpendicolare alla LT); se le facce sono parallele ai piani di proiezione, sono piani frontali o di profilo.
- La faccia superiore di un prisma retto sta su un piano orizzontale: ha solo la seconda traccia, parallela alla LT, alla quota della faccia.
- La base appoggiata a terra sta su π₁.
- Le facce di una piramide stanno su piani inclinati: trovarne le tracce è lungo, e si usano altri piani (11.4).

### 11.1.3 Le rette di intersezione da riconoscere (24 novembre)

Per fare in fretta conviene riconoscere subito che retta nasce dall'intersezione di due piani:

- due piani verticali si incontrano in una retta verticale (proiettante in prima);
- un piano proiettante in prima e un piano di profilo si incontrano in una retta verticale;
- un piano proiettante in seconda e un piano frontale si incontrano in una frontale;
- un piano proiettante in seconda e un piano orizzontale si incontrano in una retta proiettante in seconda;
- un piano generico e un piano frontale si incontrano in una frontale, con la seconda proiezione parallela a t₂α;
- due piani paralleli tagliati da uno stesso piano danno rette parallele: per questo, se due facce del solido sono parallele, le rette di sezione su di esse sono parallele.

In tutti i casi le tracce della retta stanno dove si incontrano le tracce omonime dei due piani.

## 11.2 Il prisma tagliato da piani particolari (10 e 24 novembre)

### 11.2.1 Con un piano verticale (10 novembre)

Il solido è ruotato in pianta, quindi le facce laterali stanno su piani proiettanti in prima (β davanti, γ dietro), di cui basta la prima traccia. Anche il piano secante α è verticale.

- La retta r = α ∩ β è verticale: r₁ ≡ T₁ᵣ dove t₁α incontra t₁β; r₂ è perpendicolare alla LT (T₂ᵣ all'infinito).
- r incontra gli spigoli orizzontali della faccia, quello in alto e quello a terra, nei punti 1 e 2.
- Lo stesso con γ: la retta verticale m dà i punti 3 e 4.

La sezione è un rettangolo verticale: in seconda proiezione si campisce, in pianta sta sulla traccia t₁α, e lì si rinforza.

> [!example] Disegno 78 · Il prisma tagliato da un piano verticale
> ![[b11-spazio-sezione-piano-verticale.svg|600]]
>
> Nello spazio: α taglia i piani verticali β e γ delle facce lungo le rette verticali r e m; i punti 1-2 e 3-4 sono sugli spigoli orizzontali.
>
> ![[b11-sezione-po-piano-verticale.svg|600]]
>
> Sul foglio: r₁ ≡ T₁ᵣ = t₁α ∩ t₁β, r₂ perpendicolare alla LT; lo stesso per m. In seconda la sezione è il rettangolo tra m₂ e r₂; in pianta il segmento T₁ₘT₁ᵣ su t₁α.

### 11.2.2 Con un piano proiettante in seconda (24 novembre)

Il parallelepipedo ha le facce parallele ai piani di proiezione; α è proiettante in seconda e taglia il fianco destro e la faccia superiore.

- Il fianco sta in un piano di profilo β: r = α ∩ β è una retta proiettante in seconda, quindi r₂ è un punto su t₂α. r taglia gli spigoli orizzontali del fianco in 1 e 2 (in seconda 1₂ ≡ 2₂).
- La faccia superiore sta in un piano orizzontale γ: s = α ∩ γ è di nuovo proiettante in seconda, con s₂ su t₂α. s taglia gli spigoli della faccia superiore in 3 e 4.

In seconda proiezione la sezione è il segmento su t₂α, perché α si vede di taglio; in prima è un rettangolo, che si campisce. Se proprio non si vede la retta, si può fare la terza proiezione.

> [!example] Disegno 79 · Il prisma tagliato da un piano proiettante in seconda
> ![[b15-spazio-parallelepipedo-proiettante-in-seconda.svg|600]]
>
> Nello spazio: α (rosa) è perpendicolare a π₂; taglia il piano di profilo β lungo r e il piano orizzontale γ lungo s, due rette perpendicolari a π₂ che lo bucano su t₂α.
>
> ![[15-ripasso-parallelepipedo-piano-proiettante-in-seconda.svg|600]]
>
> Sul foglio: r₂ e s₂ sono punti di t₂α; r₁ e s₁ sono perpendicolari alla LT. I punti 1-2 sul fianco e 3-4 sulla faccia superiore danno la sezione: segmento su t₂α in seconda, rettangolo in prima.

### 11.2.3 Con un piano parallelo alla linea di terra (10 novembre)

Il piano α parallelo alla LT non si vede di taglio né in prima né in seconda proiezione: bisogna costruire la terza proiezione, dove α si vede come la retta t₃α.

- La faccia anteriore sta in un piano frontale δ. La retta r = α ∩ δ è parallela alla LT: r₃ è il punto in cui t₃α incontra t₃δ, r₁ coincide con t₁δ, r₂ si trova riportando in orizzontale la quota di r₃.
- r₂ taglia gli spigoli verticali della faccia anteriore in 1 e 2.
- Lo stesso con il piano frontale γ della faccia posteriore: la retta m dà 3 e 4. Le rette r e m sono parallele, perché le due facce sono parallele.

Invece della terza proiezione il libro (applicazione 22) usa un ribaltamento laterale: si ribalta un piano di profilo su un piano di proiezione, e il piano secante si vede di taglio come una retta. Torna utile con i piani paralleli alla LT e in tutti i casi in cui nelle due proiezioni non si vedono i punti di intersezione.

> [!example] Disegno 80 · Il prisma tagliato da un piano parallelo alla LT
> ![[b11-spazio-sezione-piano-parallelo-lt.svg|600]]
>
> Nello spazio: α taglia il piano frontale δ della faccia anteriore lungo r, parallela alla LT, che parte da t₃α ∩ t₃δ; sulla faccia posteriore la retta m.
>
> ![[b11-sezione-po-piano-parallelo-lt.svg|600]]
>
> Sul foglio: con la terza proiezione si trova r₃ = t₃α ∩ t₃δ; r₁ ≡ t₁δ, r₂ alla quota di r₃ dà 1₂ e 2₂; lo stesso per m. In seconda la sezione è il rettangolo tra r₂ e m₂, in prima copre tutta la pianta, in terza è il segmento r₃m₃.

### 11.2.4 La stessa sezione in assonometria (10 novembre)

Gli esercizi sulle sezioni sono accoppiati, in assonometria e in proiezioni ortogonali. La sezione è la stessa e cambia solo la sequenza delle operazioni; in assonometria però la sezione si vede, e conviene studiarla prima lì.

In cavaliera militare:

1. si disegna il piano β della faccia anteriore con le sue tracce (t₁′β parallela a x′, t₃′β parallela a z′);
2. si trova r′, la retta di intersezione tra β e il piano secante: parte dal punto in cui t₃′α incontra t₃′β ed è parallela a x′;
3. si cercano i punti in cui r′ incontra gli spigoli della faccia anteriore: 1 e 2.

Lo stesso sulla faccia posteriore dà 3 e 4; sui fianchi la sezione non può che unire 4 con 1 e 2 con 3.

> [!example] Disegno 81 · La sezione in cavaliera militare
> ![[b11-sezione-cavaliera-piano-parallelo-lt.svg|600]]
>
> Il piano β della faccia anteriore taglia α lungo r′, parallela a x′, che incontra gli spigoli verticali in 1 e 2; il piano γ della faccia posteriore dà m′ e i punti 3 e 4.

## 11.3 Il prisma tagliato da un piano generico (dal libro, applicazioni 24-26)

Il procedimento è lo stesso, con qualche passaggio in più.

1. I punti a terra: sono le intersezioni tra la prima traccia del piano secante e gli spigoli di base, che sono a quota zero.
2. Le facce frontali: il piano frontale di una faccia taglia il piano generico lungo una frontale, con la seconda proiezione parallela a t₂α; dove incontra gli spigoli verticali si trovano altri punti.
3. I fianchi di profilo: si ribalta lateralmente il piano di profilo insieme alla retta di intersezione, e nel ribaltamento si trova il punto sullo spigolo, che poi si riporta nelle due proiezioni.

Scorciatoie: se due facce laterali sono parallele, le rette di sezione su di esse sono parallele, e basta riportare i punti già trovati.

Se il prisma è ruotato in pianta, le facce laterali sono proiettanti in prima: la retta di intersezione tra la faccia e il piano secante incontra lo spigolo verticale e quello di base, e i punti a terra sono le intersezioni tra gli spigoli di base e t₁α.

Alla fine si completa il solido risultante, togliendo la parte sopra il piano.

## 11.4 La sezione della piramide (24 novembre)

### 11.4.1 I piani proiettanti che passano per gli spigoli (24 novembre)

Nella piramide le facce stanno su piani inclinati, e non ci sono facce verticali. Invece dei piani delle facce si usano piani proiettanti che passano per il vertice e contengono uno spigolo:

- il piano proiettante in prima per lo spigolo VA ha la prima traccia per V₁ e A₁;
- il piano proiettante in seconda per lo spigolo VA ha la seconda traccia per V₂ e A₂.

Con questi piani il punto della sezione è quello in cui la retta di intersezione incontra lo spigolo che si sta considerando, cioè lo spigolo per cui si è fatto passare il piano.

La regola per leggere il punto si rovescia secondo il piano:

- con un piano proiettante in prima la retta di intersezione ha la prima proiezione sopra lo spigolo, quindi il punto si legge in seconda proiezione;
- con un piano proiettante in seconda il punto si legge in prima proiezione.

Con un piano proiettante in prima β per VC, per esempio:

1. t₁β passa per V₁C₁, t₂β è perpendicolare alla LT;
2. r = α ∩ β: T₁ᵣ = t₁α ∩ t₁β, T₂ᵣ = t₂α ∩ t₂β; r₁ ≡ t₁β, r₂ unisce (T₁ᵣ)₂ con T₂ᵣ;
3. r₂ incontra V₂C₂ in 1₂; con il richiamo si trova 1₁ su V₁C₁.

> [!example] Disegno 82 · I piani per gli spigoli nello spazio
> ![[b15-spazio-piramide-piani-per-gli-spigoli.svg|600]]
>
> β (verde) è verticale e contiene VC: taglia α lungo r, che incontra VC nel punto 1. γ (viola) è perpendicolare a π₂ e contiene VA: taglia α lungo s, che incontra VA nel punto 2.

> [!example] Disegno 83 · I punti 1 e 2 sul foglio
> ![[15-ripasso-piramide-punti-1-e-2-piani-proiettanti.svg|600]]
>
> β proiettante in prima per VC: r₁ ≡ t₁β, r₂ = (T₁ᵣ)₂T₂ᵣ incontra V₂C₂ in 1₂, poi 1₁.
> γ proiettante in seconda per VA: s₂ ≡ t₂γ, s₁ = T₁ₛ(T₂ₛ)₁ incontra V₁A₁ in 2₁, poi 2₂.

### 11.4.2 Il teorema di Desargues nello spazio (24 novembre)

Tagliando una piramide a base triangolare con un piano si ottiene un altro triangolo, e tra la base e la sezione c'è un'omologia nello spazio:

- i vertici corrispondenti sono allineati con il vertice della piramide, che è il centro dell'omologia (ogni punto della sezione sta su uno spigolo);
- i lati corrispondenti si incontrano su una retta fissa, l'asse dell'omologia (ogni lato della sezione sta nella stessa faccia del lato di base, quindi i due si incontrano in un punto che appartiene sia al piano della base sia al piano secante).

L'asse è la retta di intersezione tra il piano della base e il piano secante. Se la base sta su π₁, l'asse è la prima traccia del piano secante.

Se il piano secante è orizzontale, l'asse va all'infinito e la sezione è un'omotetia della base.

> [!example] Disegno 84 · Il teorema di Desargues nello spazio
> ![[15-ripasso-teorema-di-desargues-nello-spazio.svg|600]]
>
> A′, B′, C′ stanno sugli spigoli, allineati con V (centro). I lati corrispondenti si incontrano in X, Y, Z, tutti sulla retta in cui il piano secante taglia il piano della base (asse).

### 11.4.3 L'omologia sul foglio, in prima proiezione (24 novembre)

Proiettando tutto su π₁ la base resta com'è, il vertice va in V₁ e l'asse t₁α resta dov'è. Quindi la base della piramide e la prima proiezione della sezione sono omologhe:

- il centro è V₁;
- l'asse è t₁α;
- una coppia di punti corrispondenti è un vertice della base e il punto di sezione sul suo spigolo.

Basta quindi trovare un solo punto della sezione con un piano ausiliario; gli altri si trovano con l'omologia:

1. si prolunga un lato della base (per esempio C₁A₁) fino all'asse;
2. da quel punto si traccia la retta che passa per il punto di sezione già trovato (1₁): è il lato corrispondente;
3. dove incontra lo spigolo V₁A₁ c'è 2₁.

Se un lato della base è parallelo all'asse, anche il lato corrispondente della sezione è parallelo all'asse.

Quando i punti si trovano in due modi, l'omologia deve tornare: è un controllo da fare sempre.

### 11.4.4 La sezione in seconda proiezione (24 novembre)

I punti della prima proiezione si riportano in seconda con le linee di richiamo, sugli spigoli.

Se uno spigolo è una retta di profilo (V₂B₂ e V₁B₁ sulla stessa perpendicolare alla LT), il richiamo non basta. Allora:

- un lato della sezione parallelo a t₁α è un'orizzontale del piano secante: in seconda è parallelo alla LT, e il punto sta alla stessa quota dell'altro estremo;
- oppure si prolunga un lato della sezione fino all'asse: quel punto è la sua prima traccia, e la sua seconda proiezione sta sulla LT; unendola con l'altro estremo in seconda si trova il punto sullo spigolo.

> [!example] Disegno 85 · Il punto 3 con l'omologia e la seconda proiezione
> ![[15-ripasso-piramide-punto-3-omologia.svg|600]]
>
> Centro V₁, asse t₁α. A₁B₁ è parallelo all'asse, quindi da 2₁ la parallela incontra V₁B₁ in 3₁; controllo: A₁C₁ prolungata fino all'asse in K, e K1₁ passa per 2₁.
> In seconda VB è di profilo: 2-3 è un'orizzontale di α, quindi 3₂ sta su V₂B₂ alla quota di 2₂.

### 11.4.5 Il ribaltamento della sezione (24 novembre)

Per vedere la sezione in vera forma si ribalta il piano secante su π₁ intorno a t₁α, come in [[PO 9 - Il ribaltamento del punto e del piano generico]]. Non serve la retta di massimo pendio: basta ribaltare la quota di un punto.

1. Da 1₁ si traccia la perpendicolare a t₁α, che la incontra in H.
2. Da 1₁, parallelamente all'asse, si riporta la quota di 1 letta in seconda proiezione: il segmento da H all'estremo è il raggio di rotazione.
3. Centro H, si riporta il raggio sulla perpendicolare: si trova 1\*.
4. Gli altri punti con l'affinità di asse t₁α e direzione perpendicolare all'asse: si prolunga 1₁3₁ fino all'asse e da lì si va verso 1\*; sulla perpendicolare all'asse da 3₁ si trova 3\*.
5. Un lato parallelo all'asse resta parallelo all'asse anche ribaltato.

> [!example] Disegno 86 · Il ribaltamento della sezione su π₁
> ![[15-ripasso-piramide-ribaltamento-sezione.svg|600]]
>
> Da 1₁ la perpendicolare a t₁α dà H; la quota di 1 riportata parallela all'asse dà il raggio; centro H si trova 1\*. Con l'affinità si trovano 3\* e 2\*: il triangolo 1\*2\*3\* è in vera forma.

## 11.5 Come si disegna la sezione (10 novembre)

- Il solido e la sezione si disegnano con un segno nero e forte; le costruzioni con un filo leggero.
- La sezione si ripassa e si campisce con un tratteggio ordinato e fitto.
- La parte del solido che sta oltre il piano (di solito sopra) si elimina.
- Le misure vanno tenute proporzionate: prima si guarda dove passa il piano, poi si decide l'altezza del solido, altrimenti il piano non lo taglia.

## 11.6 Le sezioni nel disegno di architettura (5 novembre)

### 11.6.1 La pianta è una sezione orizzontale (5 novembre)

In pianta si immagina sempre che il volume sia tagliato da un piano orizzontale. Gli elementi attraversati dal taglio (muri, tramezzi, porte) si disegnano sezionati; quello che sta sotto si vede, quello che sta sopra si tratteggia.

Prospetti e sezioni non si trattano separatamente dalle piante: si ricostruiscono dalla pianta, tirando su le linee della proiezione ortogonale, senza copiare le misure sul foglio.

### 11.6.2 La scala tagliata in pianta (5 novembre)

Dove il piano di sezione intercetta la scala, il disegno dei gradini si interrompe con un segno, di solito una linea inclinata a 45° o 60°:

- un solo segno quando sotto non c'è un'altra rampa (oltre il segno i gradini che salgono si tratteggiano);
- due segni nella pianta di un piano intermedio, dove c'è una scala sopra e una sotto.

> [!example] Disegno 87 · La scala in pianta: uno o due segni
> ![[b10-scala-uno-o-due-segni.svg|600]]
>
> Piano terra: la rampa è tagliata dal segno inclinato e oltre il segno si tratteggia. Piano intermedio: due segni, e i gradini che salgono dal piano inferiore si disegnano pieni.

### 11.6.3 Il segno di sezione a baionetta (5 novembre)

Il segno di sezione è la traccia del piano di sezione. La sezione che piega, passando da un piano verticale a un altro parallelo, si chiama sezione a baionetta.

Nella pratica non si disegna tutta la linea, ma:

- i tratti alle estremità, con le frecce nel senso della vista;
- gli angoli dove la sezione gira, in alto e in basso, con l'angolo retto.

> [!example] Disegno 88 · Il segno di sezione a baionetta
> ![[10-segno-sezione-a-baionetta.svg|540]]
>
> Tratti alle estremità con le frecce e angoli retti dove il taglio gira; in mezzo la linea si interrompe (il puntinato grigio mostra solo il percorso).

---

## Collegamenti

Le sezioni applicano alle facce dei solidi l'intersezione tra due piani di [[PO 10 - Intersezione retta-piano e distanze]], e i piani delle facce sono quelli di [[PO 4 - Il piano]], con i solidi di [[PO 7 - Figure piane e solidi]].

Il teorema di Desargues è l'omologia di [[teoria-omologia]] vista nello spazio, e il ribaltamento della sezione è quello del piano generico di [[PO 9 - Il ribaltamento del punto e del piano generico]], completato con l'affinità ortogonale.

Le stesse sezioni in assonometria sono nella bozza [[11-assonometria-cavaliera-e-sezioni-dei-solidi]]; la pianta come sezione orizzontale riprende [[PO 1 - Il metodo di Monge]] e serve per le tavole della casa da studiare ([[studio-villa-tugendhat|Villa Tugendhat]]).

Il capitolo precedente è [[PO 10 - Intersezione retta-piano e distanze]].
