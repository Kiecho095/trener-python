// app.js — ekrany i przebieg ćwiczenia.
// Kolejność: tematy → (ściągawka przy pierwszym wejściu) → ćwiczenia → koniec tematu.

const $ = (id) => document.getElementById(id);

const stan = {
  cwiczenia: [],      // wszystkie ćwiczenia z exercises.json
  lekcje: null,       // { tematy: [...], slowniczek: {...} }
  magazyn: new Magazyn(),
  runner: null,
  temat: null,        // id bieżącego tematu
  lista: [],          // ćwiczenia bieżącego tematu
  indeks: 0,          // które ćwiczenie z listy
  sesja: null,        // dane bieżącego podejścia (podpowiedzi, czas, próby…)
};

// ---------- Pomocnicze ----------

// Zabezpiecza tekst przed wstawieniem jako HTML.
function esc(tekst) {
  return String(tekst).replace(/[&<>"']/g, (z) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[z]));
}

// Zamienia [[klucz|etykieta]] na klikalne pojęcia ze słowniczka.
function zPojeciami(tekst) {
  return esc(tekst).replace(/\[\[([^\]|]+)(?:\|([^\]]+))?\]\]/g,
    (_, klucz, etykieta) => `<button class="pojecie" data-pojecie="${klucz}">${etykieta || klucz}</button>`);
}

function pokazEkran(nazwa) {
  document.querySelectorAll(".ekran").forEach((e) => (e.hidden = e.id !== "ekran-" + nazwa));
  window.scrollTo(0, 0);
}

function nazwaTematu(id) {
  const t = stan.lekcje.tematy.find((t) => t.id === id);
  return t ? t.nazwa : id;
}

// ---------- Start ----------

async function start() {
  const [cw, lek] = await Promise.all([
    fetch("data/exercises.json").then((r) => r.json()),
    fetch("data/lessons.json").then((r) => r.json()),
  ]);
  stan.cwiczenia = cw;
  stan.lekcje = lek;

  // Python ładuje się w tle od razu — zanim użytkownik dojdzie do „Sprawdź".
  stan.runner = new Runner("worker.js");
  stan.runner.gotowy.then(
    () => { $("status-pythona").textContent = "Python gotowy"; $("status-pythona").classList.add("gotowy"); },
    () => { $("status-pythona").textContent = "Brak Pythona — sprawdź internet"; }
  );

  podepnijZdarzenia();
  pokazTematy();

  if ("serviceWorker" in navigator) navigator.serviceWorker.register("sw.js").catch(() => {});
}

function podepnijZdarzenia() {
  document.querySelectorAll("[data-idz]").forEach((b) =>
    b.addEventListener("click", () => (b.dataset.idz === "statystyki" ? pokazStatystyki() : pokazTematy())));

  // Kliknięcie w pojęcie gdziekolwiek na stronie otwiera słowniczek.
  document.body.addEventListener("click", (e) => {
    const p = e.target.closest(".pojecie");
    if (p) pokazPojecie(p.dataset.pojecie);
  });
  $("panel-zamknij").addEventListener("click", () => ($("panel").hidden = true));
  $("panel").addEventListener("click", (e) => { if (e.target.id === "panel") $("panel").hidden = true; });

  $("cw-podpowiedz").addEventListener("click", pokazPodpowiedz);
  $("cw-sciagawka").addEventListener("click", () => pokazSciagawke(stan.temat, true));
  $("cw-czy-blad").addEventListener("change", przelaczBlad);
  $("cw-sprawdz").addEventListener("click", sprawdz);
  $("koniec-nastepny").addEventListener("click", nastepnyTemat);

  $("stat-eksport").addEventListener("click", eksportuj);
  $("stat-import").addEventListener("change", importuj);
  $("stat-wyczysc").addEventListener("click", () => {
    if (confirm("Na pewno usunąć cały postęp? Tego nie da się cofnąć.")) { stan.magazyn.wyczysc(); pokazStatystyki(); }
  });

  // Lista rodzajów błędów do wyboru.
  $("cw-rodzaj-bledu").innerHTML = RODZAJE_BLEDOW.map((r) => `<option value="${r.typ}">${r.typ} — ${esc(r.opis)}</option>`).join("");
}

function pokazPojecie(klucz) {
  const opis = stan.lekcje.slowniczek[klucz];
  if (!opis) return;
  $("panel-tytul").textContent = klucz;
  $("panel-opis").textContent = opis;
  $("panel").hidden = false;
}

// ---------- Tematy ----------

function cwiczeniaTematu(id) {
  return stan.cwiczenia.filter((c) => c.temat === id).sort((a, b) => a.poziom - b.poziom);
}

function pokazTematy() {
  const ostatnie = stan.magazyn.ostatnieWyniki();
  $("lista-tematow").innerHTML = stan.lekcje.tematy.map((t) => {
    const lista = cwiczeniaTematu(t.id);
    const dobre = lista.filter((c) => ostatnie[c.id] && ostatnie[c.id].poprawnie).length;
    const proc = lista.length ? Math.round((dobre / lista.length) * 100) : 0;
    return `<button class="temat" data-temat="${t.id}">
      <div class="temat-nazwa">${esc(t.nazwa)}</div>
      <div class="temat-info">${lista.length} ćwiczenia · poprawnie ${dobre}/${lista.length}</div>
      <div class="pasek-postepu"><div style="width:${proc}%"></div></div>
    </button>`;
  }).join("");
  document.querySelectorAll(".temat").forEach((b) => b.addEventListener("click", () => wejdzWTemat(b.dataset.temat)));
  pokazEkran("tematy");
}

function wejdzWTemat(id) {
  stan.temat = id;
  stan.lista = cwiczeniaTematu(id);
  // Zaczynamy od pierwszego ćwiczenia, którego jeszcze nie zrobiono poprawnie.
  const ostatnie = stan.magazyn.ostatnieWyniki();
  const pierwszeNiezrobione = stan.lista.findIndex((c) => !(ostatnie[c.id] && ostatnie[c.id].poprawnie));
  stan.indeks = pierwszeNiezrobione === -1 ? 0 : pierwszeNiezrobione;

  if (!stan.magazyn.widzialSciagawke(id)) pokazSciagawke(id, false);
  else pokazCwiczenie();
}

// zCwiczenia = true: otwarta przyciskiem w trakcie ćwiczenia, więc „Wróć do ćwiczenia" bez resetu.
function pokazSciagawke(id, zCwiczenia) {
  const t = stan.lekcje.tematy.find((t) => t.id === id);
  $("sciagawka-tytul").textContent = t.nazwa;
  $("sciagawka-punkty").innerHTML = t.punkty.map((p) => `<li>${zPojeciami(p)}</li>`).join("");
  $("sciagawka-przyklad").textContent = t.przyklad;
  $("sciagawka-wynik").textContent = t.wynik;
  stan.magazyn.oznaczSciagawke(id);
  const przycisk = $("sciagawka-dalej");
  przycisk.textContent = zCwiczenia ? "Wróć do ćwiczenia" : "Zaczynamy";
  przycisk.onclick = zCwiczenia ? () => pokazEkran("cwiczenie") : () => pokazCwiczenie();
  pokazEkran("sciagawka");
}

// ---------- Ćwiczenie ----------

function pokazCwiczenie() {
  const c = stan.lista[stan.indeks];
  stan.sesja = { cw: c, start: Date.now(), podpowiedzi: 0, linie: new Set(), proba: 1, zakonczone: false, wynikKodu: null };

  $("cw-licznik").textContent = `${nazwaTematu(c.temat)} · ${stan.indeks + 1} z ${stan.lista.length}`;
  $("cw-poziom").textContent = "●".repeat(c.poziom) + "○".repeat(3 - c.poziom);
  $("cw-tytul").textContent = c.tytul;

  // Kod: każda linia to przycisk — dotknięcie pokazuje opis linii.
  $("cw-kod").innerHTML = c.kod.split("\n").map((linia, i) =>
    `<button class="linia" data-nr="${i + 1}" role="listitem">
       <span class="linia-nr">${i + 1}</span><span class="linia-tekst">${esc(linia) || " "}</span>
     </button>`).join("");
  $("cw-kod").querySelectorAll(".linia").forEach((b) => b.addEventListener("click", () => objasnijLinie(b.dataset.nr)));

  $("cw-objasnienie").hidden = true;
  $("cw-podpowiedzi").innerHTML = "";
  $("cw-podpowiedz").hidden = false;
  $("cw-podpowiedz").textContent = "💡 Podpowiedź 1";
  $("cw-odpowiedz").value = "";
  $("cw-czy-blad").checked = false;
  przelaczBlad();
  $("cw-odpowiedz-blok").hidden = false;
  $("cw-sprawdz").disabled = false;
  $("cw-sprawdz").textContent = "Sprawdź";
  $("cw-wynik").hidden = true;
  $("cw-wynik").innerHTML = "";

  // Prawdziwy wynik liczymy od razu w tle, żeby „Sprawdź" działało natychmiast.
  stan.sesja.obietnicaWyniku = stan.runner.uruchom(c.kod);

  pokazEkran("cwiczenie");
}

function objasnijLinie(nr) {
  const c = stan.sesja.cw;
  stan.sesja.linie.add(nr);
  $("cw-kod").querySelectorAll(".linia").forEach((b) => b.classList.toggle("aktywna", b.dataset.nr === nr));
  $("cw-objasnienie").innerHTML = `<b>Linia ${nr}:</b> ${zPojeciami(c.linie[nr])}`;
  $("cw-objasnienie").hidden = false;
}

function pokazPodpowiedz() {
  const s = stan.sesja;
  if (s.podpowiedzi >= s.cw.podpowiedzi.length) return;
  const tekst = s.cw.podpowiedzi[s.podpowiedzi];
  s.podpowiedzi++;
  $("cw-podpowiedzi").insertAdjacentHTML("beforeend", `<div class="podpowiedz">💡 ${zPojeciami(tekst)}</div>`);
  if (s.podpowiedzi < s.cw.podpowiedzi.length) $("cw-podpowiedz").textContent = `💡 Podpowiedź ${s.podpowiedzi + 1}`;
  else $("cw-podpowiedz").hidden = true;
}

function przelaczBlad() {
  const blad = $("cw-czy-blad").checked;
  $("cw-rodzaj-bledu").hidden = !blad;
  $("cw-odpowiedz-etykieta").textContent = blad
    ? "Co zdąży się wypisać PRZED błędem (może być puste)"
    : "Twoja odpowiedź (każda linia wyniku w osobnej linii)";
}

async function sprawdz() {
  const s = stan.sesja;
  const przycisk = $("cw-sprawdz");
  przycisk.disabled = true;
  przycisk.textContent = "Uruchamiam kod…";

  s.wynikKodu = await s.obietnicaWyniku;
  const odpowiedz = { tekst: $("cw-odpowiedz").value, blad: $("cw-czy-blad").checked ? $("cw-rodzaj-bledu").value : null };
  const ocena = porownaj(odpowiedz, s.wynikKodu);

  if (ocena.poprawnie) return zakoncz(true, ocena);
  if (s.proba === 1) return drugaSzansa();
  return zakoncz(false, ocena);
}

// Pierwsza błędna odpowiedź: bez zdradzania rozwiązania, zachęta do drugiej próby.
function drugaSzansa() {
  stan.sesja.proba = 2;
  $("cw-wynik").innerHTML = `
    <div class="werdykt zle">Jeszcze nie — spróbuj raz jeszcze.
      <span class="maly">Dotknij linii, żeby zobaczyć, co robią, albo weź podpowiedź. To normalne — tak się uczy czytania kodu.</span>
    </div>
    <button id="cw-pokaz-rozwiazanie" class="poboczny pelny">Pokaż rozwiązanie</button>`;
  $("cw-wynik").hidden = false;
  $("cw-pokaz-rozwiazanie").addEventListener("click", () => {
    const odp = { tekst: $("cw-odpowiedz").value, blad: $("cw-czy-blad").checked ? $("cw-rodzaj-bledu").value : null };
    zakoncz(false, porownaj(odp, stan.sesja.wynikKodu));
  });
  $("cw-sprawdz").disabled = false;
  $("cw-sprawdz").textContent = "Sprawdź ponownie";
}

function zakoncz(poprawnie, ocena) {
  const s = stan.sesja;
  if (s.zakonczone) return;
  s.zakonczone = true;
  const c = s.cw;
  const w = s.wynikKodu;

  stan.magazyn.dodajWynik({
    cwiczenie: c.id, typ: c.typ, poprawnie, podejscie: s.proba,
    podpowiedzi: s.podpowiedzi, objasnienia_linii: s.linie.size,
    czas_s: Math.round((Date.now() - s.start) / 1000),
  });

  // Podświetl linię, w której wystąpił błąd.
  if (w.blad && w.blad.linia) {
    const el = $("cw-kod").querySelector(`.linia[data-nr="${w.blad.linia}"]`);
    if (el) el.classList.add("z-bledem");
  }

  let html = poprawnie
    ? `<div class="werdykt ok">✔ Dobrze!${s.proba === 2 ? ' <span class="maly">Za drugim podejściem — też się liczy.</span>' : ""}</div>`
    : `<div class="werdykt zle">✘ Tym razem nie. Zobacz, czym różni się wynik.</div>`;

  // Tabela: twoja odpowiedź vs prawdziwy wynik, linia po linii.
  if (!poprawnie) {
    html += `<table class="roznice"><tr><th></th><th>Twoja odpowiedź</th><th>Prawdziwy wynik</th></tr>` +
      ocena.roznice.map((r) => `<tr>
        <td class="znak">${r.zgodna ? "✔" : "✘"}</td>
        <td>${r.twoja === null ? '<span class="brak">(brak)</span>' : esc(r.twoja) || '<span class="brak">(pusta)</span>'}</td>
        <td>${r.prawdziwa === null ? '<span class="brak">(brak)</span>' : esc(r.prawdziwa) || '<span class="brak">(pusta)</span>'}</td>
      </tr>`).join("") + `</table>`;
    if (!ocena.roznice.length) html += `<p class="brak">Kod nic nie wypisał.</p>`;
  }

  if (w.przekroczonoCzas) html += `<p class="werdykt zle">Kod działał dłużej niż 5 s i został przerwany.</p>`;
  if (w.blad) {
    html += `<div class="pulapka">Kod rzucił błąd <b>${esc(w.blad.typ)}</b>${w.blad.linia ? ` w linii ${w.blad.linia}` : ""}` +
      `${ocena.bladTwoj && ocena.bladTwoj !== w.blad.typ ? ` (Ty: ${esc(ocena.bladTwoj)})` : ""}.</div>`;
  } else if (ocena.bladTwoj) {
    html += `<div class="pulapka">Przewidziałeś błąd ${esc(ocena.bladTwoj)}, ale kod działa bez błędu.</div>`;
  }

  html += `<div class="wyjasnienie"><b>Wyjaśnienie</b><br>${zPojeciami(c.wyjasnienie)}</div>`;
  if (c.pulapka) html += `<div class="pulapka">⚠️ <b>Pułapka:</b> ${zPojeciami(c.pulapka)}</div>`;
  html += `<button id="cw-dalej" class="glowny">Dalej</button>`;

  $("cw-odpowiedz-blok").hidden = true;
  $("cw-wynik").innerHTML = html;
  $("cw-wynik").hidden = false;
  $("cw-dalej").addEventListener("click", dalej);
  $("cw-wynik").scrollIntoView({ behavior: "smooth", block: "start" });
}

function dalej() {
  if (stan.indeks + 1 < stan.lista.length) {
    stan.indeks++;
    pokazCwiczenie();
  } else {
    pokazKoniecTematu();
  }
}

// ---------- Koniec tematu ----------

function pokazKoniecTematu() {
  const ostatnie = stan.magazyn.ostatnieWyniki();
  const dobre = stan.lista.filter((c) => ostatnie[c.id] && ostatnie[c.id].poprawnie).length;
  $("koniec-podsumowanie").textContent = `${nazwaTematu(stan.temat)}: poprawnie ${dobre} z ${stan.lista.length}.` +
    (dobre < stan.lista.length ? " Błędne ćwiczenia możesz powtórzyć, wchodząc w temat jeszcze raz." : "");
  const tematy = stan.lekcje.tematy;
  const i = tematy.findIndex((t) => t.id === stan.temat);
  $("koniec-nastepny").hidden = i + 1 >= tematy.length;
  pokazEkran("koniec");
}

function nastepnyTemat() {
  const tematy = stan.lekcje.tematy;
  const i = tematy.findIndex((t) => t.id === stan.temat);
  if (i + 1 < tematy.length) wejdzWTemat(tematy[i + 1].id);
}

// ---------- Statystyki ----------

function pokazStatystyki() {
  const ostatnie = stan.magazyn.ostatnieWyniki();
  $("stat-tematy").innerHTML = stan.lekcje.tematy.map((t) => {
    const lista = cwiczeniaTematu(t.id);
    const dobre = lista.filter((c) => ostatnie[c.id] && ostatnie[c.id].poprawnie).length;
    return `<div class="stat-wiersz"><span>${esc(t.nazwa)}</span><span>${dobre}/${lista.length}</span></div>`;
  }).join("");

  // Ile razy każde ćwiczenie było źle — top 5.
  const bledy = {};
  for (const w of stan.magazyn.dane.wyniki) if (!w.poprawnie) bledy[w.cwiczenie] = (bledy[w.cwiczenie] || 0) + 1;
  const top = Object.entries(bledy).sort((a, b) => b[1] - a[1]).slice(0, 5);
  $("stat-mylone").innerHTML = top.length
    ? top.map(([id, ile]) => {
        const c = stan.cwiczenia.find((c) => c.id === id);
        return `<div class="stat-wiersz"><span>${esc(c ? c.tytul : id)}</span><span>${ile}× źle</span></div>`;
      }).join("")
    : `<p class="opis">Na razie nic — tak trzymaj.</p>`;
  pokazEkran("statystyki");
}

function eksportuj() {
  const plik = new Blob([stan.magazyn.eksportujTekst()], { type: "application/json" });
  const a = document.createElement("a");
  a.href = URL.createObjectURL(plik);
  a.download = `trener-python-postep-${new Date().toISOString().slice(0, 10)}.json`;
  a.click();
  setTimeout(() => URL.revokeObjectURL(a.href), 1000);
}

function importuj(e) {
  const plik = e.target.files[0];
  if (!plik) return;
  plik.text().then((tekst) => {
    try {
      stan.magazyn.importujTekst(tekst);
      alert("Postęp wczytany.");
      pokazStatystyki();
    } catch (err) {
      alert("Nie udało się wczytać pliku: " + err.message);
    }
    e.target.value = "";
  });
}

start().catch((e) => {
  document.querySelector("main").innerHTML = `<p class="werdykt zle">Nie udało się uruchomić aplikacji: ${esc(e.message)}</p>`;
});
