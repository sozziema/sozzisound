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
}

NELLE_PAGINE = {
    "servizi/perizie-acustiche-controversie-puglia.html": "abitazione",
    "guide/rumore-del-vicino-normale-tollerabilita.html": "abitazione",
    "guide/rilievo-fonometrico-come-si-svolge.html": "lettura",
    "servizi/valutazione-impatto-acustico-puglia.html": "lettura",
    "servizi/impatto-acustico-locali-musica-puglia.html": "esterno",
}
