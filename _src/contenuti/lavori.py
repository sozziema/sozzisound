"""Lavori: il portfolio dello studio.

Due livelli:
- LAVORI: i lavori più grandi, ciascuno con la sua pagina breve (lavori/<slug>.html).
- RACCOLTE: gli altri incarichi raggruppati per tipo (cinque voci, senza conteggi né anni),
  mostrati come righe della pagina lavori/.

Regole (valgono sempre):
- Nessun nome di cliente, indirizzo, nome di locale o di struttura, dato catastale. Il luogo si
  indica al massimo con la provincia, salvo i lavori che Emanuele ha deciso di mostrare con il
  luogo (porto di Villanova, Ostuni: indicazione del 4/12/2026).
- Niente foto di interni abitati, facciate private, insegne, marchi di terzi o persone.
- Ogni cifra viene dalla relazione consegnata. Ogni norma citata è in _src/norme-verificate.md.
- Esclusi finché non autorizzati: la casa in paglia.
"""

LAVORI = [
    {
        "slug": "soil-washing-porto-villanova-ostuni",
        "titolo": "Impianto di soil washing al porto di Villanova",
        "h1": "Impianto di <em>soil washing</em> al porto di Villanova",
        "title": "Soil washing al porto di Villanova: impatto acustico | SozziSound",
        "descrizione": "Valutazione previsionale di impatto acustico per l'impianto che lava le sabbie dragate dal porto di Villanova, a Ostuni, a ridosso delle case.",
        "sommario": "Un impianto che lava le sabbie dragate dal porto, montato sulla banchina a poche decine di metri dalle case. Abbiamo stimato quanto rumore avrebbe portato al paese.",
        "anno": "2025",
        "luogo": "Villanova di Ostuni (BR)",
        "settore": "Bonifiche e infrastrutture portuali",
        "servizio": "Valutazione previsionale di impatto acustico",
        "foto": "soil-washing",
        "cifre": [
            ("4", "ricettori abitativi studiati attorno al porto"),
            ("52 ÷ 57 dB(A)", "rumore residuo misurato di giorno"),
            ("≤ 0,6 dB", "aumento previsto ai ricettori con l'impianto in funzione"),
        ],
        "corpo": """<h2>La richiesta</h2>
<p>Le sabbie dragate dal porto vengono lavate sul posto con un impianto di soil washing, che separa e rimuove le sostanze inquinanti e permette di riutilizzare il materiale pulito. L'impianto lavora sulla banchina, con le abitazioni del borgo sul lato opposto del bacino. Serviva una valutazione previsionale di impatto acustico prima dell'avvio.</p>
<h2>Che cosa abbiamo fatto</h2>
<p>Abbiamo misurato il rumore residuo presso quattro ricettori e costruito un modello acustico dell'impianto con i dati di emissione dichiarati dai costruttori delle macchine. Il calcolo considera le condizioni di massima emissione, undici ore di attività nel periodo diurno e un margine prudenziale di 3 dB sul contributo dell'impianto.</p>
<h2>Il risultato</h2>
<p>Ai ricettori il contributo dell'impianto è di 44-47 dB(A), in un ambiente che di giorno sta già tra 52 e 57 dB(A). Il livello aumenta al massimo di 0,6 dB e i limiti della classe III sono rispettati. Abbiamo indicato una verifica con misure durante il cantiere, per confermare la previsione.</p>""",
        "norme": ["L. 447/1995, art. 8", "DPCM 14/11/1997", "DM 16/03/1998", "L.R. Puglia 3/2002"],
        "servizi": ["valutazione-impatto-acustico-puglia", "relazione-acustica-attivita-produttive-puglia"],
    },
    {
        "slug": "polo-sportivo-autorizzazione-unica-zes",
        "titolo": "Ampliamento di un polo sportivo in Zona Economica Speciale",
        "h1": "Ampliamento di un polo sportivo <em>in Zona Economica Speciale</em>",
        "title": "Impatto acustico per un progetto in ZES | SozziSound",
        "descrizione": "Valutazione previsionale di impatto acustico per l'ampliamento di un polo sportivo con eventi, presentato con l'autorizzazione unica della ZES unica.",
        "sommario": "Un polo sportivo all'aperto in area agricola, con gare, tribune, ospitalità ed eventi, chiede di ampliarsi con l'autorizzazione unica prevista per la Zona Economica Speciale. Il Comune ha chiesto di valutare il rumore dell'intervento completo.",
        "anno": "2026",
        "luogo": "Provincia di Brindisi",
        "settore": "Sport, eventi e ricettività",
        "servizio": "Valutazione previsionale di impatto acustico",
        "foto": "polo-schema",
        "cifre": [
            ("455 ÷ 1.115 m", "distanza dei ricettori dai campi di gara"),
            ("6", "famiglie di sorgenti, dalla diffusione sonora ai mezzi agricoli"),
            ("4,5 dB", "differenziale nei giorni di gara, con il limitatore (limite 5 dB)"),
        ],
        "corpo": """<h2>Che cos'è la ZES</h2>
<p>La Zona Economica Speciale unica per il Mezzogiorno esiste dal 1° gennaio 2024 (decreto-legge 124/2023, art. 9) e comprende le regioni del Mezzogiorno, Puglia compresa (dalla fine del 2025 anche Marche e Umbria). Chi investe nella ZES presenta la domanda allo sportello unico digitale e ottiene un'autorizzazione unica, con una conferenza di servizi semplificata al posto dei singoli titoli (art. 15). Gli enti coinvolti si esprimono nello stesso procedimento, e il Comune valuta anche il rumore.</p>
<h2>La richiesta</h2>
<p>In conferenza di servizi il Comune ha chiesto una valutazione previsionale di impatto acustico dell'intervento nella sua configurazione completa: attività sportive con pubblico, ospitalità, ristorazione ed eventi, con sorgenti, orari, ricettori e mitigazioni.</p>
<h2>Che cosa abbiamo fatto</h2>
<p>Abbiamo misurato il rumore residuo, censito le sorgenti (diffusione sonora, impianti tecnici, tribune, parcheggio e traffico, mezzi agricoli) e calcolato i livelli ai ricettori secondo la UNI ISO 9613-2 per tre scenari: giornata ordinaria, giornata di gara, sera.</p>
<h2>Il risultato</h2>
<p>Nelle giornate ordinarie il contributo del polo resta sotto 43 dB(A) di giorno e 28 dB(A) di notte. Nei giorni di gara la diffusione sonora, al livello ipotizzato, avrebbe superato il differenziale. Non servono barriere: basta un limitatore tarato al collaudo, diffusori orientati verso le tribune e la musica sui campi spenta alle 22. Con queste regole i limiti sono rispettati presso tutti i ricettori.</p>""",
        "norme": ["L. 447/1995, art. 8", "DL 124/2023, artt. 9 e 15", "L.R. Puglia 3/2002, art. 16", "DPCM 14/11/1997"],
        "servizi": ["impatto-acustico-impianti-sportivi-puglia", "valutazione-impatto-acustico-puglia"],
    },
    {
        "slug": "barriera-acustica-cabina-elettrica",
        "titolo": "Barriera acustica per gli estrattori di una cabina elettrica",
        "h1": "Barriera acustica per gli <em>estrattori di una cabina elettrica</em>",
        "title": "Barriera acustica per una cabina elettrica | SozziSound",
        "descrizione": "Misure e progetto di una barriera fonoassorbente per gli estrattori d'aria di una cabina elettrica in area industriale, in provincia di Taranto.",
        "sommario": "Gli estrattori d'aria di una cabina elettrica, dentro un capannone industriale, scaricavano sul piazzale livelli oltre i limiti. Abbiamo misurato il rumore e progettato una barriera fonoassorbente, che è stata installata.",
        "anno": "2012",
        "luogo": "Area industriale, provincia di Taranto",
        "settore": "Energia e industria",
        "servizio": "Bonifica acustica",
        "foto": "barriera-sezione", "figure": ["misure-estrattori"],
        "cifre": [
            ("23", "misure sul piazzale, da 1 a 20 metri dalla parete"),
            ("87,3 dB(A)", "livello medio a 5 metri con tutti gli estrattori accesi"),
            ("15 ÷ 20 dB", "abbattimento atteso tra 100 Hz e 2 kHz"),
        ],
        "corpo": """<h2>La richiesta</h2>
<p>Una cabina elettrica di media tensione, ricavata in un capannone, è raffreddata da un aspiratore e cinque estrattori assiali, allineati su dieci metri di parete a 3,3 metri da terra. Scaricano su un piazzale usato per il transito e il deposito. Una prima relazione aveva trovato livelli oltre i limiti: serviva una soluzione.</p>
<h2>Che cosa abbiamo fatto</h2>
<p>Abbiamo eseguito 23 misure con le macchine accese in combinazioni diverse, a distanze da 1 a 20 metri. A 5 metri la media era 87,3 dB(A), a 10 metri 85,0: il livello calava meno del previsto in campo libero, per il contributo delle riflessioni sul piazzale. Su questi dati abbiamo dimensionato la barriera.</p>
<h2>Il progetto</h2>
<p>Due blocchi di quattro pannelli fonoassorbenti, montati davanti agli estrattori su staffe in acciaio ancorate alla parete e inclinate a 120 gradi, a mezzo metro dalle bocche. Il progetto comprende il particolare costruttivo delle staffe e la verifica dei carichi. L'abbattimento atteso è di 15-20 dB nelle frequenze tra 100 Hz e 2 kHz. Nello stesso incarico abbiamo valutato l'esposizione al rumore degli addetti.</p>""",
        "norme": ["L. 447/1995", "L.R. Puglia 3/2002", "DM 16/03/1998"],
        "servizi": ["bonifica-acustica-puglia", "rumore-impianti-tecnici-puglia", "sicurezza-rumore-lavoro-puglia"],
    },
]

# Altri incarichi, raggruppati per tipo: cinque voci della pagina lavori/, senza conteggi né anni
# (indicazione di Emanuele del 4/12/2026). Ogni voce: che cosa facciamo in una o due frasi, al più un
# esempio anonimo e i servizi collegati. Gli «id» sono le ancore lavori/#<id>, citate anche dagli
# articoli del blog nel campo «lavori»: non cambiarli senza aggiungere un alias in ALIAS.
RACCOLTE = [
    {
        "id": "impatto-acustico",
        "titolo": "Valutazioni di impatto acustico",
        "testo": "Il Comune la chiede a chi apre, amplia o modifica un'attività che può fare rumore verso l'esterno. Misuriamo il rumore di fondo, stimiamo quello dell'attività presso le case vicine e lo confrontiamo con i limiti.",
        "esempi": [],
        "servizi": ["valutazione-impatto-acustico-puglia", "relazione-acustica-attivita-produttive-puglia", "rumore-attivita-commerciali-artigianali-puglia"],
    },
    {
        "id": "liti-condominiali",
        "titolo": "Liti tra vicini e perizie",
        "testo": "Misuriamo il rumore in casa di chi lo subisce, nelle ore in cui disturba, e lo confrontiamo con il rumore di fondo. La relazione serve all'avvocato o al giudice per valutare la normale tollerabilità.",
        "esempi": [
            ("Autoclave condominiale", "La pompa partiva 109 volte in un'ora. A finestre chiuse il ronzio superava il rumore di fondo di 7-12 dB, ben oltre il criterio dei 3 dB usato spesso in giudizio."),
        ],
        "servizi": ["perizie-acustiche-controversie-puglia", "rumore-impianti-tecnici-puglia"],
    },
    {
        "id": "luoghi-di-lavoro",
        "titolo": "Rumore nei luoghi di lavoro",
        "testo": "Misuriamo il rumore a cui sono esposti i lavoratori, mansione per mansione, e calcoliamo l'esposizione giornaliera.",
        "esempi": [],
        "servizi": ["sicurezza-rumore-lavoro-puglia"],
    },
    {
        "id": "concerti-eventi",
        "titolo": "Concerti ed eventi",
        "testo": "Per un concerto o una festa con musica all'aperto il Comune può chiedere una valutazione di impatto acustico o un'autorizzazione in deroga. Misuriamo con l'impianto acceso, al volume dell'evento.",
        "esempi": [
            ("Concerto all'aperto in centro storico", "Alle abitazioni il livello restava quello della piazza, con un differenziale di 0,5 dB."),
        ],
        "servizi": ["deroga-acustica-eventi-puglia", "valutazione-impatto-acustico-puglia"],
    },
    {
        "id": "musica-locali",
        "titolo": "Musica nei locali",
        "testo": "Bar e ristoranti con musica, dal vivo o diffusa, devono rispettare i limiti verso le case vicine. Calcoliamo fino a che volume può arrivare l'impianto, di giorno e di sera.",
        "esempi": [
            ("Musica davanti a un ristorante", "Cassa da 123 dB(A) e una finestra a 10 metri: il volume a un metro non doveva superare 71 dB(A) prima delle 22 e 65 dopo. Nessuna deroga necessaria."),
        ],
        "servizi": ["impatto-acustico-locali-musica-puglia", "verifica-livelli-sonori-locali-puglia"],
    },
]

# Vecchi nomi di ancora ancora validi (alias -> id). Vuoto finché nessun id cambia.
ALIAS = {}

PER_SLUG = {x["slug"]: x for x in LAVORI}
for _x in LAVORI:
    _x["url"] = f"lavori/{_x['slug']}.html"
for _r in RACCOLTE:
    _r["url"] = f"lavori/#{_r['id']}"
PER_RACCOLTA = {r["id"]: r for r in RACCOLTE}
PER_RACCOLTA.update({vecchio: PER_RACCOLTA[nuovo] for vecchio, nuovo in ALIAS.items()})

# Lavori mostrati nella home
IN_HOME = [x["slug"] for x in LAVORI]
