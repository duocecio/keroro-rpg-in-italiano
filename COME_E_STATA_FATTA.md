# Come è stata fatta

## Chi ha fatto cosa

- **duocecio** ha voluto il progetto, ha fornito i file e il materiale sul gioco, ha deciso il tono e ha provato la patch.
- **Claude** (un'IA) ha studiato i file del gioco, scritto gli strumenti, tradotto i testi dal giapponese e provato l'inizio su un emulatore.

Nessuna persona ha ancora riletto tutta la traduzione, quindi qualche errore c'è di sicuro.

## Il tono

La richiesta era una traduzione naturale, con una voce per ogni personaggio:

- **Keroro**: militare pomposo che crolla subito ("signorsì!", "Gero")
- **Tamama**: dolce con il sergente, feroce con i rivali
- **Giroro**: secco e brusco
- **Kururu**: strascicato, "Ku ku ku"
- **Dororo**: samurai all'antica, dà del "voi"
- **Moa**: "zietto", "cioè, tipo..."

I nomi sono quelli originali: Natsumi, Fuyuki, Pekopon.

## I problemi tecnici

**Lo spazio.** Ogni frase ha un numero fisso di byte, e nel riquadro dei dialoghi stanno 38 lettere per riga. Le frasi troppo lunghe sono state riscritte, non tagliate.

**Gli accenti.** Il font del gioco non li aveva. Sono stati disegnati al posto di simboli poco usati.

**I nomi di oggetti e nemici.** Non sono scritti come testo, ma come numeri dei disegni del font, al massimo 8. Otto lettere sono poche, così ogni disegno ne contiene due: "Spada di Vento" entra in 7 caselle. Queste coppie occupano il posto di kanji che il gioco non usa.

**I testi nascosti.** Scelte, guida, carte e tutorial di battaglia hanno ognuno un formato diverso, e ognuno ha richiesto il suo strumento.

## Gli errori trovati per strada

- Alcune righe uscivano dal riquadro: il limite è passato a 38 lettere.
- Nelle coppie di lettere la seconda era tagliata: "n" sembrava "r".
- I testi sembravano finiti, ma provando il salvataggio sono spuntate altre 18 scritte in giapponese nei menu.

## Cosa manca

- Ridisegnare in italiano titolo, pulsanti e statistiche.
- Giocarlo tutto, dall'inizio alla fine.
- Una rilettura fatta da una persona.
