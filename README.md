# Hop für Hop

Ein freies Arbeitsheft zum Hineinschreiben für **IT-Systeme, Jahrgangsstufe 10**, Lernfeld 3 „Clients in Netzwerke einbinden“, im ersten Ausbildungsjahr der IT-Berufe an der Berufsschule.

Stand 17.12.2026 · **Entwurf**, geschrieben von Claude, fachlich noch nicht von einer Lehrkraft geprüft. Der Entwurf ist vollständig: 72 Seiten mit Lösungen. Jetzt teilen die Kolleginnen und Kollegen das Heft zur Durchsicht unter sich auf (siehe [Durchsicht](#durchsicht)).

## Idee

Das Lernbuffet (SeGeL-Baustein „Guide mit Alternativen“) bekommt neben Infoseite, Lernpaket, Input und Fremdquellen ein klassisches **Arbeitsheft**, wie es am Gymnasium in Englisch, Mathematik oder Latein verwendet wird: ein gedrucktes A4-Heft zum Hineinschreiben, parallel zu den Themen, mit Aufgaben in Stufen, Selbsttests und Lösungen.

- **Für wen:** Lernende, die lieber mit Stift üben, und für Phasen ohne Gerät.
- **Was es nicht ist:** kein Lehrbuch. Die Erklärung steht auf der Infoseite; das Heft hat je Thema nur einen kurzen Merkkasten „Auf einen Blick“.
- **Ort im SeGeL-Ablauf:** eine Wahl im Lernbuffet, vor Selbstüberprüfung und Kompetenznachweis. Nachweise bleiben in ByCS.

## Titel

Ein Hop ist die Teilstrecke, die ein Datenpaket bis zum nächsten Router zurücklegt. Das Heft führt ebenso Station für Station durch das Lernfeld bis zur Übergabe des Büros. Der Titel gehört zur IT (anders als etwa „Logbuch“, das in jedes Fach passt) und klingt wie „Schritt für Schritt“, man versteht ihn also auch ohne den Fachbegriff. Auf dem Umschlag steht darüber „Arbeitsheft · Jahrgangsstufe 10“. Entschieden am 16.12.2026. Ob es schon Hefte oder Bücher mit diesem Namen gibt, ist nicht geprüft.

## Bauen

Voraussetzungen: Python 3 mit [Playwright](https://playwright.dev/python/) und Chromium (`pip install playwright` und `playwright install chromium`), für Vorschaubilder `pdftoppm` (Paket poppler-utils).

```bash
python bauen.py --png
```

Ergebnis: `heft.html`, `Hop-fuer-Hop-ITS10-Entwurf.pdf` und mit `--png` Vorschaubilder je Seite in `vorschau/` (`seite-17.png`, `seite-L1.png` …). Alles davon ist gebaut und wird nicht eingecheckt. Mit `--ausgabe ORDNER` landet es in einem anderen Ordner. Das Skript meldet jede Seite, deren Inhalt nicht auf das Blatt passt, und endet dann mit Fehlercode 1.

Was der Bau selbst erledigt, damit niemand es von Hand pflegen muss:

- links/rechts und die Fußzeile jeder Seite, mit dem Baudatum als Stand (`{{STAND}}` im Text wird ebenfalls ersetzt),
- die Schreiblinien: `heft.js` zieht in jedem Block `<div class="linien" style="--n:3">` so viele Zeilen, wie `--n` angibt,
- die Lösungsseiten: `heft.js` füllt Seite für Seite mit den Blöcken aus `loesungen/`,
- den Fachwortschatz im Anhang (Seite 69–70): alphabetisch aus den Wortschatz-Kästen aller Themen; wie viel davon auf Seite 69 steht, legt `WORTSCHATZ_ANTEIL_SEITE_1` in `bauen.py` fest,
- Hinweise auf fehlende Heftseiten (Soll: 1–72) und Fehler bei Seitenzahlen.

## Dateien

| Datei | Inhalt |
| --- | --- |
| `seiten/NN-name.html` | die Heftseiten ab Seite NN, eine Datei je Thema oder Etappenseite; jede Seite ist ein festes A4-Blatt (`<section class="seite" data-nr="NN">`) |
| `loesungen/NN-name.html` | die Lösungen zur gleichnamigen Seitendatei (nur Überschrift und Lösungsblöcke) |
| `rahmen.html` | Kopf des Dokuments und gemeinsame Zeichen für Grafiken (PC, Switch, Router, Server, Access Point, Internet, Drucker) |
| `heft.css` | Druck-Layout im Design Bitflip |
| `heft.js` | zieht die Schreiblinien und verteilt die Lösungen beim Bauen auf die Seiten L1, L2 … |
| `bauen.py` | setzt das Heft zusammen, baut das PDF und meldet Seiten, deren Inhalt überläuft |
| `bilder/` | Würfel und Inselszene im Design Bitflip |
| `schrift/` | Inter und JetBrains Mono (SIL Open Font License, Lizenztexte liegen bei) |

## Aufbau des Heftes

72 Seiten plus Umschlag (durch 4 teilbar, für Rückstichheftung), Lösungen als Beilage zum Heraustrennen.

| Teil | Seiten |
| --- | --- |
| Vorspann: So arbeitest Du mit diesem Heft, Inhalt, Lernlandkarte, Situation | 1–4 |
| Etappe 1: Planen und verkabeln (Netzwerkkomponenten, Übertragungsmedien, Strukturierte Verkabelung, Netzwerktopologien, Netzwerkdimensionen) | 5–21 |
| Etappe 2: Geräte verbinden (Schichtenmodelle, Ethernet, Switching, ARP, WLAN) | 22–37 |
| Etappe 3: Adressen vergeben (IPv4-Adressen, Netzkennzahlen, DHCP) | 38–49 |
| Etappe 4: Netze trennen und anbinden (Subnetze, Statisches Routing, NAT, TCP und UDP) | 50–64 |
| Quer und Kür: Linux-Grundlagen, IPv6-Basics | 65–68 |
| Anhang: Fachwortschatz, Spickzettel, Notizen | 69–72 |
| Lösungen | L1 … |

Die Situation: Die LIFestyle Architekten GmbH zieht in neue Büroräume mit 15 Arbeitsplätzen, Besprechungsraum, Technikraum und Empfang. Die Klasse plant und baut das Netz über vier Etappen im Übungsbüro im Schulhaus nach. Etappen und Themen folgen dem Vorschlag „Etappen für Lernfeld 3“ aus dem Konzept von SailorSloth.

**Jedes Thema** (2 bis 4 Seiten) hat dieselbe Folge:

1. Kopf mit Lernbuffet-Kasten (Stationen des Themas, Platz für einen QR-Code zur Themenseite)
2. Auf einen Blick
3. Aufgaben in drei Stufen: Basis (für den Kompetenznachweis), Standard (wie im Leistungsnachweis), Kür
4. Am Büro: das Thema an der Situation der LIFestyle Architekten
5. Wie in der Prüfung: eigene Aufgabe im Stil der Abschlussprüfung Teil 1, in Sie-Form und mit Punkten; keine Originalaufgaben
6. Fachwortschatz Deutsch–Englisch
7. Das kann ich: die Kompetenzen des Themas mit Aufgabennummern

**Jede Etappe** hat eine Startseite mit Startcheck, eine Seite „Auftrag am Büro“ als Formular für das Handlungsprodukt (Abgabe als Foto in ByCS) und zwei Seiten „Teste Dich“ mit Selbsteinschätzung und Fehlerprotokoll.

## Bezug zu SailorSloth

- Das Heft gehört zum Lernbuffet der Plattform SailorSloth (fachinformatiker.schule). Im Lernbuffet könnte ein Stationstyp `arbeitsheft` mit Seitenangabe auf das Heft verweisen („Hop für Hop, S. 39–41“).
- Die Kompetenzen bei IPv4-Adressen stammen aus `lernfelder/lf3/ipv4-adressen/thema.mdoc` im Repo fachinformatiker.schule; für die übrigen Themen sind sie ein Vorschlag.
- Die QR-Codes kommen, sobald die Adressen der Themenseiten feststehen.

## Gestaltung

- Bitflip: Weiß, Tinte, Amber als einzige Akzentfarbe, JetBrains Mono für Titel und Labels, Inter für Text.
- Schwarzweißdruck an Seite 39 geprüft: lesbar. Die gefüllten Stufen-Kästchen nutzen deshalb das dunklere Amber.
- Schreiblinien 7 mm, Kästchen 5 mm.

## Durchsicht

Zur Durchsicht wird das Heft in fünf Teile aufgeteilt. Jeder Teil hat eigene Dateien, so kommen sich Änderungen nicht in die Quere.

| Teil | Seiten | Dateien in `seiten/` und `loesungen/` |
| --- | --- | --- |
| Vorspann und Etappe 1 | 1–21 | `00` bis `20` |
| Etappe 2 | 22–37 | `22` bis `36` |
| Etappe 3 | 38–49 | `38` bis `48` |
| Etappe 4 | 50–64 | `50` bis `63` |
| Quer und Kür, Anhang | 65–72 | `65` bis `72` |

Worauf achten:

- **Fachlich:** Stimmen Werte, Normen, Befehle und Ausgaben?
- **Niveau:** Passt die Aufgabe zur Jahrgangsstufe 10 und zu ihrer Stufe (Basis, Standard, Kür)?
- **Platz:** Reichen Lücken, Linien und Kästchen zum Hineinschreiben?
- **Lösungen:** Stimmen sie, und passt die Nummer zur Aufgabe?
- **Situation:** Passen Zahlen und Namen zur LIFestyle Architekten GmbH und zum Übungsbüro?

Rückmeldung als Liste mit Seite und Aufgabe („S. 27, A3: …“) oder direkt als Änderung in der Datei. Nach einer Änderung `python bauen.py` laufen lassen: Das Skript meldet jede Seite, die überläuft.

### Bitte besonders prüfen

Annahmen und Vereinfachungen, die beim Schreiben getroffen wurden:

**Etappe 1**

- **OM4:** Das Heft nennt für 10 Gbit/s über OM4 400 m, wie die Norm für 10GBASE-SR (IEEE 802.3). Die Inputs und das Lernpaket „ping-medien“ im Repo fachinformatiker.schule nennen 550 m; das ist eine erweiterte Angabe mancher Hersteller.
- **Längen:** vereinfacht auf Permanent Link höchstens 90 m, Channel höchstens 100 m, Patch- und Anschlusskabel zusammen höchstens 10 m.
- **Atelier:** im Heft ein späterer Ausbau (S. 10, 14, 18); die Inputs nennen „Haupthaus/Atelier“ von Anfang an.
- **Erfundene Werte:** Switch-Datenblatt auf S. 8 (Preise, Leistung), Strompreis 0,30 €/kWh, Maßstab im Grundriss auf S. 19 (entferntester Platz etwa 20 m vom Rack).
- **Kabeltester** (S. 13, A5 und S. 19, Schritt 4): hängt davon ab, was im Übungsbüro vorhanden ist.
- **Netzwerkdimensionen:** Im Repo gibt es dazu keine Quelle; die Reichweiten stehen als Richtwerte ohne feste Grenzen.

**Etappe 2**

- **Auftrag ohne Router:** Im Auftrag (S. 35) bleibt der Router bis Etappe 3 vom Switch getrennt; die Clients nehmen sich eine APIPA-Adresse (169.254.0.0/16), wenn die Lehrkraft keine Adressen vorgibt. Die Windows-Firewall blockiert ping oft; ARP ist im Mitschnitt trotzdem zu sehen.
- **Beispieladressen:** Server 192.168.10.10, Drucker 192.168.10.30, Clients .23 und .42, Angreifer .66, Webserver im Internet 203.0.113.80 (Dokumentationsbereich). MAC-Adressen sind erfunden.
- **Wireshark-Zeile „Frame“:** im Heft Schicht 1 zugeordnet; die Lösung erklärt, dass es Angaben von Wireshark selbst sind.
- **Vereinfachungen:** ARP zwischen Schicht 2 und 3, ICMP Schicht 3, HTTPS Schicht 7; „T oder TX steht für Twisted Pair, S und L für Glasfaser“; zwei Kanäle bei 2,4 GHz überschneiden sich, wenn sie weniger als 20 MHz auseinanderliegen.
- **WLAN:** Datenraten sind theoretische Höchstwerte brutto. Beim Gastnetz ist von der „Gastnetz-Funktion des Access Points“ die Rede, VLANs kommen nicht vor.
- **Erfundenes Switch-Datenblatt** in 2.3, A5 (PoE+ auf Port 1–8, 130 W, idle 9 W, max. 21 W).
- Den genauen Inhalt des Leistungsnachweises „Schichtenmodelle“ in ByCS kennt das Heft nicht.

**Etappe 4**

- **Teilnetze im Büro:** 192.168.10.0/24 wird in vier gleich große /26 geteilt (gleich große Teilnetze sind in Klasse 10 leichter zu rechnen als VLSM):

  | Teilnetz | Netz | Router | feste Adressen |
  | --- | --- | --- | --- |
  | Arbeitsplätze (mit zwei Dosen im Besprechungsraum) | 192.168.10.0/26 | .1 | – |
  | Server und Drucker | 192.168.10.64/26 | .65 | Server .66, Drucker .67 |
  | Gäste-WLAN (Access Point direkt am Router) | 192.168.10.128/26 | .129 | – |
  | Reserve, nicht angeschlossen | 192.168.10.192/26 | – | – |

  In Etappe 2 und 3 liegt alles noch in einem /24, dort hat der Server .10 und der Drucker .30. Ohne VLANs braucht das Servernetz einen zweiten kleinen Switch (im Auftrag mit 5 W angesetzt).
- **Gäste nur ins Internet:** Dafür nennt das Heft ausdrücklich eine Filterregel, weil Routing allein alle Teilnetze verbindet.
- **WAN:** Standardroute zum „Router des Providers“ ohne Next-Hop-Adresse, NAT an der WAN-Schnittstelle 84.150.23.7. In den NAT-Beispielen vergibt der Router außen Ports ab 61001, statt den Port zu behalten.
- **Zählweise:** Teilnetze 2ⁿ, nicht 2ⁿ − 2. Schnittstellen heißen G0/x wie in Packet Tracer.
- **Windows-Ausgaben auf Deutsch** (`route print`, `tracert`, `netstat`): bitte an einem deutschen Windows abgleichen.
- **Teste Dich, T4b:** 3 Hops bei `tracert`; das setzt voraus, dass der zweite Router mit der Adresse seiner Eingangsschnittstelle antwortet.
- Dass HTTPS mit HTTP/3, RDP und DNS auch das jeweils andere Transportprotokoll nutzen, steht nur in den Lösungen.

**Quer und Kür**

- **Linux:** Ausgaben auf Englisch; Rechnernamen `srv-plaene` (Server unter Linux) und `pi-technik` (Raspberry Pi im Technikraum) sind angenommen. Unter Ubuntu steht in `/etc/resolv.conf` `127.0.0.53` (systemd-resolved), das sagt nur die Lösung. `traceroute` muss unter Debian und Ubuntu oft erst installiert werden.
- **IPv6:** Das Heft sagt, dass PCs in Packet Tracer ihre SLAAC-Adresse nach EUI-64 bilden; bitte in der aktuellen Version nachsehen. Alle Beispiele stammen aus `2001:db8::/32`.
- **Lehrplan:** Der GUI-Teil von „Betriebssystem-CLI und -GUI“ fehlt.

**Im ganzen Heft**

- Tausender sind mit normalem Leerzeichen getrennt („1 048 574“).
- QR-Codes und Videotitel im Lernbuffet-Kasten sind noch leer.
- Die Simulationsaufgaben setzen Packet-Tracer-Dateien im Lernbuffet voraus; die gibt es noch nicht.
- Auf einigen Themenseiten fehlt aus Platzgründen die Leiste „Weiter“ (4.3, 4.4, Q.1, Q.2).

## Offene Fragen

1. **Lösungen:** als Beilage zum Heraustrennen (Entwurf), als eigenes Lösungsheft oder nur digital in ByCS?
2. **Stufen:** Das Heft hat drei Stufen, SailorSloth kennt zwei (`basis`, `kuer`). Drei Stufen im Heft beibehalten?
3. **Druck und Verteilung:** in der Schule gedruckt und am Schuljahresbeginn ausgeteilt, oder als PDF zum Ausdrucken einzelner Seiten? Farbe oder Schwarzweiß?
4. **Quelle:** Nach Freigabe des Musters die Aufgaben je Thema als Markdoc-Datei neben `thema.mdoc` führen und das Heft daraus bauen, damit Kompetenzen und Lernbuffet aus einer Quelle kommen? Der Entwurf ist von Hand gesetzt.
5. **Situation:** Text der E-Mail und Grundriss mit dem ITS10-Kurs in ByCS abgleichen.
6. **Fachliche Prüfung:** Aufgaben und Lösungen sind von Claude und nicht von einer Lehrkraft geprüft.

## Lizenz

Hop für Hop steht unter der Lizenz
[Creative Commons Namensnennung – Weitergabe unter gleichen Bedingungen 4.0 International (CC BY-SA 4.0)](https://creativecommons.org/licenses/by-sa/4.0/deed.de).
Das gilt für alles in diesem Repository: Heftseiten, Lösungen, Grafiken, Bilder und Code. Ausgenommen sind die Schriften in `schrift/` (Inter und JetBrains Mono); sie stehen unter der SIL Open Font License 1.1, die Lizenztexte liegen dort.
Der vollständige Lizenztext steht in [`LICENSE`](LICENSE).

Du darfst das Heft nutzen, drucken, verändern und weitergeben, auch kommerziell. Bedingung: Du nennst den Urheber und gibst Deine Fassung unter derselben Lizenz weiter.

Namensnennung: „Hop für Hop“ von Dennis Busch, <https://github.com/dennismarcbusch/hop-fuer-hop>, CC BY-SA 4.0.
