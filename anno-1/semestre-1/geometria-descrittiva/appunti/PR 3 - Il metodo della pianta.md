---
tipo: appunti
corso: Geometria descrittiva
anno: 1
semestre: 1
data: 2026-11-17
tags: [geometria-descrittiva, appunti, teoria]
---

# PR 3 - Il metodo della pianta

> [!info] Note collegate
> Precedente: [[PR 2 - Traccia e fuga delle rette]] · Successiva: [[PR 4 - Le altezze e il punto di misura]]
>
> Esercizi: [[esercitazioni|Esercitazioni]] · Teoria collegata: [[teoria-omologia]]
>
> Bozze delle lezioni: [[13-la-prospettiva-e-il-metodo-della-pianta]] · [[14-altezze-e-punto-di-misura-in-prospettiva]]

Capitolo 3 di 5 della teoria della prospettiva. Lezioni: 17 e 19 novembre.

Nel metodo della pianta la prospettiva di una figura si costruisce partendo dalla sua pianta, disegnata sullo stesso foglio sopra l'orizzonte, con O ≡ O* (vedi [[PR 1 - Gli elementi della prospettiva]], 1.5).

## 3.1 I punti appoggiati al quadro (17 novembre)

Un punto che sta sia sul geometrale sia sul quadro sta sulla loro retta comune, la fondamentale.

Quindi, se due vertici A e B della figura sono appoggiati al quadro, A′ e B′ si trovano scendendo con una verticale dalla pianta fino alla fondamentale.

Un punto appoggiato al quadro è la traccia di tutte le rette del geometrale che passano per lui.

## 3.2 Il punto: il raggio e il piano proiettante (17 e 19 novembre)

### 3.2.1 Nello spazio (17 e 19 novembre)

Il punto P va proiettato da O: la sua prospettiva è dove il raggio OP buca il quadro. Per sapere dove fermarsi sul quadro:

1. si costruisce il piano proiettante, cioè il piano verticale che contiene il raggio OP;
2. lo si interseca con il piano di quadro: la retta di intersezione è verticale;
3. dove il raggio incontra questa retta c'è P′.

Il raggio da solo non basta: serve anche la retta già disegnata in prospettiva su cui sta il punto, e la verticale dice dove fermarsi su di essa.

> [!example] Disegno 145 · Il punto C con il raggio e il piano proiettante, nello spazio
> ![[ap-pr-spazio-piano-proiettante.svg|600]]
>
> Il quadrato ABCD è appoggiato al quadro con il lato AB. Il piano proiettante (verde) contiene il raggio OC e taglia il quadro lungo la verticale rossa.
> C′ sta su questa verticale e sulla retta r′ = B′O₀, la prospettiva della retta BC.

### 3.2.2 Sul foglio (17 novembre)

Guardato dall'alto, cioè in pianta:

- il raggio proiettante OC si vede come la retta da O a C;
- il piano proiettante si vede come la stessa retta, perché è verticale;
- la retta verticale in cui il piano proiettante taglia il quadro si vede solo come un punto, dove il raggio incontra la linea del quadro.

Quindi da quel punto si scende con una verticale (alla lavagna è rossa) nel disegno sul quadro. La verticale rossa è portata dal disegno in pianta al quadro.

Nell'esempio della lezione la retta r del lato BC è perpendicolare al quadro:

1. la sua traccia è B, quindi B′ ≡ Tᵣ′;
2. la sua fuga è O₀ (vedi [[PR 2 - Traccia e fuga delle rette]], 2.3);
3. r′ è la retta B′O₀;
4. in pianta si traccia il raggio OC e, dove incontra la linea del quadro, si scende con la verticale;
5. dove la verticale incontra r′ c'è C′.

Per la retta n del lato DC, parallela al quadro, la prospettiva n′ è parallela alla fondamentale e all'orizzonte; il suo punto si trova con lo stesso ragionamento fatto per C.

> [!example] Disegno 146 · Il metodo della pianta: A, B sul quadro, la retta r e il punto C
> ![[13-prospettiva-metodo-pianta-retta-perpendicolare.svg|600]]
>
> A′ e B′ sono sulla fondamentale, in verticale sotto la pianta. r′ va da B′ ≡ Tᵣ′ a O₀.
> Il raggio OC, portato giù con la verticale rossa dal punto in cui incontra la linea del quadro, dà C′ su r′.

## 3.3 Il controllo con la retta a 45° (17 novembre)

Se la figura è un quadrato appoggiato al quadro con il lato AB, la diagonale AC forma 45° con il quadro.

1. La sua fuga è il punto di distanza a destra, D_d (vedi [[PR 2 - Traccia e fuga delle rette]], 2.5).
2. La sua traccia è A, quindi Tₛ′ ≡ A′.
3. La retta A′D_d deve passare per il punto C′ trovato prima con il raggio proiettante.

Se il disegno è fatto bene, s′ e r′ si incontrano proprio in C′: è un controllo utile.

In generale, quando si cerca un punto come intersezione di due rette, basta disegnare le due rette, ognuna con la sua traccia e la sua fuga: il punto è dove si incontrano.

> [!example] Disegno 147 · La retta a 45° e il punto di distanza
> ![[13-prospettiva-retta-a-45-punto-di-distanza.svg|600]]
>
> La parallela per O alla diagonale s arriva sull'orizzonte nel punto di distanza D_d.
> s′ = A′D_d passa per C′, trovato con il raggio proiettante.

## 3.4 Il procedimento completo (17 novembre)

Per una figura qualsiasi appoggiata sul geometrale:

1. si imposta il foglio: orizzonte (che è anche la linea del quadro in pianta), fondamentale, O₀, O ≡ O*, cerchio di distanza;
2. si disegna la pianta sopra l'orizzonte;
3. per ogni lato si trovano la traccia (prolungando il lato in pianta fino al quadro e scendendo sulla fondamentale) e la fuga (con la parallela al lato per O, fino all'orizzonte);
4. si tracciano le rette in prospettiva, congiungendo traccia e fuga;
5. ogni vertice si trova sulla sua retta, con la verticale del piano proiettante, oppure come incontro di due rette;
6. i lati paralleli si chiudono sulla stessa fuga.

Errori da evitare:

- le tracce vanno sulla fondamentale e le fughe sull'orizzonte (per le rette del geometrale): non vanno confuse;
- la fuga si trova sempre con la parallela per O, non «a occhio»;
- un punto non si trova con il solo raggio proiettante: serve anche la retta su cui sta.

---

## Collegamenti

Il piano proiettante verticale ha lo stesso ruolo dei piani proiettanti nel metodo di Monge ([[PO 4 - Il piano]]): visto dall'alto si riduce a una retta, e la sua traccia sul quadro si vede come un punto. La pianta stessa è la prima proiezione dell'oggetto, come in [[PO 1 - Il metodo di Monge]].

Il percorso della lezione, con l'esercizio sul rettangolo inclinato, è nella bozza [[13-la-prospettiva-e-il-metodo-della-pianta]]. Il prossimo passo è dare l'altezza ai solidi e disegnare senza pianta: [[PR 4 - Le altezze e il punto di misura]].
