"""Articoli del blog.

Ogni articolo è un file Markdown in _src/blog/, con in testa i campi e poi, dopo una riga «---»,
il testo. Per pubblicare un articolo basta aggiungere il suo file e rigenerare il sito: gli articoli
escono uno alla volta, ciascuno con il suo commit.

Campi in testa (uno per riga, «campo: valore»):
  slug         indirizzo della pagina: blog/<slug>.html
  titolo       titolo dell'articolo
  title        titolo per i motori di ricerca, al massimo 65 caratteri con « | SozziSound»
  descrizione  descrizione per i motori di ricerca, tra 110 e 165 caratteri
  sommario     due o tre frasi sotto il titolo
  data         data di pubblicazione, AAAA-MM-GG
  aggiornato   (facoltativo) data dell'ultimo aggiornamento, AAAA-MM-GG
  sintesi      punti chiave: righe successive che iniziano con «- »
  norme        riferimenti normativi, separati da «;»
  servizi      slug delle pagine servizio collegate, separati da «;»
  guide        (facoltativo) slug delle guide collegate, separati da «;»
  lavori       (facoltativo) slug dei casi studio collegati, separati da «;»
  fonti        (facoltativo) indirizzi delle fonti, separati da «;». Ogni voce può avere un'etichetta
               nella forma «etichetta | indirizzo» (es. «DPR 227/2011 | https://…»); senza etichetta
               si mostra il nome del sito, che però si ripete uguale se due fonti stanno sullo stesso sito.

Il testo usa un Markdown semplice: «## » e «### » per i titoli, paragrafi separati da una riga vuota,
elenchi con «- » o «1. », [testo](indirizzo) per i collegamenti, *corsivo* e **grassetto**,
tabelle con le barre verticali (prima riga intestazione, seconda riga di trattini).
Le regole per i testi sono quelle di _src/README.md.
"""

import html
import re
from pathlib import Path

CARTELLA = Path(__file__).resolve().parent.parent / "blog"

ELENCHI = ("norme", "servizi", "guide", "lavori", "fonti")


def _in_linea(testo):
    t = html.escape(testo, quote=False)
    t = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", lambda m: f'<a href="{m.group(2)}">{m.group(1)}</a>', t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", t)
    return t


def _tabella(righe):
    celle = [[c.strip() for c in r.strip().strip("|").split("|")] for r in righe]
    testa, corpo = celle[0], celle[2:]

    def classe(i):
        return ' class="n"' if i > 0 else ""
    th = "".join(f"<th{classe(i)}>{_in_linea(c)}</th>" for i, c in enumerate(testa))
    tr = "".join("<tr>" + "".join(
        (f"<th>{_in_linea(c)}</th>" if i == 0 else f'<td class="n">{_in_linea(c)}</td>') for i, c in enumerate(r)) + "</tr>"
        for r in corpo)
    return f'<div class="tabella-wrap"><table class="tabella"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'


def markdown(testo):
    """Converte il Markdown semplice degli articoli in HTML."""
    blocchi = re.split(r"\n\s*\n", testo.strip().replace("\r\n", "\n"))
    out = []
    for b in blocchi:
        righe = [r.rstrip() for r in b.split("\n") if r.strip()]
        if not righe:
            continue
        primo = righe[0]
        if primo.startswith("### "):
            out.append(f"<h3>{_in_linea(primo[4:])}</h3>")
            resto = righe[1:]
        elif primo.startswith("## "):
            out.append(f"<h2>{_in_linea(primo[3:])}</h2>")
            resto = righe[1:]
        else:
            resto = righe
        if not resto:
            continue
        if all(r.lstrip().startswith(("- ", "* ")) for r in resto):
            out.append("<ul>" + "".join(f"<li>{_in_linea(r.lstrip()[2:])}</li>" for r in resto) + "</ul>")
        elif all(re.match(r"\s*\d+[.)] ", r) for r in resto):
            voci = [_in_linea(re.sub(r"^\s*\d+[.)] ", "", r)) for r in resto]
            out.append("<ol>" + "".join(f"<li>{v}</li>" for v in voci) + "</ol>")
        elif len(resto) > 2 and all(r.strip().startswith("|") for r in resto) and set(resto[1].replace("|", "").strip()) <= set("-: "):
            out.append(_tabella(resto))
        else:
            out.append(f"<p>{_in_linea(' '.join(r.strip() for r in resto))}</p>")
    return "\n".join(out)


def leggi(file):
    testo = file.read_text(encoding="utf-8").replace("\r\n", "\n")
    testa, _, corpo = testo.partition("\n---\n")
    a = {"file": file.name, "sintesi": []}
    campo = None
    for riga in testa.split("\n"):
        if not riga.strip():
            continue
        if riga.lstrip().startswith("- ") and campo == "sintesi":
            a["sintesi"].append(_in_linea(riga.lstrip()[2:].strip()))
            continue
        chiave, _, valore = riga.partition(":")
        campo = chiave.strip().lower()
        valore = valore.strip()
        if campo == "sintesi":
            if valore:
                a["sintesi"].append(_in_linea(valore))
        elif campo in ELENCHI:
            a[campo] = [v.strip() for v in valore.split(";") if v.strip()]
        else:
            a[campo] = valore
    for campo in ELENCHI:
        a.setdefault(campo, [])
    a["corpo"] = markdown(corpo)
    a["url"] = f"blog/{a['slug']}.html"
    a.setdefault("aggiornato", a["data"])
    return a


ARTICOLI = sorted((leggi(f) for f in CARTELLA.glob("*.md")) if CARTELLA.exists() else [],
                  key=lambda a: (a["data"], a["slug"]), reverse=True)
PER_SLUG = {a["slug"]: a for a in ARTICOLI}
