---
tipo: appunti
corso: Geometria descrittiva
anno: 1
semestre: 1
data: 2026-11-17
tags: [geometria-descrittiva, appunti, teoria]
---

# PR 2 - Traccia e fuga delle rette

> [!info] Note collegate
> Precedente: [[PR 1 - Gli elementi della prospettiva]] · Successiva: [[PR 3 - Il metodo della pianta]]
>
> Esercizi: [[esercitazioni|Esercitazioni]] · Teoria collegata: [[teoria-omologia]]
>
> Bozze delle lezioni: [[13-la-prospettiva-e-il-metodo-della-pianta]] · [[14-altezze-e-punto-di-misura-in-prospettiva]]

Capitolo 2 di 5 della teoria della prospettiva. Lezioni: 17 e 19 novembre.

## 2.1 La traccia e la fuga di una retta (17 novembre)

Per disegnare una retta in prospettiva bastano due punti: la sua traccia e la sua fuga.

- La traccia è il punto in cui la retta incontra il piano di quadro. Sta sul quadro, quindi in prospettiva coincide con se stessa. Se la retta sta sul geometrale, la traccia è sulla fondamentale.
- La fuga è il punto in cui arriva sul quadro la parallela alla retta condotta dal punto di vista O. È la prospettiva del punto all'infinito della retta.

La regola, da ripetere in coro come a lezione: per trovare la fuga di una retta costruisco la parallela alla retta partendo da O. Se la retta appartiene al piano geometrale, la sua fuga sarà sull'orizzonte, perché la parallela per O è orizzontale e sta nel piano d'orizzonte.

La prospettiva r′ della retta r è la retta che congiunge la traccia e la fuga. Ogni punto di r ha la sua prospettiva su r′.

Quindi, per le rette del geometrale:

- le tracce stanno tutte sulla fondamentale;
- le fughe stanno tutte sull'orizzonte.

> [!example] Disegno 142 · La traccia e la fuga di una retta nello spazio
> ![[b13-spazio-traccia-e-fuga-di-una-retta.svg|600]]
>
> La retta r incontra il quadro in Tᵣ, sulla fondamentale; la parallela a r per O arriva sull'orizzonte in Fᵣ. r′ congiunge Tᵣ e Fᵣ, e la prospettiva A′ di ogni punto A di r sta su r′.
> La retta p, perpendicolare al quadro, ha la fuga in O₀.

## 2.2 Rette parallele hanno la stessa fuga (17 e 19 novembre)

Rette parallele hanno la stessa parallela per O, quindi hanno lo stesso punto di fuga.

Le loro tracce sono diverse, ma le loro prospettive concorrono tutte nella stessa fuga. È per questo che in prospettiva le parallele perdono il parallelismo.

È la regola che permette di chiudere le figure: il lato opposto di un rettangolo, o il lato superiore di una faccia verticale, si disegna mandandolo nella fuga del lato a cui è parallelo.

> [!example] Disegno 143 · Rette parallele hanno la stessa fuga
> ![[ap-pr-spazio-parallele-stessa-fuga.svg|600]]
>
> r e s sono parallele: da O si conduce una sola parallela, che arriva sull'orizzonte in un solo punto, Fᵣ ≡ Fₛ.
> r′ e s′ partono da tracce diverse sulla fondamentale ma concorrono nella stessa fuga.

## 2.3 Le rette perpendicolari al quadro vanno in O₀ (17 novembre)

Se la retta è perpendicolare al piano di quadro, la parallela per O è proprio la perpendicolare OO₀. Quindi le rette perpendicolari al quadro hanno tutte la fuga in O₀.

È la prospettiva che si faceva alle elementari e alle medie, la prospettiva centrale: i lati della stanza perpendicolari al quadro vanno tutti nel centro, cioè in O₀.

## 2.4 Le rette parallele al quadro (17 novembre)

Se la retta è parallela al quadro, la sua parallela per O non incontra mai il quadro: la fuga è all'infinito.

Allora una retta parallela al quadro si proietta in una retta parallela a se stessa. Se sta sul geometrale, la sua prospettiva è parallela alla fondamentale e all'orizzonte.

## 2.5 Le rette a 45°: i punti di distanza (17 novembre)

Una retta del geometrale che forma 45° con il quadro ha la fuga in un punto preciso.

La sua parallela per O forma 45° con il quadro. Nel triangolo rettangolo O O₀ F, con l'angolo di 45° in O, i due cateti sono uguali: la fuga dista da O₀ esattamente d. Quindi la fuga è sull'orizzonte, nel punto in cui il cerchio di distanza incontra l'orizzonte (Disegno 141).

I punti in cui il cerchio di distanza incontra l'orizzonte sono due:

- il punto di distanza a destra, D_d, fuga delle rette a 45° che vanno verso destra;
- il punto di distanza a sinistra, Dₛ, fuga delle rette a 45° che vanno verso sinistra.

Le due rette per O che vanno nei punti di distanza formano tra loro un angolo di 90°, ciascuna a 45° rispetto alla perpendicolare OO₀.

## 2.6 Le rette inclinate di un angolo qualsiasi (17 novembre)

Per una retta del geometrale inclinata sul quadro di un angolo qualsiasi la regola è sempre la stessa:

1. in pianta si conduce da O la parallela alla retta;
2. dove incontra la linea del quadro, cioè l'orizzonte, c'è la fuga;
3. la traccia si trova prolungando la retta in pianta fino al quadro e portandola sulla fondamentale;
4. si congiungono traccia e fuga.

Le rette perpendicolari al quadro (fuga in O₀) e quelle a 45° (fuga nei punti di distanza) sono solo i casi in cui la fuga cade in un punto già noto.

## 2.7 L'angolo vero si legge in O* (19 novembre)

Due rette r e s del geometrale hanno le fughe Fᵣ e Fₛ sull'orizzonte. Le parallele a r e a s condotte da O formano tra loro lo stesso angolo di r e s, e stanno nel piano d'orizzonte.

Quando il piano d'orizzonte si ribalta sul quadro:

- O va in O*;
- Fᵣ e Fₛ, che stanno sull'orizzonte (la cerniera), restano dove sono;
- il ribaltamento non deforma le figure.

Quindi l'angolo Fᵣ O* Fₛ è l'angolo vero tra r e s. Se si vuole leggere l'angolo che la retta r forma con la retta s, lo si legge proprio in O*.

Vale anche al contrario. Se si conosce Fᵣ e si sa che s forma con r un certo angolo (per esempio 90°):

1. si unisce O* con Fᵣ;
2. in O* si costruisce l'angolo voluto con la retta O*Fᵣ;
3. il secondo lato incontra l'orizzonte in Fₛ, la fuga di s.

In O* non ci sono solo angoli di 90°: con figure senza angoli retti si costruisce allo stesso modo l'angolo che serve.

> [!example] Disegno 144 · L'angolo tra due rette si legge vero in O*
> ![[b14-spazio-angolo-vero-in-o-asterisco.svg|600]]
>
> Da O le parallele a r e a s arrivano sull'orizzonte in Fᵣ e Fₛ, e tra loro c'è l'angolo vero.
> Il piano d'orizzonte ruota intorno all'orizzonte: O va in O*, mentre Fᵣ e Fₛ non si muovono, quindi l'angolo Fᵣ O* Fₛ è uguale all'angolo vero.

---

## Collegamenti

La traccia di una retta sul quadro ha lo stesso significato delle tracce delle rette nel metodo di Monge ([[PO 3 - La retta]]): il punto in cui la retta buca il piano di proiezione. La fuga è la prospettiva del punto improprio della retta, l'ente all'infinito della geometria proiettiva raccolto in [[teoria-omologia]]: rette parallele hanno lo stesso punto improprio, quindi la stessa fuga. La lettura degli angoli in O* è una conseguenza del ribaltamento, come la vera grandezza in [[PO 8 - Il ribaltamento]].

Con traccia e fuga si costruisce ogni punto della pianta in [[PR 3 - Il metodo della pianta]]; l'angolo vero in O* serve per la prospettiva senza pianta in [[PR 4 - Le altezze e il punto di misura]].
