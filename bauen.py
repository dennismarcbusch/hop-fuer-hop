"""Baut das Arbeitsheft „Hop für Hop“ (ITS 10) als PDF und prüft, ob eine Seite überläuft.

Aufruf (Python mit Playwright und Chromium, für --png zusätzlich pdftoppm):
    python bauen.py [--png] [--ausgabe ORDNER]

--png legt je Seite ein Vorschaubild an (vorschau/seite-17.png, seite-L1.png …).
--ausgabe schreibt heft.html, PDF und Vorschau in einen anderen Ordner, z. B. damit
mehrere Leute gleichzeitig bauen können, ohne sich die Dateien zu überschreiben.

Quelle:
    rahmen.html          Kopf, gemeinsame SVG-Zeichen, Platz für die Seiten
    seiten/NN-*.html     Seiten ab Heftseite NN, je Thema eine Datei
    loesungen/NN-*.html  Lösungen zur gleichnamigen Datei in seiten/ (nur h3 und .l)

Der Bau setzt die Seiten zusammen, setzt links/rechts nach der Seitenzahl, füllt die
Fußzeilen und ersetzt {{STAND}} durch das Baudatum. Die Tabellen des Fachwortschatzes im
Anhang (<!-- FACHWORTSCHATZ 1 --> und … 2 -->) entstehen aus den Wortschatz-Kästen der
Themen, alphabetisch. heft.js verteilt die Lösungen auf die Seiten L1, L2 …
Ergebnis (gebaut, nicht einchecken):
    heft.html und Hop-fuer-Hop-ITS10-Entwurf.pdf, mit --png Vorschaubilder in vorschau/.
"""
import datetime
import pathlib
import re
import subprocess
import sys

from playwright.sync_api import sync_playwright

HIER = pathlib.Path(__file__).resolve().parent
AUSGABE = (
    pathlib.Path(sys.argv[sys.argv.index("--ausgabe") + 1]).resolve()
    if "--ausgabe" in sys.argv else HIER
)
HEFT = AUSGABE / "heft.html"
ZIEL = AUSGABE / "Hop-fuer-Hop-ITS10-Entwurf.pdf"
SEITEN_SOLL = 72
STAND = datetime.date.today().strftime("%d.%m.%Y")
FUSS = f"Hop für Hop · IT-Systeme 10 · Lernfeld 3 · Entwurf vom {STAND}"

PRUEFUNG = """
() => [...document.querySelectorAll('.seite')].map((s, i) => {
  const inhalt = s.querySelector('.inhalt') || s;
  const ueber = inhalt.scrollHeight - inhalt.clientHeight;
  const breit = [...s.querySelectorAll('*')].some(e => e.scrollWidth > e.clientWidth + 2
      && getComputedStyle(e).overflowX !== 'visible');
  return {seite: i + 1, nr: s.dataset.nr || '', ueber, breit};
})
"""

SEKTION = re.compile(r'<section class="seite([^"]*)" data-nr="([^"]+)">(.*?)</section>', re.S)
WORTSCHATZ_KASTEN = re.compile(r'<div class="wortschatz">.*?<table>(.*?)</table>', re.S)
WORTSCHATZ_ZEILE = re.compile(r"<tr><td>(.*?)</td><td>(.*?)</td></tr>", re.S)
THEMA_IM_KOPF = re.compile(r'<span class="wo"><b>([^<]+)</b>')
WORTSCHATZ_PLATZ = re.compile(r"<!-- FACHWORTSCHATZ (\d) -->")
WORTSCHATZ_ANTEIL_SEITE_1 = 0.72  # Rest auf Seite 70, dort stehen noch „Meine eigenen Funde“ und eine Aufgabe; läuft Seite 69 über, kleiner wählen


def sortierschluessel(wort: str) -> str:
    wort = re.sub(r"<[^>]+>", "", wort).lower()
    for alt, neu in (("ä", "a"), ("ö", "o"), ("ü", "u"), ("ß", "ss")):
        wort = wort.replace(alt, neu)
    return wort


def fachwortschatz(seiten: str) -> str:
    """Setzt die Tabellen im Anhang aus den Fachwortschatz-Kästen aller Themen zusammen."""
    eintraege = {}
    for m in SEKTION.finditer(seiten):
        thema = THEMA_IM_KOPF.search(m.group(3))
        thema = thema.group(1) if thema else ""
        for kasten in WORTSCHATZ_KASTEN.finditer(m.group(3)):
            for de, en in WORTSCHATZ_ZEILE.findall(kasten.group(1)):
                eintraege.setdefault(sortierschluessel(de), (de.strip(), en.strip(), thema))
    liste = [eintraege[k] for k in sorted(eintraege)]
    grenze = round(len(liste) * WORTSCHATZ_ANTEIL_SEITE_1)
    teile = {"1": liste[:grenze], "2": liste[grenze:]}

    def tabelle(teil: list) -> str:
        haelfte = (len(teil) + 1) // 2
        links, rechts = teil[:haelfte], teil[haelfte:]
        zeilen = []
        for i, (de, en, th) in enumerate(links):
            zelle = f'<td>{de}</td><td class="geg">{en}</td><td class="mitte geg">{th}</td>'
            if i < len(rechts):
                de2, en2, th2 = rechts[i]
                zelle += f'<td>{de2}</td><td class="geg">{en2}</td><td class="mitte geg">{th2}</td>'
            else:
                zelle += "<td></td><td></td><td></td>"
            zeilen.append(f"<tr>{zelle}</tr>")
        kopf = ('<tr><th>Deutsch</th><th>Englisch</th><th class="mitte" style="width:12mm">Thema</th>'
                '<th>Deutsch</th><th>Englisch</th><th class="mitte" style="width:12mm">Thema</th></tr>')
        return f'<table class="ausfuellen fachwortschatz">{kopf}{"".join(zeilen)}</table>'

    return WORTSCHATZ_PLATZ.sub(lambda m: tabelle(teile[m.group(1)]), seiten)


def seite_setzen(m: re.Match, fehler: list, nummern: list) -> str:
    klassen = [k for k in m.group(1).split() if k not in ("links", "rechts")]
    nr, rumpf = m.group(2), m.group(3)
    if nr.isdigit():
        nummern.append(int(nr))
        klassen.insert(0, "rechts" if int(nr) % 2 else "links")
    if "umschlag" not in klassen:
        fuss = f'<footer class="fuss"><span class="nr">{nr}</span><span>{FUSS}</span></footer>'
        rumpf, anzahl = re.subn(r'<footer class="fuss">.*?</footer>', fuss, rumpf, flags=re.S)
        if anzahl != 1:
            fehler.append(f"Heftseite {nr}: {anzahl} Fußzeilen statt einer")
    return f'<section class="{" ".join(["seite", *klassen])}" data-nr="{nr}">{rumpf}</section>'


def zusammensetzen() -> list:
    fehler, nummern = [], []
    seiten = "\n\n".join(f.read_text() for f in sorted((HIER / "seiten").glob("*.html")))
    seiten = fachwortschatz(seiten)
    seiten = SEKTION.sub(lambda m: seite_setzen(m, fehler, nummern), seiten)
    loesungen = "\n\n".join(f.read_text() for f in sorted((HIER / "loesungen").glob("*.html")))
    rahmen = (HIER / "rahmen.html").read_text()
    html = rahmen.replace(
        "<!-- SEITEN -->",
        seiten + '\n\n<div id="loesungs-vorrat" hidden>\n' + loesungen + "\n</div>",
    ).replace("{{STAND}}", STAND)
    if AUSGABE != HIER:
        # CSS, Schriften, Bilder und heft.js bleiben im Heftordner
        html = html.replace("<head>", f'<head>\n<base href="{HIER.as_uri()}/">', 1)
    AUSGABE.mkdir(parents=True, exist_ok=True)
    HEFT.write_text(html)

    if nummern != sorted(nummern) or len(set(nummern)) != len(nummern):
        fehler.append(f"Seitenzahlen doppelt oder in falscher Reihenfolge: {nummern}")
    fehlend = sorted(set(range(1, SEITEN_SOLL + 1)) - set(nummern))
    if fehlend:
        print(f"Hinweis: {len(fehlend)} Heftseiten fehlen noch: {fehlend}")
    return fehler


def main() -> int:
    fehler = zusammensetzen()
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(HEFT.as_uri())
        page.wait_for_function("window.heftFertig === true", timeout=20000)
        page.wait_for_timeout(200)
        ergebnis = page.evaluate(PRUEFUNG)
        page.pdf(path=str(ZIEL), format="A4", print_background=True, prefer_css_page_size=True)
        browser.close()
    for r in ergebnis:
        if r["ueber"] > 1:
            fehler.append(f"Seite {r['seite']} (Heftseite {r['nr']}): Inhalt läuft um {r['ueber']} px über")
    loesungsseiten = sum(1 for r in ergebnis if r["nr"].startswith("L"))
    for f in fehler:
        print(f)
    print(f"{len(ergebnis)} Seiten, davon {loesungsseiten} Lösungsseiten")
    print(f"PDF: {ZIEL}")
    if "--png" in sys.argv:
        vorschau = AUSGABE / "vorschau"
        vorschau.mkdir(exist_ok=True)
        for alt in vorschau.glob("*.png"):
            alt.unlink()
        subprocess.run(["pdftoppm", "-r", "70", "-png", str(ZIEL), str(vorschau / "s")], check=True)
        # pdftoppm zählt 1, 2, 3 …; umbenennen nach der Heftseite
        bilder = sorted(vorschau.glob("s-*.png"), key=lambda b: int(b.stem.split("-")[1]))
        for bild, r in zip(bilder, ergebnis):
            bild.rename(vorschau / f"seite-{r['nr']}.png")
        print(f"Vorschau: {vorschau} (seite-NR.png)")
    return 1 if fehler else 0


if __name__ == "__main__":
    sys.exit(main())
