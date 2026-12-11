---
tipo: appunti
corso: Geometria descrittiva
anno: 1
semestre: 1
data: 2026-12-03
tags: [geometria-descrittiva, appunti, teoria]
---

# PR 8 - La prospettiva a quadro inclinato

> [!info] Note collegate
> Precedente: [[PR 7 - La prospettiva a quadro orizzontale]] · Successiva: —
>
> Esercizi: [[esercitazioni|Esercitazioni]] · Teoria collegata: [[PO 8 - Il ribaltamento]]
>
> Bozze delle lezioni: [[18-prospettiva-a-quadro-inclinato-e-centrale]] · [[19-quadro-inclinato-dall-alto-tavole-ed-errori-della-prova-2]]

Capitolo 8 di 8 della teoria della prospettiva. Lezioni: 3 e 10 dicembre.

È la prospettiva più generale: il quadro non è né verticale né orizzontale. Si usano la fuga con la parallela per O, il ribaltamento dell'occhio sul quadro, il punto di misura e la traccia del piano verticale ([[PR 2 - Traccia e fuga delle rette]], [[PR 4 - Le altezze e il punto di misura]]).

Il 3 dicembre la spiegazione iniziale non era stata registrata. Il 10 dicembre la classe ha rifatto con la docente tutta l'esercitazione, passo per passo: la costruzione di questa pagina è la sua.

La prospettiva che si fa è quella diretta: si lavora direttamente sul foglio con le fughe e i punti di misura. È un metodo sempre un po' a rischio, perché gli errori si accumulano e si portano da un passaggio all'altro.

## 8.1 Le verticali vanno in Fz (3 dicembre)

Nella prospettiva a quadro inclinato dall'alto chi guarda sta in alto e il quadro è inclinato: la parte alta si allontana da chi guarda. Che cosa cambia?

- La fondamentale c'è sempre: è la retta in cui il quadro taglia il geometrale.
- L'orizzonte c'è sempre: è la retta in cui il quadro è tagliato dal piano orizzontale che passa per l'occhio. Ora sta in alto, sopra la fondamentale, e lì ci sono le fughe delle rette orizzontali, Fx e Fy.
- Le rette verticali non sono più parallele al quadro. La verticale per l'occhio incontra il quadro, prolungato sotto il geometrale, in un punto Fz, sotto la fondamentale.

Quindi, come dice la docente, nella prospettiva a quadro inclinato «verticale significa che va in Fz»: gli spigoli verticali del solido non sono più verticali nel disegno, ma concorrono tutti in Fz. Sono verticali nello spazio, non nel disegno.

> [!example] Disegno 191 · Il quadro inclinato nello spazio
> ![[b18-spazio-quadro-inclinato.svg|600]]
>
> Il quadro è inclinato: la parte alta si allontana dall'occhio O. Il piano orizzontale per O taglia il quadro lungo l'orizzonte, in alto.
> La verticale per O incontra il quadro in Fz, sotto la fondamentale: gli spigoli verticali sono paralleli a lei, quindi nel disegno vanno in Fz.

## 8.2 I dati sul foglio e il triangolo delle fughe (10 dicembre)

Nella scheda della docente («Prospettiva a quadro inclinato dall'alto, metodo diretto») sul foglio ci sono:

- l'orizzonte in alto, con Fx e Fy;
- la fondamentale, più in basso;
- Fz, sotto la fondamentale;
- il punto A′, la prospettiva dello spigolo davanti del parallelepipedo.

Accanto c'è la «genesi spaziale», cioè la stessa situazione vista di lato e in pianta. Nella pianta il lato AD sta sulla retta x (fuga Fx, a sinistra) e il lato AB sulla retta y (fuga Fy, a destra); il vertice sopra A si chiama E. Chi guarda sta in O: a sinistra vede il lato AD, a destra il lato AB, e così sono anche in prospettiva.

I tre punti di fuga formano il triangolo delle fughe. Si chiama così non solo perché ha per vertici tre punti di fuga, ma perché i suoi lati sono le fughe di tre piani:

- il lato FxFy è l'orizzonte, la fuga del geometrale;
- il lato FxFz è la fuga del piano verticale di sinistra, α, che contiene la faccia AD;
- il lato FyFz è la fuga del piano verticale di destra, β, che contiene la faccia AB.

## 8.3 Primo passo: l'ortocentro O₀ (10 dicembre)

Senza il cerchio di distanza non si trovano i punti di misura, quindi la prima cosa da fare è trovarlo. Per trovarlo si fa un ribaltamento, ma prima serve O₀.

Si pensi alla piramide che ha il vertice nell'occhio O e la base nel triangolo delle fughe.

1. Gli spigoli della piramide sono le rette OFx, OFy e OFz: sono parallele ai tre spigoli del parallelepipedo, quindi formano tra loro angoli di 90 gradi.
2. O₀ è il piede della perpendicolare condotta da O al quadro, cioè al foglio.
3. Poiché nello spazio gli angoli in O sono tutti retti, O₀ cade nell'ortocentro del triangolo delle fughe.

L'ortocentro è il punto in cui si incontrano le altezze del triangolo: da ciascun vertice si conduce la perpendicolare al lato opposto. Ne bastano due. Conviene fare per prima la verticale da Fz all'orizzonte, perché serve anche nel passo dopo: il suo piede sull'orizzonte si chiama H.

## 8.4 Secondo passo: O* e il cerchio di distanza (10 dicembre)

Ora serve la distanza principale d, cioè la distanza vera tra l'occhio e il quadro: è il raggio del cerchio di distanza.

C'è un angolo di 90 gradi anche sulla «mezzeria» della piramide, cioè nel piano verticale che passa per O e per Fz:

- la retta OFz è verticale;
- la retta OH è orizzontale, perché H sta sull'orizzonte, all'altezza dell'occhio;
- quindi l'angolo in O del triangolo O H Fz è retto.

Questo triangolo si ribalta sul quadro intorno alla retta FzH, come una squadretta in piedi sul foglio che si abbassa, e O va in O*.

- L'angolo in O* resta retto, quindi O* sta sulla semicirconferenza che ha per diametro FzH.
- O ruota intorno a O₀, che è il piede della perpendicolare da O: quindi O* sta sulla perpendicolare a FzH condotta per O₀.
- O₀O* è uguale a O₀O, cioè alla distanza principale d.

> [!example] Disegno 192 · Il triangolo O H Fz si ribalta sul quadro, nello spazio
> ![[b19-spazio-ribaltamento-di-o.svg|600]]
>
> O₀ è il piede della perpendicolare da O al quadro; OO₀ è d. La verticale per O incontra il quadro in Fz, l'orizzontale per O lo incontra in H, sull'orizzonte: l'angolo in O è retto.
> Ruotando il triangolo intorno a FzH fino al quadro, O va in O*: l'angolo in O* è ancora retto, e O₀O* = d.

La docente lo fa scrivere sul foglio così:

1. costruzione dell'ortocentro O₀;
2. ribaltamento laterale di O in O*, attraverso la costruzione della semicirconferenza che ha per diametro il segmento da Fz al piede della perpendicolare condotta da Fz all'orizzonte.

In pratica:

1. si prende la metà del segmento FzH e si disegna la semicirconferenza di diametro FzH;
2. si conduce per O₀ la perpendicolare a FzH fino alla semicirconferenza: lì c'è O*;
3. O₀O* è il raggio del cerchio di distanza: con centro O₀ si disegna il cerchio.

La semicirconferenza non è il ribaltamento: è lo strumento per trovarlo. A questo punto non c'è ancora nulla sulle fughe: si è trovato solo il cerchio di distanza.

> [!example] Disegno 193 · Ortocentro, O* e cerchio di distanza, sul foglio
> ![[19-quadro-inclinato-ortocentro-e-cerchio-di-distanza.svg|600]]
>
> Due altezze del triangolo, la verticale da Fz (piede H) e quella da Fx perpendicolare a FyFz, si incontrano in O₀.
> La semicirconferenza di diametro FzH e la perpendicolare a FzH per O₀ danno O*; O₀O* = d è il raggio del cerchio di distanza.

## 8.5 Terzo passo: i punti di misura Mx, My e Mz (10 dicembre)

Con il cerchio di distanza si trovano i punti di misura «come abbiamo sempre fatto». Il punto di misura di una retta sta sulla fuga del piano a cui la retta appartiene, a una distanza dalla fuga della retta uguale alla distanza vera tra l'occhio e quella fuga.

Per la retta x:

1. si unisce Fx con O₀;
2. per O₀ si conduce la perpendicolare a FxO₀ fino al cerchio di distanza: è l'occhio ribaltato intorno alla retta FxO₀ (la docente lo chiama di nuovo O*; nei disegni si chiama (O)x per distinguerlo);
3. con centro Fx e raggio Fx(O)x si porta l'arco fino all'orizzonte: è Mx.

Il raggio Fx(O)x è proprio la distanza vera tra l'occhio e Fx, perché è l'ipotenusa di un triangolo rettangolo che ha per cateti FxO₀ e d.

Per la retta y si fa lo stesso con Fy: perpendicolare a FyO₀ per O₀ fino al cerchio, arco di centro Fy fino all'orizzonte, My.

Mx e My stanno sull'orizzonte perché x e y sono rette del geometrale, e l'orizzonte è la fuga del geometrale.

Il punto di misura delle verticali z deve stare invece sulla fuga di un piano verticale: ce ne sono quindi due, uno sulla retta FxFz e uno sulla retta FyFz. Si usa quello del piano che si sceglie per le altezze. Per z la perpendicolare a FzO₀ per O₀ è proprio la retta O₀O*, quindi:

- con centro Fz e raggio FzO* si porta l'arco sulla fuga del piano scelto (per il piano α, la retta FxFz): è Mz.

> [!example] Disegno 194 · I punti di misura Mx e My, sul foglio
> ![[19-quadro-inclinato-punti-di-misura-mx-my.svg|600]]
>
> La perpendicolare a FxO₀ per O₀ arriva sul cerchio in (O)x; l'arco di centro Fx e raggio Fx(O)x arriva sull'orizzonte in Mx. Lo stesso con Fy dà My.
> La perpendicolare incontra il cerchio in due punti: va bene l'uno o l'altro.

## 8.6 Quarto passo: la pianta con le misure raddoppiate (3 e 10 dicembre)

La docente consiglia di raddoppiare le misure della pianta: nell'esercizio AD = 3 diventa 6 e AB = 1,8 diventa 3,6. Il disegno viene più grande e gli errori si vedono meno.

Per il lato AD, sulla retta x:

1. si prolunga la retta che va da Fx per A′ fino alla fondamentale: lì c'è la traccia Tx. Le tracce delle rette del geometrale stanno sulla fondamentale, perché la fondamentale è la traccia del geometrale;
2. si proietta A′ da Mx sulla fondamentale: si trova Ax;
3. da Ax si stacca sulla fondamentale la misura vera, 6, allontanandosi da Tx: si trova Dx;
4. si riproietta Dx da Mx sulla retta TxFx: è D′.

Per il lato AB, sulla retta y, si fa lo stesso con Ty, My e la misura 3,6: si trova B′.

C′ non serve misurarlo: si trova con le fughe, dove B′Fx incontra D′Fy. La pianta non si chiude sui punti di misura ma sulle fughe: basta trovare due punti, e il resto si tira. E non si calcano le linee.

> [!example] Disegno 195 · La pianta con le misure raddoppiate, sul foglio
> ![[19-quadro-inclinato-pianta-misure-raddoppiate.svg|600]]
>
> Tx sulla fondamentale; A′ da Mx dà Ax, si stacca 6 (Dx) e si riproietta da Mx: D′. Lo stesso con Ty, My e 3,6: B′.
> C′ con le fughe: B′Fx incontra D′Fy.

## 8.7 Quinto passo: le altezze con Mz sulla traccia del piano (3 e 10 dicembre)

Per le altezze si fa «esattamente quello che avete fatto per la pianta», ma su un piano verticale. Si sceglie quale: quello che ha come retta di base x (a sinistra) o quello che ha come retta di base y (a destra). La docente usa il piano di sinistra α.

1. La fuga di α è la retta FxFz.
2. Mz sta sulla fuga di α: arco di centro Fz e raggio FzO* (vedi 8.5).
3. La traccia di α passa per Tx, la traccia della sua retta di base, ed è parallela alla fuga di α. La traccia è molto importante: è la traccia di tutte le rette che appartengono a quella faccia del solido, e su di essa le misure sono vere.
4. Si proietta A′ da Mz sulla traccia di α: si trova Az.
5. Da Az si stacca sulla traccia l'altezza vera, raddoppiata come la pianta: si trova Ez.
6. Si riproietta Ez da Mz sulla retta che parte da Fz e passa per A′, cioè sullo spigolo verticale per A: lì c'è E′, la cima dello spigolo.
7. Da E′ si chiude il solido con le fughe: verso Fx fino alla retta D′Fz, verso Fy fino alla retta B′Fz, e così via.

È la stessa sequenza della pianta: proiettare il punto dal punto di misura sulla traccia, staccare la misura vera, riproiettare sulla retta in prospettiva.

> [!example] Disegno 196 · Le altezze con Mz sulla traccia di α, sul foglio
> ![[19-quadro-inclinato-altezze-con-mz.svg|600]]
>
> La fuga di α è FxFz; Mz è sull'arco di centro Fz e raggio FzO*. La traccia di α passa per Tx ed è parallela a FxFz.
> A′ da Mz sulla traccia dà Az; si stacca l'altezza (Ez) e si riproietta da Mz sulla retta A′Fz: E′. Le altre cime con le fughe; dall'alto si vedono la faccia superiore e le due facce dello spigolo AE.

## 8.8 Se un vertice ha un'altezza diversa (10 dicembre)

Se il solido non fosse un parallelepipedo e per esempio la verticale per D fosse più alta, si farebbe la stessa cosa con D:

1. D sta sul piano α, quindi si proietta D′ da Mz sulla traccia di α: si trova Dz;
2. da Dz si stacca la nuova altezza;
3. la si riproietta da Mz sulla retta D′Fz.

Il solido allora non sarebbe più un parallelepipedo rettangolo: la faccia superiore andrebbe dalla cima per A alla cima per D, inclinata. Ogni punto di cui serve la misura, come nella pianta, si proietta dal punto di misura.

## 8.9 La regola generale: punto di misura e traccia (10 dicembre)

La docente la fa scrivere: per qualunque retta, la misura di un segmento si trova con i punti di misura e le tracce.

1. Si proietta il primo punto del segmento dal punto di misura della retta a cui appartiene il segmento.
2. Lo si proietta sulla traccia del piano a cui appartiene la retta:
   - se la retta è del geometrale, la traccia è la fondamentale;
   - se la retta è verticale, è la traccia del piano verticale che si è costruito.
3. Sulla traccia si stacca la misura vera.
4. La si riproietta dal punto di misura: dove incontra la retta in prospettiva c'è il secondo punto.

Vale allo stesso modo in pianta e in alzato, e in tutte le prospettive viste: è la stessa regola di [[PR 4 - Le altezze e il punto di misura]].

## 8.10 Il quadro inclinato nelle tavole (3 e 10 dicembre)

- È l'impostazione da usare per le case: sono basse, e una prospettiva dal basso non funziona bene. Le indicazioni d'esame chiedono la «prospettiva a quadro inclinato dall'alto», per ricavare la vera grandezza e forma di una facciata.
- Aiuta fare prima la «genesi spaziale» (la vista di lato e la pianta con O, il quadro e l'oggetto), che serve a capire dove mettere il cerchio di distanza.
- Non fare la prospettiva troppo alta.
- Non lasciare tutto l'oggetto dietro il quadro: il quadro deve tagliare la casa, così la prospettiva viene più grande.
- Nelle tavole vanno lasciate indicate fughe, tracce e punti di misura.
- Le prove vanno fatte: è il modo per riuscire a farle all'esame. Per studiare, la docente indica il manuale Docci–Migliari, in biblioteca.

---

## Collegamenti

La prospettiva a quadro inclinato generalizza quelle a quadro verticale ([[PR 3 - Il metodo della pianta]], [[PR 4 - Le altezze e il punto di misura]]) e a quadro orizzontale ([[PR 7 - La prospettiva a quadro orizzontale]]). Con il quadro verticale le verticali non avevano fuga; con il quadro orizzontale andavano in O₀; con il quadro inclinato vanno in Fz, e il punto di misura serve anche per le altezze.

Il triangolo O H Fz che si ribalta intorno a FzH è la stessa squadretta in piedi sul foglio della [[PR 7 - La prospettiva a quadro orizzontale]], e lo stesso ribaltamento di [[PO 8 - Il ribaltamento]]. La traccia del piano verticale ha lo stesso significato che ha nella [[PR 5 - La prospettiva a occhio di formica]] e delle tracce in [[PO 4 - Il piano]]: sul quadro le misure non si deformano.

Le lezioni sono nelle bozze [[18-prospettiva-a-quadro-inclinato-e-centrale]] e [[19-quadro-inclinato-dall-alto-tavole-ed-errori-della-prova-2]]. L'esercitazione completa è nell'esercizio 5.8.1 delle [[esercitazioni|Esercitazioni]].
