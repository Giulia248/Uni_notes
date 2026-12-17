# Uni notes

[English](#english) | [Italiano](#italiano)
[Notes webapp link 📝](https://giulia248.github.io/Uni_notes/)

## English

This repository holds the notes I take during university lessons, published online as a small website.

Each note is written as a PDF. A web page shows the title, a short description and the PDF itself. The home page lists the classes in three columns, one for each year of the degree, so I can find a class quickly.

### Folder structure

| Path            | Content                                                       |
| --------------- | ------------------------------------------------------------- |
| `index.html`    | Home page with the classes divided by year                    |
| `pages/`        | One page for each class or note, plus `note-template.html`    |
| `pdf/`          | The PDF files of the notes                                    |
| `css/`          | Styles: `style.css` for all pages, `notes.css` for note pages |
| `js/version.js` | The site version, shown at the bottom right of every page     |
| `img/`          | The site icon                                                 |
| `serve.py`      | Local preview server                                          |

### Run the site locally

`serve.py` serves the site on your computer, so you can check it without deploying. It also replaces the deployed address (`https://giulia248.github.io/Uni_notes/`) with the local one, so the links in the pages work locally.

To start the server, run this from the project folder:

```bash
python3 serve.py
```

Then open http://localhost:8000 in a browser. Refresh the page after you edit a file.

To stop the server, press `Ctrl+C` in the terminal where it is running.

If the port is already in use, an earlier server is still running. Stop it with:

```bash
pkill -f "python3 serve.py"
```

### Version

The version is the `APP_VERSION` constant in `js/version.js`. Change it there and it updates on every page.

### Github Pages info:

How to deploy my HTML website using GitHub Pages?
https://github.com/orgs/community/discussions/160361

## Italiano

Questo repository contiene gli appunti che prendo durante le lezioni universitarie, pubblicati online come un piccolo sito web.

Ogni appunto è scritto in PDF. Una pagina web mostra il titolo, una breve descrizione e il PDF stesso. La home page elenca i corsi in tre colonne, una per ogni anno del corso di laurea, così posso trovare un corso in fretta.

### Struttura delle cartelle

| Percorso        | Contenuto                                                                       |
| --------------- | ------------------------------------------------------------------------------- |
| `index.html`    | Home page con i corsi divisi per anno                                           |
| `pages/`        | Una pagina per ogni corso o appunto, più `note-template.html`                   |
| `pdf/`          | I file PDF degli appunti                                                        |
| `css/`          | Stili: `style.css` per tutte le pagine, `notes.css` per le pagine degli appunti |
| `js/version.js` | La versione del sito, mostrata in basso a destra in ogni pagina                 |
| `img/`          | L'icona del sito                                                                |
| `serve.py`      | Server locale per l'anteprima                                                   |

### Eseguire il sito in locale

`serve.py` serve il sito sul tuo computer, così puoi controllarlo senza pubblicarlo. Sostituisce anche l'indirizzo pubblicato (`https://giulia248.github.io/Uni_notes/`) con quello locale, così i link nelle pagine funzionano in locale.

Per avviare il server, esegui questo comando dalla cartella del progetto:

```bash
python3 serve.py
```

Poi apri http://localhost:8000 in un browser. Aggiorna la pagina dopo aver modificato un file.

Per fermare il server, premi `Ctrl+C` nel terminale in cui è in esecuzione.

Se la porta è già in uso, un server precedente è ancora attivo. Fermalo con:

```bash
pkill -f "python3 serve.py"
```

### Versione

La versione è la costante `APP_VERSION` in `js/version.js`. Cambiala lì e si aggiorna in ogni pagina.

### Informazioni su GitHub Pages:

Come pubblicare il mio sito web HTML utilizzando GitHub Pages?
https://github.com/orgs/community/discussions/160361
