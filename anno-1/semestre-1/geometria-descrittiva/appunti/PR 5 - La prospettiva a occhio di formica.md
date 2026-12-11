---
tipo: appunti
corso: Geometria descrittiva
anno: 1
semestre: 1
data: 2026-11-26
tags: [geometria-descrittiva, appunti, teoria]
---

# PR 5 - La prospettiva a occhio di formica

> [!info] Note collegate
> Precedente: [[PR 4 - Le altezze e il punto di misura]] · Successiva: [[PR 6 - La prospettiva centrale di una stanza]]
>
> Esercizi: [[esercitazioni|Esercitazioni]] · Teoria collegata: [[teoria-omologia]]
>
> Bozze delle lezioni: [[16-la-prospettiva-a-occhio-di-formica]]

Capitolo 5 di 8 della teoria della prospettiva. Lezione: 26 novembre.

Si usa tutto quello che si è visto nelle pagine precedenti: la fuga con la parallela per O, l'angolo vero in O*, il punto di misura e la traccia del piano verticale. Le novità sono due: orizzonte e fondamentale coincidono, quindi per la pianta serve una fondamentale ausiliaria; e le altezze si misurano dall'orizzonte.

## 5.1 Orizzonte e fondamentale coincidono (26 novembre)

Di solito c'è un signore che guarda il quadro: ha la sua altezza e la sua distanza dal piano di quadro. Ora il signore si stende per terra: al suo posto c'è una formica, sul piano geometrale.

- La fondamentale c'è lo stesso, perché è sempre la retta in cui il piano di quadro taglia il piano geometrale.
- L'orizzonte è la retta in cui il quadro è tagliato dal piano orizzontale che passa per l'occhio. Ma l'occhio della formica sta sul geometrale: il suo piano d'orizzonte è il geometrale stesso.

Quindi nella prospettiva a occhio di formica orizzonte e fondamentale coincidono. La distanza della formica dal quadro, invece, si stabilisce come sempre.

Tutto quello che sta sopra il geometrale si vede sopra l'orizzonte, e la base dei solidi si schiaccia in una linea orizzontale.

> [!example] Disegno 157 · L'omino e la formica, di profilo
> ![[16-occhio-di-formica-schema-laterale.svg|600]]
>
> L'omino ha l'occhio all'altezza h: l'orizzonte sta sopra la fondamentale.
> La formica ha l'occhio sul geometrale: il raggio orizzontale buca il quadro sulla fondamentale, e orizzonte e fondamentale coincidono.

> [!example] Disegno 158 · L'occhio di formica nello spazio
> ![[b16-spazio-occhio-di-formica.svg|600]]
>
> La formica O sta sul geometrale alla distanza d dal quadro; O₀ è sulla fondamentale, che è anche l'orizzonte.
> Il solido sta tutto sopra l'orizzonte; la faccia AB sta nel piano verticale α, e sulla sua traccia tα l'altezza H è vera e parte dall'orizzonte.

## 5.2 La fondamentale ausiliaria (26 novembre)

Le misure della pianta si prendono sulla fondamentale, perché è la traccia del piano geometrale: lì le misure sono vere. Ma qui la fondamentale coincide con l'orizzonte, e una pianta disegnata su di essa si schiaccerebbe in una linea.

Allora si mette una fondamentale ausiliaria, alla distanza che si vuole sotto l'orizzonte. Non troppo sotto: più o meno all'interno del cerchio di distanza. Si indica con una F tra parentesi: (F).

Con la fondamentale ausiliaria si disegna la pianta in prospettiva, come si sa già fare. È come se la pianta fosse vista da un osservatore più alto: è una prospettiva ausiliaria, che serve solo a collocare i punti.

## 5.3 La pianta con la fondamentale ausiliaria (26 novembre)

È una prospettiva diretta, senza schema in pianta, come in [[PR 4 - Le altezze e il punto di misura]] (4.6). Si comincia con un po' di intuito di quello che deve venire fuori.

Prima di piazzare A′ si guarda dove va a finire l'altra fuga:

1. si sceglie la retta r: la sua traccia sulla fondamentale ausiliaria e la sua fuga Fᵣ sull'orizzonte;
2. si unisce Fᵣ con O*;
3. in O* si costruisce l'angolo di 90° e si trova la fuga della retta perpendicolare n: Fₙ;
4. si guarda come verrà la pianta: se non convince, si sposta o si inclina r′;
5. solo allora si sceglie A′ su r′.

Poi si costruisce la pianta con i punti di misura:

1. per AB, che sta su r: si trova Mᵣ, si proietta A′ da Mᵣ sulla fondamentale ausiliaria (Aᵣ), si stacca la misura di AB (Bᵣ) e si riproietta Bᵣ da Mᵣ su r′, trovando B′;
2. per BC, che sta su n, il punto B si considera appartenente a n: si trova Mₙ, si proietta B′ da Mₙ su (F) (Bₙ), si stacca BC (Cₙ) e si riproietta, trovando C′;
3. si chiude la pianta sulle fughe, non sui punti di misura: D′ è l'incontro della retta A′Fₙ con la retta C′Fᵣ.

> [!example] Disegno 159 · La pianta con la fondamentale ausiliaria
> ![[16-occhio-di-formica-pianta-fondamentale-ausiliaria.svg|600]]
>
> L'orizzonte coincide con la fondamentale; sotto c'è (F). L'angolo retto in O* dà Fₙ.
> AB si misura con Mᵣ, BC con Mₙ, sempre su (F); D′ si trova con le fughe.

## 5.4 Le altezze si misurano dall'orizzonte (26 novembre)

Per trovare le altezze si deve sempre trovare la traccia del piano a cui appartiene la faccia che si sta considerando, con la regola dettata (vedi 4.2): la traccia del piano verticale sale dalla fondamentale a partire dalla traccia della retta di base.

1. Si prolunga r′, la retta di base della faccia α, fino alla fondamentale ausiliaria: lì c'è la sua traccia Tᵣ′.
2. Da Tᵣ′ sale la traccia del piano tα, verticale, lunga, oltre l'orizzonte.
3. Dalla pianta ausiliaria si tirano su gli spigoli, proprio verticalmente, a partire da A′, B′, C′, D′.
4. Sulla traccia si stacca l'altezza vera H, a partire dall'orizzonte (che coincide con la fondamentale, per essere precisi dalla linea che passa per O₀), non dalla fondamentale ausiliaria.
5. L'estremo di H si riproietta dalla fuga Fᵣ sulle due verticali della faccia α, quella per A′ e quella per B′.
6. Dalla cima dello spigolo per B′ si va nella fuga Fₙ e si trovano le rette superiori; la cima per D′ sta sulla retta che va dalla cima per A′ verso Fₙ.

Conta come si è trovata la traccia, non dove capita sul foglio: la domanda da porsi non è «che cosa ho disegnato», ma «che cosa ho detto».

La base del solido non si vede: si riduce a una linea orizzontale, sull'orizzonte.

> [!example] Disegno 160 · Le altezze sulla traccia del piano α
> ![[16-occhio-di-formica-altezze-traccia-piano.svg|600]]
>
> r′ si prolunga fino a (F) e da Tᵣ′ sale tα; su di essa si stacca H a partire dall'orizzonte.
> L'estremo di H proiettato da Fᵣ dà le cime per A′ e B′; le altre cime si trovano con Fₙ.

Quando due solidi sono attaccati, conviene cercare la traccia del piano che contiene entrambe le altezze, cioè il piano comune alle due facce: così se ne trova una sola.

## 5.5 L'occhio di formica nelle tavole (26 novembre)

- La fondamentale ausiliaria si può abbassare ancora, se tutto rientra nel foglio. Dalla stessa pianta si possono fare due costruzioni: una prospettiva normale, come vista dall'altezza della fondamentale ausiliaria, e sulla stessa traccia un'altezza di sezione, come se il solido fosse sezionato.
- Si può considerare la pianta come la parte superiore della casa e disegnare le altezze verso il basso: non cambia nulla.
- L'unica accortezza è non uscire dal cerchio di distanza: fuori lo spigolo si deforma e non si riconosce più un angolo che dovrebbe essere di 90°.
- La prospettiva dell'intero edificio parte sempre da tutte le piante, con tutti gli elementi che poi si portano alle varie altezze.

---

## Collegamenti

La prospettiva a occhio di formica è un caso particolare della prospettiva di [[PR 3 - Il metodo della pianta]] e [[PR 4 - Le altezze e il punto di misura]]: cambia solo l'altezza dell'occhio, che va a zero, e con essa la distanza tra orizzonte e fondamentale. La fondamentale ausiliaria è un artificio come il ribaltamento ([[PO 8 - Il ribaltamento]]): un piano di riferimento in più, scelto per comodità, su cui le misure tornano vere.

La lezione è nella bozza [[16-la-prospettiva-a-occhio-di-formica]]. È la prospettiva più adatta alle tavole d'esame, per esempio quelle su [[studio-villa-tugendhat|Villa Tugendhat]], che fanno vedere la casa dal basso, come la vede chi le sta davanti. Il quadro resta verticale anche nella [[PR 6 - La prospettiva centrale di una stanza]], usata per gli interni; poi diventa orizzontale ([[PR 7 - La prospettiva a quadro orizzontale]]) e inclinato ([[PR 8 - La prospettiva a quadro inclinato]]).
