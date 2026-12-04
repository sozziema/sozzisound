"""Lavori: casi studio raccontati in forma anonima.

Regole (valgono sempre):
- Nessun nome di cliente, indirizzo, comune, nome di locale o di struttura, dato catastale.
  Il luogo si indica al massimo come «Puglia».
- Niente foto di interni abitati, facciate, insegne o luoghi riconoscibili: solo strumenti e impianti.
- Ogni cifra viene dalla relazione consegnata. Ogni norma citata è in _src/norme-verificate.md.
- Nessun lavoro ancora in corso di autorizzazione da parte del cliente.

Campi: slug, titolo, h1, title, descrizione (110-165 caratteri), sommario, data (AAAA-MM-GG,
data della relazione), periodo (come compare in pagina), tipo, contesto, norme, consegnato,
cifre [(valore, spiegazione)], corpo, foto (chiave di contenuti/foto.py o ""), servizi, guide, articoli.
"""

LAVORI = [
    {
        "slug": "autoclave-condominiale-rumore-notturno",
        "titolo": "Il ronzio dell'autoclave condominiale nelle camere da letto",
        "h1": "Il ronzio <em>dell'autoclave condominiale</em> nelle camere da letto",
        "title": "Rumore dell'autoclave condominiale: un caso misurato | SozziSound",
        "descrizione": "Caso studio: misure notturne in un appartamento disturbato dall'autoclave condominiale, confronto con il rumore di fondo e normale tollerabilità.",
        "sommario": "Una famiglia sentiva la pompa dell'impianto idrico del condominio partire di continuo, anche di notte. Ci ha chiesto di misurare quel rumore e di dire, numeri alla mano, se superava la normale tollerabilità.",
        "data": "2026-11-30",
        "periodo": "Novembre 2026",
        "tipo": "Perizia fonometrica",
        "contesto": "Appartamento in un edificio residenziale, Puglia",
        "norme": ["Codice civile, art. 844", "DPCM 14/11/1997, art. 4", "DM 16/03/1998", "DPCM 5/12/1997"],
        "consegnato": "Relazione tecnica fonometrica con misure, grafici e spettri, firmata da due tecnici competenti",
        "cifre": [
            ("109", "avviamenti della pompa in circa 58 minuti di registrazione"),
            ("+7 ÷ 12 dB", "aumento del livello nella camera più esposta, a finestre chiuse"),
            ("315 Hz", "la banda in cui il rumore della pompa è più forte"),
        ],
        "corpo": """<h2>Il problema</h2>
<p>L'impianto di pressurizzazione idrica del condominio, cioè l'autoclave, si trova al piano seminterrato, in una sala accanto al vano scala. La cameretta confina proprio con quel vano. Ogni volta che in un appartamento qualcuno apre un rubinetto, la pompa parte, e in casa si sente un ronzio. Di notte, con le finestre chiuse, è l'unico rumore della stanza.</p>
<p>Il criterio differenziale del DPCM 14/11/1997 non si applica agli impianti fissi dell'edificio a uso comune, per il disturbo dentro lo stesso edificio. Il riferimento è quindi la normale tollerabilità dell'art. 844 del codice civile, che nella pratica dei tribunali si valuta confrontando il rumore con il rumore di fondo del luogo.</p>

<h2>Che cosa abbiamo fatto</h2>
<p>Abbiamo misurato una sera intera, in due camere da letto, prima e dopo le 22, sia a finestre chiuse sia a finestre aperte. La pompa funzionava normalmente, senza forzarla: partiva quando nel palazzo si prelevava acqua.</p>
<p>Il fonometro di classe 1 registrava il livello ogni decimo di secondo, insieme allo spettro in terzi di ottava. In questo modo ogni avviamento si riconosce nel grafico, e si può separare il rumore della pompa dagli altri rumori di casa e della strada. Prima e dopo le misure abbiamo controllato la calibrazione, come chiede il DM 16/03/1998.</p>

<h2>Che cosa abbiamo trovato</h2>
<div class="tabella-wrap"><table class="tabella">
<caption>Finestre chiuse. Livelli in dB(A). Il rumore di fondo è misurato a pompa ferma.</caption>
<thead><tr><th>Locale e periodo</th><th class="n">Pompa in funzione</th><th class="n">Rumore di fondo</th><th class="n">Differenza</th></tr></thead>
<tbody>
<tr><th>Camera più esposta, giorno</th><td class="n">33,0</td><td class="n">20,6 ÷ 24,7</td><td class="n">+8,3 ÷ 12,4</td></tr>
<tr><th>Camera più esposta, notte</th><td class="n">31,0</td><td class="n">20,3 ÷ 24,0</td><td class="n">+7,0 ÷ 10,7</td></tr>
<tr><th>Seconda camera, giorno</th><td class="n">26,9</td><td class="n">20,1 ÷ 21,6</td><td class="n">+5,3 ÷ 6,8</td></tr>
<tr><th>Seconda camera, notte</th><td class="n">25,0</td><td class="n">20,0 ÷ 21,5</td><td class="n">+3,5 ÷ 5,0</td></tr>
</tbody></table></div>
<p>In valore assoluto 31-33 dB(A) sono livelli bassi. Il punto è che la stanza, con la pompa ferma, è quasi silenziosa: intorno a 20-25 dB(A). Il ronzio si stacca di 7-12 dB nella camera più vicina alla sala idrica e di 3,5-7 dB nell'altra, sempre oltre la soglia di 3 dB usata per la normale tollerabilità.</p>
<p>Lo spettro spiega che cosa si sente: con la pompa accesa le bande tra 250 e 500 Hz crescono di 12-21 dB, con il massimo a 315 Hz. Abbiamo verificato anche se ci fossero componenti tonali o impulsive secondo il DM 16/03/1998: i criteri non erano soddisfatti e non abbiamo applicato penalizzazioni.</p>
<p>A finestre aperte il traffico copre quasi tutto e la differenza scende intorno a 1 dB. È un dato utile, perché dice che il problema riguarda il riposo a finestre chiuse, cioè la condizione normale nelle notti d'inverno.</p>

<h2>Come è stata scritta la relazione</h2>
<p>Abbiamo indicato con chiarezza i limiti della misura. Con un fondo di 20 dB(A) si è vicini al rumore proprio dello strumento, quindi le differenze sono stimate per difetto. Il numero di avviamenti dipende dai consumi d'acqua e può cambiare in altri giorni. Abbiamo riportato i massimi della pompa anche rispetto ai 35 dB(A) che il DPCM 5/12/1997 fissa per gli impianti a funzionamento discontinuo, precisando che non era una verifica formale dei requisiti dell'edificio.</p>
<p>La decisione sulla tollerabilità spetta al giudice. Il nostro compito era dargli misure ripetibili e leggibili anche da chi non è del mestiere.</p>""",
        "foto": "sala-idrica",
        "servizi": ["perizie-acustiche-controversie-puglia", "rumore-impianti-tecnici-puglia"],
        "guide": ["rumore-del-vicino-normale-tollerabilita", "rilievo-fonometrico-come-si-svolge"],
        "articoli": ["rumore-autoclave-condominio-cosa-fare"],
    },
    {
        "slug": "musica-dal-vivo-davanti-al-ristorante",
        "titolo": "Una serata di musica dal vivo davanti a un ristorante del centro storico",
        "h1": "Una serata di <em>musica dal vivo</em> davanti a un ristorante del centro storico",
        "title": "Musica dal vivo davanti a un locale: un caso | SozziSound",
        "descrizione": "Caso studio: valutazione previsionale per una serata di musica davanti a un ristorante, con la finestra di un'abitazione a 10 metri dalla cassa.",
        "sommario": "Un ristorante voleva organizzare una serata con musica dal vivo all'esterno, nel centro storico. La finestra più vicina era al primo piano, a una decina di metri dalla cassa. La domanda era semplice: a che volume si può suonare?",
        "data": "2026-08-21",
        "periodo": "Estate 2026",
        "tipo": "Valutazione previsionale di impatto acustico",
        "contesto": "Evento temporaneo all'aperto in un centro storico, Puglia",
        "norme": ["L. 447/1995, art. 8", "L.R. Puglia 3/2002, art. 17", "DPCM 14/11/1997"],
        "consegnato": "Relazione previsionale con misura del rumore residuo, calcolo e livelli di esercizio da rispettare",
        "cifre": [
            ("10 m", "distanza tra la cassa e la finestra più esposta"),
            ("123 dB(A)", "livello della cassa a piena potenza, a 1 metro"),
            ("71 e 65 dB(A)", "livelli massimi prescritti a 1 metro, prima e dopo le 22"),
        ],
        "corpo": """<h2>Il problema</h2>
<p>L'impianto previsto era piccolo: un mixer e una sola cassa attiva, davanti all'ingresso. In una piazza aperta sarebbe stato poco. In una strada stretta del centro storico, con le abitazioni sopra i locali, la prima finestra era a circa 10 metri.</p>
<p>Per le manifestazioni musicali la L.R. Puglia 3/2002 (art. 17) fissa in facciata all'edificio più esposto 65 dB(A) fino alle 22 e 55 dB(A) dalle 22 alle 24. Dentro le abitazioni vale anche il criterio differenziale del DPCM 14/11/1997.</p>

<h2>Che cosa abbiamo fatto</h2>
<p>Due giorni prima dell'evento abbiamo misurato il rumore residuo sulla facciata più esposta, negli stessi orari della serata. Era una sera d'estate in centro, con il rumore tipico di persone e locali: 51,5 dB(A) tra le 21 e le 22, 48,3 dB(A) dopo le 22.</p>
<p>Poi abbiamo calcolato, secondo la UNI ISO 9613-2, quanto della potenza della cassa sarebbe arrivato alla finestra, partendo dai dati del costruttore.</p>

<h2>Che cosa abbiamo trovato</h2>
<p>A piena potenza la cassa dichiara 123 dB(A) a un metro. Alla finestra ne sarebbero arrivati circa 106: oltre 40 dB sopra il limite. Per rientrare il livello misurato a un metro dalla cassa non doveva superare 71 dB(A) fino alle 22 e 65 dB(A) dopo. Sono 52 e 58 dB in meno rispetto alla piena potenza.</p>
<p>Con quei livelli il contributo in facciata scendeva a 54,0 e 48,0 dB(A), entro i limiti dell'art. 17, con un differenziale di 4,4 dB prima delle 22 e 2,9 dB dopo. Rispettando le prescrizioni, l'evento non aveva bisogno di una deroga ai limiti.</p>

<h2>Le prescrizioni</h2>
<ul>
<li>Livello di esercizio non superiore a 71 dB(A) fino alle 22 e a 65 dB(A) dalle 22 alle 24, misurato a un metro dalla cassa, in asse.</li>
<li>Cassa orientata lontano dalla finestra più esposta.</li>
<li>Una sola cassa, senza subwoofer.</li>
</ul>
<p>Sono numeri che sorprendono chi organizza: in pratica una musica di accompagnamento. Averli prima, scritti, evita di scoprirli la sera stessa con una segnalazione dei vicini.</p>""",
        "foto": "",
        "servizi": ["deroga-acustica-eventi-puglia", "impatto-acustico-locali-musica-puglia"],
        "guide": ["musica-nei-locali-limiti-deroghe", "bar-ristoranti-alberghi-impatto-acustico"],
        "articoli": ["musica-dal-vivo-all-aperto-quanto-si-puo-alzare-il-volume"],
    },
    {
        "slug": "concerto-all-aperto-centro-storico",
        "titolo": "Un concerto all'aperto in uno spazio storico, misurato con l'impianto acceso",
        "h1": "Un concerto all'aperto <em>misurato con l'impianto acceso</em>",
        "title": "Concerto all'aperto: un caso misurato | SozziSound",
        "descrizione": "Caso studio: valutazione di impatto acustico per tre serate di concerto all'aperto in un centro storico, con misure eseguite durante la prova dell'impianto.",
        "sommario": "Tre serate di concerto in uno spazio all'aperto di un centro storico, con due diffusori e due subwoofer. Invece di affidarci solo al calcolo, abbiamo misurato con l'impianto acceso al volume previsto.",
        "data": "2026-09-25",
        "periodo": "Settembre 2026",
        "tipo": "Valutazione previsionale di impatto acustico",
        "contesto": "Manifestazione temporanea in un centro storico, Puglia",
        "norme": ["L. 447/1995, art. 8", "L.R. Puglia 3/2002, art. 17", "DPCM 14/11/1997", "DPCM 215/1999"],
        "consegnato": "Relazione previsionale con misure del residuo, misure con impianto in funzione e livello di esercizio",
        "cifre": [
            ("90 dB(A)", "livello di esercizio a 1 metro dalla cassa, verificato sul posto"),
            ("0,5 dB", "differenziale misurato di giorno presso le abitazioni"),
            ("54,6 dB(A)", "rumore residuo notturno della piazza, già prima del concerto"),
        ],
        "corpo": """<h2>Il problema</h2>
<p>L'organizzatore di un concerto all'aperto, in uno spazio storico affacciato su una piazza, doveva presentare la valutazione di impatto acustico per tre serate, dalle 21 alle 24. Le abitazioni più esposte erano al secondo piano di due edifici sulla piazza.</p>

<h2>Che cosa abbiamo fatto</h2>
<p>Abbiamo misurato il rumore residuo presso le due abitazioni, di giorno e di notte. Poi, con il service, abbiamo acceso l'impianto al livello previsto per il concerto, 90 dB(A) a un metro dalla cassa, e abbiamo misurato di nuovo negli stessi punti. Abbiamo controllato anche il livello nell'area del pubblico.</p>

<h2>Che cosa abbiamo trovato</h2>
<p>La piazza era già rumorosa per conto suo: traffico e persone portavano il residuo a circa 59,5-59,7 dB(A) di giorno e 54,6-54,8 dB(A) di notte. Con l'impianto acceso le misure alle abitazioni restavano praticamente uguali al residuo. Il differenziale diurno era di 0,5 dB, e quello previsto di notte, a parità di livello, di 1,3-1,4 dB, contro un limite di 3.</p>
<p>Di notte il residuo superava già da solo il limite assoluto di immissione della classe III, 50 dB(A). Nella relazione lo abbiamo scritto chiaramente: è una condizione che esiste a prescindere dal concerto, e che riguarda il risanamento di competenza del Comune. Il contributo dell'evento al livello notturno era di 0,4 dB, e l'impianto rispettava tutti i limiti riferibili a lui.</p>
<p>Nell'area del pubblico il livello massimo misurato era 86,0 dB(A). Il DPCM 215/1999 non si applica alle manifestazioni temporanee, ma è comunque un valore ben sotto i limiti di quel decreto.</p>

<h2>Il risultato</h2>
<p>Una sola prescrizione: livello di esercizio non superiore a 90 dB(A) a un metro dalla cassa, senza bisogno di abbassarlo dopo le 22 e senza richiesta di deroga. Misurare con l'impianto acceso ha tolto i margini di incertezza del calcolo e ha dato all'organizzatore un numero preciso da comunicare al fonico.</p>""",
        "foto": "mixer-concerto",
        "servizi": ["deroga-acustica-eventi-puglia", "valutazione-impatto-acustico-puglia"],
        "guide": ["musica-nei-locali-limiti-deroghe", "classificazione-acustica-comunale"],
        "articoli": ["musica-dal-vivo-all-aperto-quanto-si-puo-alzare-il-volume"],
    },
    {
        "slug": "parete-divisoria-controparete-o-parete-doppia",
        "titolo": "Voci e televisione attraverso una parete: controparete o parete nuova?",
        "h1": "Voci e televisione attraverso una parete: <em>controparete o parete nuova?</em>",
        "title": "Controparete o parete doppia? Un caso di isolamento | SozziSound",
        "descrizione": "Caso studio: una parete in calcestruzzo aerato lascia passare voci e TV. Due soluzioni calcolate con la UNI EN ISO 12354-1 e messe a confronto.",
        "sommario": "Una stanza era stata divisa in due con una parete in blocchi di calcestruzzo aerato. Da un lato si sentivano voci, musica e televisione dell'altro. Il committente ci ha chiesto se conveniva una controparete o rifare la parete.",
        "data": "2026-10-24",
        "periodo": "Ottobre 2026",
        "tipo": "Progettazione acustica",
        "contesto": "Immobile esistente, partizione interna, Puglia",
        "norme": ["DPCM 5/12/1997", "UNI EN ISO 12354-1"],
        "consegnato": "Relazione di valutazione previsionale e due tavole con stratigrafie e prescrizioni esecutive",
        "cifre": [
            ("43 ÷ 45 dB", "isolamento stimato in opera della parete esistente (R'w)"),
            ("+7 ÷ 10 dB", "miglioramento atteso con le due soluzioni studiate"),
            ("≈ 55 dB", "il massimo ottenibile trattando solo la parete divisoria"),
        ],
        "corpo": """<h2>Il problema</h2>
<p>In origine c'era un'unica stanza. Era stata divisa con una parete in blocchi di calcestruzzo aerato da 25 cm, intonacata sui due lati. Pavimento, soffitto e pareti laterali erano rimasti continui da un ambiente all'altro.</p>
<p>Il calcestruzzo aerato è leggero e rigido. Il suo potere fonoisolante ha un avvallamento proprio tra 125 e 500 Hz, dove cade gran parte dell'energia della voce e dei dialoghi televisivi. Per questo il disturbo riguardava proprio quei rumori.</p>

<h2>Che cosa abbiamo fatto</h2>
<p>Abbiamo stimato l'isolamento della parete esistente e di due soluzioni, con il metodo semplificato della UNI EN ISO 12354-1. Il metodo somma la trasmissione attraverso la parete e i dodici percorsi laterali attraverso solaio, soffitto e pareti collegate. Per ogni soluzione abbiamo disegnato la stratigrafia e scritto le prescrizioni di posa.</p>
<ul>
<li><strong>Soluzione A</strong>: controparete a secco sul solo lato del committente, su orditura metallica indipendente, con lana minerale e due lastre in gesso rivestito ad alta densità separate da una membrana. Spessore aggiunto 8,9 cm, entro i 10 disponibili.</li>
<li><strong>Soluzione B</strong>: demolizione e nuova parete doppia di 40 cm, asimmetrica: una fodera pesante in conci di tufo collegata alla struttura, una fodera leggera in laterizio su fasce elastiche, lana minerale nell'intercapedine.</li>
</ul>

<h2>Che cosa abbiamo trovato</h2>
<div class="tabella-wrap"><table class="tabella">
<caption>Stime con il metodo semplificato della UNI EN ISO 12354-1. Condizioni diverse da quelle ipotizzate possono spostare i risultati di 2-3 dB.</caption>
<thead><tr><th></th><th class="n">Stato di fatto</th><th class="n">Soluzione A</th><th class="n">Soluzione B</th></tr></thead>
<tbody>
<tr><th>Spessore</th><td class="n">28 cm</td><td class="n">36,9 cm</td><td class="n">40 cm</td></tr>
<tr><th>R'w in opera</th><td class="n">43 ÷ 45 dB</td><td class="n">50 ÷ 53 dB</td><td class="n">51 ÷ 54 dB</td></tr>
<tr><th>Miglioramento</th><td class="n">–</td><td class="n">+7 ÷ 9 dB</td><td class="n">+8 ÷ 10 dB</td></tr>
<tr><th>Lavori</th><td class="n">–</td><td class="n">un lato, a secco, pochi giorni</td><td class="n">due lati, alcune settimane</td></tr>
<tr><th>Verifica strutturale</th><td class="n">–</td><td class="n">non necessaria</td><td class="n">necessaria</td></tr>
</tbody></table></div>
<p>Le due soluzioni danno risultati simili, perché in entrambe il limite lo fissano le trasmissioni laterali. Con quelle strutture, intervenendo solo sulla parete divisoria, si arriva al massimo a circa 55 dB.</p>
<p>Abbiamo controllato anche l'ipotesi da cui era partito il committente, una parete doppia con due fodere in laterizio da 12 e 11 cm. Le prove di laboratorio su pareti simili non garantiscono il risultato sperato: in opera si stimano 49-51 dB, non meglio della controparete.</p>
<p>Tradotto in quello che si sente: una conversazione a voce normale passa da percepibile a non udibile con entrambe le soluzioni; la musica ad alto volume resta udibile, soprattutto nei bassi.</p>

<h2>Che cosa insegna</h2>
<p>Prima di demolire conviene sapere dove passa il suono. Qui una controparete ben posata, con giunti sigillati e senza fissaggi rigidi, dava quasi lo stesso risultato della parete nuova, con meno lavori e senza toccare la struttura. Il risultato reale si controlla con una misura in opera a lavori finiti.</p>""",
        "foto": "",
        "servizi": ["progettazione-acustica-ambienti-puglia", "requisiti-acustici-passivi-puglia", "bonifica-acustica-puglia"],
        "guide": ["requisiti-acustici-passivi-dpcm-5-12-1997", "rumore-del-vicino-normale-tollerabilita"],
        "articoli": ["controparete-acustica-quanto-isola"],
    },
    {
        "slug": "centro-sportivo-eventi-area-agricola",
        "titolo": "L'ampliamento di un centro sportivo con eventi in area agricola",
        "h1": "L'ampliamento di un <em>centro sportivo con eventi</em> in area agricola",
        "title": "Impatto acustico di un centro sportivo con eventi | SozziSound",
        "descrizione": "Caso studio: valutazione previsionale per l'ampliamento di un centro sportivo all'aperto con tribune, ospitalità ed eventi, e le prescrizioni di esercizio.",
        "sommario": "Un centro sportivo all'aperto in area agricola voleva ampliarsi con nuove strutture, ospitalità ed eventi con pubblico. Il Comune ha chiesto una valutazione di impatto acustico dell'intervento nella sua configurazione completa.",
        "data": "2026-11-23",
        "periodo": "Novembre 2026",
        "tipo": "Valutazione previsionale di impatto acustico",
        "contesto": "Impianto sportivo all'aperto con ricettività, area agricola, Puglia",
        "norme": ["L. 447/1995, art. 8", "L.R. Puglia 3/2002, art. 16", "DPCM 14/11/1997", "UNI ISO 9613-2"],
        "consegnato": "Relazione previsionale con misure del residuo, modello di calcolo, prescrizioni di esercizio e piano di collaudo",
        "cifre": [
            ("6", "famiglie di sorgenti considerate, dalla diffusione sonora ai mezzi agricoli"),
            ("455 ÷ 1.115 m", "distanza dei ricettori dai campi di gara"),
            ("4,5 dB", "differenziale previsto nei giorni di gara, con il limitatore tarato"),
        ],
        "corpo": """<h2>Il problema</h2>
<p>Il progetto prevedeva nuovi campi di gara con tribune, strutture ricettive, ristorazione e un parcheggio. Nel procedimento il Comune aveva rilevato che la documentazione non valutava l'impatto acustico dell'intervento nel suo insieme e aveva chiesto di considerare tutte le attività: sportive, ricettive ed eventi, con sorgenti, orari, ricettori ed eventuali mitigazioni.</p>

<h2>Che cosa abbiamo fatto</h2>
<p>Abbiamo censito le sorgenti: l'impianto di diffusione sonora dei campi, gli impianti tecnici dei vari edifici, il pubblico delle tribune, il parcheggio e il traffico indotto, i mezzi agricoli per la lavorazione del fondo dei campi. Abbiamo individuato i ricettori, tutti a distanze tra 455 e 1.115 metri dai campi, e misurato il rumore residuo: 50,8 dB(A) di giorno e 40,2 dB(A) di notte.</p>
<p>Il calcolo è stato eseguito secondo la UNI ISO 9613-2, con ipotesi cautelative, per tre scenari: giornata ordinaria, giornata di gara, fascia serale e notturna. L'area ricade in classe III del piano comunale.</p>

<h2>Che cosa abbiamo trovato</h2>
<p>Nelle giornate ordinarie il contributo del centro ai ricettori non superava 42,6 dB(A) di giorno e 27,1 dB(A) di notte: il livello restava di fatto quello di sempre. Le giornate di gara erano il punto critico. Con la diffusione sonora al livello ipotizzato, il differenziale avrebbe toccato il limite di 5 dB con un campo in funzione e sarebbe arrivato a 6,6 dB con due campi insieme.</p>
<p>La soluzione non richiedeva barriere: bastava limitare la potenza sonora della diffusione a 114 dB(A) con un solo campo e a 112 dB(A) per campo con due campi insieme. Così il contributo ai ricettori non superava 53,5 dB(A) e il differenziale 4,5 dB. Tra le 22 e le 24 le attività all'aperto senza diffusione sui campi restavano a 2,4 dB, sotto il limite notturno di 3.</p>

<h2>Le prescrizioni</h2>
<ul>
<li>Limitatore su ogni zona del processore audio, tarato con il fonometro al collaudo e protetto da password.</li>
<li>Diffusori orientati verso tribune e campo, inclinati verso il basso, non puntati verso i ricettori.</li>
<li>Diffusione sui campi dalle 9 alle 18 e dalle 19 alle 22; dopo le 22 spenta o a livello di sottofondo.</li>
<li>Pompe di calore e unità esterne in modalità silenziata di notte, su supporti antivibranti, lontane dalle finestre e non rivolte verso i ricettori.</li>
<li>Arrivi e partenze dei mezzi pesanti di giorno, motori spenti in sosta.</li>
<li>Collaudo acustico ai ricettori più esposti durante la prima manifestazione.</li>
</ul>
<p>Per un progetto di questa scala il risultato più utile è un elenco di regole di gestione chiare, che il gestore può applicare e il Comune può controllare.</p>""",
        "foto": "",
        "servizi": ["impatto-acustico-impianti-sportivi-puglia", "valutazione-impatto-acustico-puglia", "collaudo-acustico-edifici-puglia"],
        "guide": ["legge-regionale-puglia-3-2002-acustica", "impatto-acustico-e-clima-acustico-differenze"],
        "articoli": [],
    },
]

PER_SLUG = {x["slug"]: x for x in LAVORI}
for _x in LAVORI:
    _x["url"] = f"lavori/{_x['slug']}.html"

# Lavori mostrati nella home
IN_HOME = [
    "autoclave-condominiale-rumore-notturno",
    "musica-dal-vivo-davanti-al-ristorante",
    "parete-divisoria-controparete-o-parete-doppia",
]
