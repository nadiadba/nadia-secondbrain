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
> Bozze delle lezioni: [[18-prospettiva-a-quadro-inclinato-e-centrale]]

Capitolo 8 di 8 della teoria della prospettiva. Lezione: 3 dicembre (prima parte).

È la prospettiva più generale: il quadro non è né verticale né orizzontale. Si usano la fuga con la parallela per O, l'angolo vero in O*, il punto di misura e la traccia del piano verticale ([[PR 2 - Traccia e fuga delle rette]], [[PR 4 - Le altezze e il punto di misura]]).

La spiegazione iniziale non è nella registrazione, che comincia quando la pianta è già disegnata: la costruzione di O₀, O* e del punto di misura Mz (8.2) è ricostruita dal principio del punto di misura e dalla scheda della docente; le altezze con Mz (8.4) sono invece spiegate a lezione.

## 8.1 Le verticali vanno in Fz (3 dicembre)

Nella prospettiva a quadro inclinato dall'alto, come nell'esercizio della docente, chi guarda sta in alto e il quadro è inclinato: la parte alta si allontana da chi guarda. Che cosa cambia?

- La fondamentale c'è sempre: è la retta in cui il quadro taglia il geometrale.
- L'orizzonte c'è sempre: è la retta in cui il quadro è tagliato dal piano orizzontale che passa per l'occhio. Ora sta in alto, sopra la fondamentale, e lì ci sono le fughe delle rette orizzontali, Fx e Fy.
- Le rette verticali non sono più parallele al quadro. La verticale per l'occhio incontra il quadro, prolungato sotto il geometrale, in un punto Fz, sotto la fondamentale.

Quindi, come dice la docente, nella prospettiva a quadro inclinato «verticale significa che va in Fz»: gli spigoli verticali del solido non sono più verticali nel disegno, ma concorrono tutti in Fz.

> [!example] Disegno 191 · Il quadro inclinato nello spazio
> ![[b18-spazio-quadro-inclinato.svg|600]]
>
> Il quadro è inclinato: la parte alta si allontana dall'occhio O. Il piano orizzontale per O taglia il quadro lungo l'orizzonte, in alto.
> La verticale per O incontra il quadro in Fz, sotto la fondamentale: gli spigoli verticali sono paralleli a lei, quindi nel disegno vanno in Fz.

Nella scheda della docente («Prospettiva a quadro inclinato dall'alto, metodo diretto») sono già date le tre fughe Fx, Fy e Fz, che formano un triangolo, e il punto A′. Accanto c'è la «genesi spaziale», cioè la stessa situazione vista di lato e in pianta.

## 8.2 Il triangolo delle fughe, O* e i punti di misura (3 dicembre)

Le tre rette che da O vanno in Fx, Fy e Fz sono le parallele per O ai tre spigoli del parallelepipedo, quindi sono perpendicolari tra loro. Ne vengono tre fatti.

1. O₀ è il punto in cui si incontrano le altezze del triangolo Fx Fy Fz (l'ortocentro).
2. O* è l'occhio ribaltato intorno all'orizzonte, cioè intorno alla fuga del geometrale. In O* si legge l'angolo vero, quindi l'angolo Fx O* Fy è retto: O* sta sulla semicirconferenza di diametro Fx Fy, sulla verticale per O₀.
3. (O)β è l'occhio ribaltato intorno alla retta Fx Fz, che è la fuga del piano verticale β della faccia AB. Anche l'angolo Fx (O)β Fz è retto: (O)β sta sulla semicirconferenza di diametro Fx Fz, sulla perpendicolare da O₀ a Fx Fz.

I punti di misura si trovano poi con il compasso, come sempre:

- per la retta r della pianta, che ha la fuga in Fx: centro in Fx, raggio fino a O*, si riporta O* sull'orizzonte. È Mᵣ;
- per le verticali del piano β, che hanno la fuga in Fz: centro in Fz, raggio fino a (O)β, si riporta (O)β sulla fuga di β. È Mz.

Mz sta quindi sulla fuga di β, a una distanza da Fz uguale alla distanza vera tra l'occhio e Fz.

> [!example] Disegno 192 · Dalle tre fughe a O*, (O)β, Mᵣ e Mz
> ![[b18-quadro-inclinato-o-ribaltato-e-punti-di-misura.svg|600]]
>
> Le altezze del triangolo Fx Fy Fz si incontrano in O₀. Sulla verticale per O₀, sulla semicirconferenza di diametro Fx Fy, c'è O*; l'arco di centro Fx da O* fino all'orizzonte dà Mᵣ.
> Sulla perpendicolare da O₀ a Fx Fz, sulla semicirconferenza di diametro Fx Fz, c'è (O)β; l'arco di centro Fz da (O)β fino alla fuga di β dà Mz.

## 8.3 La pianta si chiude sulle fughe (3 dicembre)

La pianta si disegna come nella prospettiva a quadro verticale (vedi [[PR 4 - Le altezze e il punto di misura]], 4.6):

1. la retta r, su cui sta il lato AB, va dalla sua traccia Tᵣ′ sulla fondamentale alla fuga Fx;
2. A′ si proietta da Mᵣ sulla fondamentale: si trova Aᵣ;
3. da Aᵣ si stacca la misura vera di AB e la si riproietta da Mᵣ su r′: si trova B′;
4. per il lato AD si fa lo stesso con l'altra retta (fuga Fy) e il suo punto di misura.

La pianta non si chiude sui punti di misura ma sulle fughe: basta trovare due punti, e il resto si tira con le fughe. E non si calcano le linee.

## 8.4 Le altezze con il punto di misura Mz (3 dicembre)

Per le altezze si fa «esattamente quello che avete fatto per la pianta», ma con il piano verticale β che contiene la faccia AB.

- La fuga di β è la retta Fx Fz, perché β contiene le rette orizzontali parallele ad AB (fuga Fx) e le verticali (fuga Fz).
- La traccia di β passa per Tᵣ′, la traccia della retta di base, ed è parallela alla fuga di β. Sulla traccia le misure sono vere, perché la traccia sta sul quadro.

La sequenza è la stessa della pianta:

1. si proietta A′ da Mz sulla traccia di β: si trova Aβ;
2. da Aβ si stacca sulla traccia l'altezza vera (nell'esercizio 5 cm);
3. si riproietta l'estremo da Mz sulla retta che va da A′ in Fz, cioè sullo spigolo verticale per A: lì c'è la sua cima;
4. dalla cima si va verso Fx e verso Fy, fino alle rette che dagli altri vertici della pianta vanno in Fz, e si chiude il parallelepipedo.

Basta seguire la logica: è lo stesso identico procedimento della pianta, applicato alle altezze.

> [!example] Disegno 193 · L'altezza dello spigolo con il punto di misura Mz
> ![[18-quadro-inclinato-altezza-con-mz.svg|600]]
>
> L'orizzonte sta in alto con Fx e Fy; le verticali vanno in Fz, sotto la fondamentale. La faccia AB sta nel piano β: la fuga di β è Fx Fz, la traccia passa per Tᵣ′ ed è parallela alla fuga.
> A′ da Mz sulla traccia di β dà Aβ; da Aβ si stacca H vera, e l'estremo da Mz sulla retta A′Fz dà la cima dello spigolo. Le altre cime con le fughe Fx e Fy.

## 8.5 Il quadro inclinato nelle tavole (3 dicembre)

Nelle tavole d'esame la prospettiva a quadro inclinato dall'alto serve per ricavare la vera grandezza e forma di una facciata. Le indicazioni d'esame chiedono di lasciare indicate fughe, tracce e punti di misura.

---

## Collegamenti

La prospettiva a quadro inclinato generalizza quelle a quadro verticale ([[PR 3 - Il metodo della pianta]], [[PR 4 - Le altezze e il punto di misura]]) e a quadro orizzontale ([[PR 7 - La prospettiva a quadro orizzontale]]). Con il quadro verticale le verticali non avevano fuga; con il quadro orizzontale andavano in O₀; con il quadro inclinato vanno in Fz, e il punto di misura serve anche per le altezze.

O* e (O)β nascono da due ribaltamenti dell'occhio sul quadro, intorno all'orizzonte e intorno alla fuga del piano β, con la stessa logica di [[PO 8 - Il ribaltamento]] e del ribaltamento del piano d'orizzonte di [[PR 1 - Gli elementi della prospettiva]]. La traccia del piano β ha lo stesso significato della traccia del piano verticale in [[PR 5 - La prospettiva a occhio di formica]] e delle tracce in [[PO 4 - Il piano]]: sul quadro le misure non si deformano.

La lezione è nella bozza [[18-prospettiva-a-quadro-inclinato-e-centrale]].
