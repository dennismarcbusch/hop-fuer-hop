/* Hop für Hop – zieht die Schreiblinien und verteilt die Lösungen auf Seiten.
   Jeder Block <div class="linien" style="--n:3"> bekommt n Zeilen als eigene
   Elemente mit Unterkante; ein wiederholter Farbverlauf zeigt im PDF eine
   zusätzliche Linie an der Oberkante.
   bauen.py legt alle Lösungsblöcke (h3 und .l) in #loesungs-vorrat. Dieses Skript
   füllt daraus Seite für Seite (L1, L2 …), bis eine Seite voll ist. Ist es fertig,
   steht window.heftFertig auf true; darauf wartet bauen.py. */
(function () {
  function linienZiehen() {
    for (const block of document.querySelectorAll(".linien")) {
      if (block.children.length) continue;
      const n = parseInt(getComputedStyle(block).getPropertyValue("--n"), 10) || 2;
      for (let i = 0; i < n; i++) block.appendChild(document.createElement("i"));
    }
  }
  linienZiehen();

  function neueSeite(n, fuss) {
    const s = document.createElement("section");
    s.className = "seite " + (n % 2 ? "rechts" : "links");
    s.dataset.nr = "L" + n;
    s.innerHTML =
      '<header class="kopf"><span class="wo"><b>Lösungen</b></span><span>Beilage zum Heraustrennen</span></header>' +
      '<div class="inhalt">' + (n === 1 ? '<h1>Lösungen<span class="cursor">_</span></h1>' : "") +
      '<div class="loesung"></div></div>' +
      '<footer class="fuss"><span class="nr">L' + n + "</span><span>" + fuss + "</span></footer>";
    return s;
  }

  function verteilen() {
    const vorrat = document.getElementById("loesungs-vorrat");
    if (!vorrat) { window.heftFertig = true; return; }
    const letzteFuss = [...document.querySelectorAll(".fuss span:last-child")].pop();
    const fuss = letzteFuss ? letzteFuss.innerHTML : "";
    const bloecke = [...vorrat.children];
    let n = 1;
    let seite = neueSeite(n, fuss);
    vorrat.before(seite);
    let ziel = seite.querySelector(".loesung");
    let inhalt = seite.querySelector(".inhalt");
    const voll = () => inhalt.scrollHeight > inhalt.clientHeight + 1;

    for (const b of bloecke) {
      ziel.appendChild(b);
      if (!voll()) continue;
      // passt nicht: Block (und eine Überschrift direkt davor) auf die nächste Seite
      const mit = [];
      const davor = b.previousElementSibling;
      if (davor && davor.tagName === "H3" && ziel.children.length > 2) mit.push(davor);
      mit.push(b);
      if (ziel.children.length === mit.length) continue; // Block allein zu groß: bleibt, Prüfung meldet es
      n += 1;
      const neu = neueSeite(n, fuss);
      seite.after(neu);
      seite = neu;
      ziel = seite.querySelector(".loesung");
      inhalt = seite.querySelector(".inhalt");
      mit.forEach((e) => ziel.appendChild(e));
    }
    vorrat.remove();
    window.heftFertig = true;
  }

  (document.fonts ? document.fonts.ready : Promise.resolve()).then(verteilen);
})();
