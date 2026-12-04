"""Fotografie reali dello studio usate nel sito.

Regole: solo foto scattate durante il lavoro, ritagliate sullo strumento. Niente luoghi o
persone riconoscibili (gli interni delle abitazioni vanno sfocati fino a non distinguersi), niente dati di posizione nei file (salvarli senza EXIF). Le didascalie
dicono che tipo di misura è, mai dove o per chi.

FOTO          le immagini disponibili, in assets/foto/
NELLE_PAGINE  in quale pagina compare ciascuna (indirizzo della pagina -> chiave della foto)
"""

FOTO = {
    "esterno": {
        "file": "assets/foto/misura-esterno.jpg", "w": 1200, "h": 1500,
        "alt": "Fonometro tenuto in mano durante una misura all'aperto: sul display i livelli rilevati",
        "didascalia": "Una misura all'aperto per una valutazione di impatto acustico.",
    },
    "abitazione": {
        "file": "assets/foto/misura-abitazione.jpg", "w": 750, "h": 1000,
        "alt": "Fonometro su cavalletto durante una misura in abitazione",
        "didascalia": "Una misura in abitazione, per una verifica di normale tollerabilità tra vicini.",
    },
    "lettura": {
        "file": "assets/foto/lettura-fonometro.jpg", "w": 900, "h": 900,
        "alt": "Display di un fonometro al termine di una misura di cinque minuti",
        "didascalia": "Il display al termine di una misura di cinque minuti: livello equivalente (Leq), picco (Lpkmx) e livello massimo (LFmx).",
    },
    "soil-washing": {
        "file": "assets/foto/soil-washing-porto.jpg", "w": 1600, "h": 1164,
        "alt": "Impianto di lavaggio delle sabbie dragate sulla banchina di un porto, con il borgo sullo sfondo",
        "didascalia": "L'impianto di soil washing sulla banchina, con le case del borgo oltre il bacino.",
    },
    "sala-idrica": {
        "file": "assets/foto/sala-idrica.jpg", "w": 1200, "h": 676,
        "alt": "Sala idrica condominiale con serbatoio di accumulo, elettropompa e vaso di espansione",
        "didascalia": "La sala idrica di un condominio: serbatoio, elettropompa e vaso di espansione. Il rumore della pompa arrivava nelle camere attraverso le strutture.",
    },
    "mixer-concerto": {
        "file": "assets/foto/mixer-concerto.jpg", "w": 1010, "h": 850,
        "alt": "Mixer digitale di un concerto all'aperto, durante la prova dell'impianto",
        "didascalia": "Il mixer durante la prova dell'impianto: abbiamo misurato alle abitazioni con il volume del concerto.",
    },
    "barriera-sezione": {
        "file": "assets/foto/barriera-sezione.jpg", "w": 1000, "h": 700, "disegno": True,
        "alt": "Disegno tecnico della barriera: a sinistra il prospetto con i pannelli fonoassorbenti davanti all'estrattore, a destra il particolare della staffa ancorata al muro",
        "didascalia": "La barriera progettata, in sezione: pannelli fonoassorbenti su staffe in acciaio ancorate al muro, a 50 cm dalle bocche degli estrattori. Dalla relazione del 2012.",
    },
    "misure-estrattori": {
        "file": "assets/foto/misure-estrattori.jpg", "w": 990, "h": 625, "disegno": True,
        "alt": "Schema dei punti di misura disposti a semicerchio davanti agli estrattori, da 1 a 20 metri, con i livelli in decibel",
        "didascalia": "I 23 punti di misura attorno alle bocche degli estrattori, da 1 a 20 m dal muro, con i livelli in dB(A).",
    },
    "polo-schema": {
        "file": "assets/foto/polo-sportivo-schema.jpg", "w": 1600, "h": 1000, "disegno": True,
        "alt": "Schema indicativo del polo sportivo: campi, scuderie e servizi con dieci sorgenti di rumore, e cinque abitazioni intorno tra 455 e 1.090 metri",
        "didascalia": "Schema indicativo, non in scala: le dieci sorgenti di rumore del polo e le cinque abitazioni più vicine, con la distanza dai campi di gara.",
    },
}

NELLE_PAGINE = {
    "lavori/soil-washing-porto-villanova-ostuni.html": "soil-washing",
    "servizi/perizie-acustiche-controversie-puglia.html": "abitazione",
    "guide/rumore-del-vicino-normale-tollerabilita.html": "abitazione",
    "guide/rilievo-fonometrico-come-si-svolge.html": "lettura",
    "servizi/valutazione-impatto-acustico-puglia.html": "lettura",
    "servizi/impatto-acustico-locali-musica-puglia.html": "esterno",
}
