---
tipo: appunti
corso: Geometria descrittiva
anno: 1
semestre: 1
data: 2026-11-05
tags: [geometria-descrittiva, appunti, teoria]
---

# PO 10 - Intersezione retta-piano e distanze

> [!info] Note collegate
> Precedente: [[PO 9 - Il ribaltamento del punto e del piano generico]] · Successiva: [[PO 11 - Le sezioni dei solidi]]
>
> Esercizi: [[esercitazioni|Esercitazioni]] · Teoria collegata: [[PO 6 - La perpendicolarità]]
>
> Bozze delle lezioni: [[10-intersezione-retta-piano-e-segno-di-sezione]] · [[15-sezioni-di-prisma-e-piramide-e-desargues]]

Capitolo 10 di 11 della teoria delle proiezioni ortogonali. Lezioni: 5 novembre (e 24 novembre per il segmento perpendicolare).

## 10.1 La retta di intersezione tra due piani (5 novembre)

Due piani non paralleli si incontrano in una retta, che appartiene a tutti e due.

Per le condizioni di appartenenza, le tracce di questa retta stanno sulle tracce di tutti e due i piani. Quindi:

- la prima traccia della retta è il punto in cui si incontrano le prime tracce dei due piani;
- la seconda traccia della retta è il punto in cui si incontrano le seconde tracce.

Se uno dei due piani è proiettante, c'è una coincidenza che fa risparmiare lavoro:

- se il piano è proiettante in prima, la prima proiezione della retta di intersezione coincide con la sua prima traccia;
- se è proiettante in seconda, la seconda proiezione della retta coincide con la sua seconda traccia.

Esempio dal libro (applicazione 21): un piano generico α e un piano frontale β si incontrano in una frontale f, con f₁ ≡ t₁β, la prima traccia T₁f dove t₁α incontra t₁β, e f₂ parallela a t₂α.

## 10.2 Il punto in cui una retta incontra un piano (5 novembre)

### 10.2.1 Il procedimento con il piano ausiliario (5 novembre)

Per trovare il punto in cui la retta r incontra un piano si fanno tre passaggi:

1. per la retta si fa passare un piano ausiliario γ, e il più comodo è il piano proiettante in prima;
2. si trova la retta n di intersezione tra γ e il piano dato;
3. r e n stanno tutte e due su γ, quindi si incontrano: il loro punto comune è il punto cercato.

Il proiettante in prima è comodo perché tutto ciò che gli appartiene ha la prima proiezione sulla prima traccia. Quindi su t₁γ (o γ₁) coincidono:

- r₁, perché γ contiene r;
- n₁, perché anche n sta su γ.

Il punto non si legge in prima proiezione, dove r₁ e n₁ coincidono, ma in seconda: è dove n₂ incontra r₂.

Il procedimento è lo stesso sia in forma canonica, con le tracce, sia in forma tecnica, con una figura.

### 10.2.2 In forma canonica: il piano dato con le tracce (5 novembre)

1. Il piano γ per r: t₁γ coincide con r₁, prolungata fino alla LT; t₂γ è perpendicolare alla LT e parte dal punto in cui t₁γ la incontra.
2. La retta n = α ∩ γ: T₁ₙ dove t₁α incontra t₁γ, T₂ₙ dove t₂α incontra t₂γ.
3. n₁ coincide con t₁γ (e con r₁); n₂ unisce T₂ₙ con (T₁ₙ)₂, che sta sulla LT.
4. P₂ è dove n₂ incontra r₂; con la linea di richiamo si trova P₁ su r₁.

> [!example] Disegno 74 · L'intersezione retta-piano con le tracce
> ![[b10-spazio-intersezione-retta-piano-tracce.svg|600]]
>
> Nello spazio: il piano verticale γ contiene r e taglia α lungo n, da T₁ₙ a T₂ₙ; r e n stanno su γ e si incontrano in P.
>
> ![[b10-intersezione-retta-piano-tracce.svg|600]]
>
> Sul foglio: t₁γ ≡ r₁ ≡ n₁; T₁ₙ = t₁α ∩ t₁γ e T₂ₙ = t₂α ∩ t₂γ; n₂ = (T₁ₙ)₂T₂ₙ incontra r₂ in P₂, e P₁ sta su r₁.

### 10.2.3 In forma tecnica: il piano dato con una figura (5 novembre)

Le tracce non si disegnano, e si scrive γ₁ invece di t₁γ. La figura si taglia comunque con il piano γ:

1. γ₁ coincide con r₁, e anche con n₁;
2. n₁ incontra i lati del triangolo in due punti, per esempio L₁ (su A₁B₁) e M₁ (su B₁C₁);
3. con le linee di richiamo si trovano L₂ su A₂B₂ e M₂ su B₂C₂;
4. la retta L₂M₂ è n₂;
5. P₂ è dove n₂ incontra r₂; con il richiamo si trova P₁ su r₁.

Nel libro (applicazione 18) la retta data si chiama m, il piano ausiliario α (forma tecnica) o β (forma canonica), e i punti sui lati L₁ e S₁. In forma canonica il libro parte dalla figura: prima trova le tracce del suo piano con due rette dei lati, poi procede con le tracce.

### 10.2.4 Le parti nascoste (5 novembre)

Trovato P, la retta attraversa la figura, e la parte coperta dalla figura si tratteggia:

- in seconda proiezione è nascosta la parte di r che sta dietro la figura (aggetto minore);
- in prima proiezione è nascosta la parte che sta sotto la figura (quota minore).

Il libro le chiama «viste virtuali» della retta rispetto alla figura.

> [!example] Disegno 75 · L'intersezione tra una retta e un triangolo
> ![[10-spazio-intersezione-retta-figura-piana.svg|600]]
>
> Nello spazio: γ è verticale e contiene r; taglia il triangolo lungo il segmento LM, che sta sulla retta n; r e n si incontrano in P.
>
> ![[10-intersezione-retta-figura-piana.svg|600]]
>
> Sul foglio: γ₁ ≡ r₁ ≡ n₁ taglia i lati in L₁ e M₁; L₂M₂ è n₂ e incontra r₂ in P₂; P₁ sta su r₁. La parte di r coperta dal triangolo è tratteggiata.

### 10.2.5 La retta n non è sempre di massimo pendio (5 novembre)

n è la retta di intersezione tra γ e il piano dato. È una retta di massimo pendio solo se γ è perpendicolare al piano, cioè se t₁γ (o γ₁) è perpendicolare a t₁α (o alle orizzontali).

Succede quando la retta r è perpendicolare al piano: è il caso della distanza di un punto da un piano.

## 10.3 La distanza di un punto da un piano (5 novembre)

### 10.3.1 Il procedimento (5 novembre)

La distanza di un punto P da un piano α è il segmento PH che va da P al piede H della perpendicolare condotta da P al piano.

1. Per P si costruisce la retta r perpendicolare ad α (vedi [[PO 6 - La perpendicolarità]]):
   - con le tracce: r₁ ⊥ t₁α e r₂ ⊥ t₂α;
   - con la figura: r₁ ⊥ o₁ (orizzontale della figura) e r₂ ⊥ f₂ (frontale della figura).
2. Si trova il piede H, cioè il punto in cui r incontra α, con il piano ausiliario γ per r (10.2).
3. Si porta PH in vera grandezza con un ribaltamento, perché nelle proiezioni appare accorciato.

Siccome r₁ è perpendicolare a t₁α, anche t₁γ ≡ r₁ lo è: γ è perpendicolare ad α, e n è una retta di massimo pendio.

### 10.3.2 La vera grandezza della distanza (5 novembre)

Il segmento PH sta su γ, che è un proiettante in prima. Lo si ribalta su π₁ intorno a t₁γ:

- da P₁ e da H₁ si tracciano le perpendicolari a t₁γ;
- su di esse si riportano le quote di P e di H (una e due lineette);
- il segmento P\*H\* è la distanza vera.

In forma tecnica si può ribaltare γ intorno a una sua orizzontale, per esempio quella che passa per H: allora H sta sull'asse e non si muove, e per P si riporta solo la differenza di quota tra P e H, cioè la distanza di P₂ dalla parallela alla LT condotta per H₂.

Nel libro (applicazione 20) il piede si chiama M e la distanza d. Controllo: il segmento PM è perpendicolare alla retta di massimo pendio del piano, e nel ribaltamento laterale P̄M̄ deve formare un angolo retto con la retta di massimo pendio ribaltata.

Per conoscere la lunghezza di un segmento occorre ribaltarlo su uno dei piani di proiezione o su un piano a essi parallelo.

> [!example] Disegno 76 · La distanza di P da α
> ![[b10-spazio-distanza-punto-piano.svg|600]]
>
> Nello spazio: la retta r per P è perpendicolare ad α; il piano verticale γ che la contiene taglia α lungo n, di massimo pendio. H = r ∩ n, e PH è la distanza.
>
> ![[b10-distanza-punto-piano-tracce.svg|600]]
>
> Sul foglio: r₁ ⊥ t₁α, r₂ ⊥ t₂α; t₁γ ≡ r₁; n₂ = (T₁ₙ)₂T₂ₙ incontra r₂ in H₂. Ribaltando γ su π₁ con le quote di P e di H si trova P\*H\*, la distanza vera.

## 10.4 Il segmento perpendicolare di lunghezza data: il procedimento a ritroso (5 e 24 novembre)

Problema: da un punto Q di un piano (o di una figura) costruire un segmento perpendicolare al piano, di lunghezza data (per esempio 3 cm). È come alzare un elemento perpendicolare a una falda di tetto.

La lunghezza non si può misurare nelle proiezioni, perché il segmento è inclinato rispetto a π₁ e a π₂. Si fa allora il procedimento a ritroso:

- in avanti, nella distanza, si ha il segmento nelle proiezioni e se ne cerca la vera grandezza con il ribaltamento;
- a ritroso, si misura la lunghezza nel ribaltamento, dove le misure sono vere, e poi si riporta il segmento nelle proiezioni.

La costruzione:

1. per Q si costruisce la perpendicolare r al piano (r₁ ⊥ o₁ oppure t₁α, r₂ ⊥ f₂ oppure t₂α);
2. si sceglie un punto qualunque S su r (S₂ su r₂, S₁ su r₁), per avere due punti della retta;
3. si ribalta su π₁ il piano γ proiettante in prima che contiene r (t₁γ ≡ r₁): Q\* e S\* stanno sulle perpendicolari a r₁ da Q₁ e da S₁, alla distanza delle rispettive quote;
4. su r\* = Q\*S\*, a partire da Q\* e verso S\* (verso l'alto), si misura la lunghezza data e si trova E\*;
5. da E\* si torna su r₁ con la perpendicolare a r₁: E₁; con il richiamo si trova E₂ su r₂.

Controllo: la distanza di E\* da E₁ è uguale alla quota di E, cioè alla distanza di E₂ dalla LT.

Variante del libro (applicazione 7), senza il punto S: si ribalta lateralmente un piano proiettante in prima perpendicolare al piano dato insieme alla sua retta di massimo pendio m̄; il punto si porta su quel piano lungo la sua orizzontale; da Ā si traccia la perpendicolare a m̄ e si misura la lunghezza; poi si torna indietro lungo le parallele a t₁α. Funziona perché tutte le perpendicolari a un piano sono parallele tra loro.

> [!example] Disegno 77 · Il segmento perpendicolare, a ritroso
> ![[b10-spazio-es2-segmento-3-cm.svg|600]]
>
> Nello spazio: QE esce dal triangolo ad angolo retto; il piano verticale γ lo contiene, e la sua prima proiezione Q₁E₁ è più corta del vero: per misurarlo si ribalta γ.
>
> ![[b10-libro-p74-perpendicolare-di-lunghezza-data.png|420]]
>
> Nel libro (applicazione 7, p. 74): il segmento h perpendicolare ad α in A, misurato nel ribaltamento laterale e riportato a ritroso in h₁ e h₂.

---

## Collegamenti

L'intersezione retta-piano mette insieme il piano proiettante in prima e la sua coincidenza ([[PO 4 - Il piano]]), le rette di un piano e l'orizzontale e la frontale ([[PO 5 - L'appartenenza]]), la perpendicolare di Monge ([[PO 6 - La perpendicolarità]]) e il ribaltamento ([[PO 8 - Il ribaltamento]], [[PO 9 - Il ribaltamento del punto e del piano generico]]).

Lo stesso schema, un piano che ne taglia un altro lungo una retta e la retta che incontra gli spigoli, è il cuore delle sezioni dei solidi ([[PO 11 - Le sezioni dei solidi]]).

Il capitolo successivo è [[PO 11 - Le sezioni dei solidi]]. Il capitolo precedente è [[PO 9 - Il ribaltamento del punto e del piano generico]].
