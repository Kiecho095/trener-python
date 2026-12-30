// app.js — ekrany i przebieg ćwiczeń.
// Dwa tryby: „przewidz" (co wypisze kod) i „znajdz_blad" (która linia jest błędna i dlaczego).
// Kolejność: tematy → (ściągawki przy pierwszym wejściu) → ćwiczenia → koniec tematu.

const $ = (id) => document.getElementById(id);

const TRYBY = {
  przewidz: { nazwa: "Przewidź wynik", opis: "Czytasz kod i zgadujesz, co wypisze. Zacznij od góry — tematy idą od najłatwiejszych." },
  znajdz_blad: { nazwa: "Znajdź błąd", opis: "Kod ma jeden błąd. Uruchom go, porównaj z celem, wskaż błędną linię i rodzaj błędu." },
  wyjasnij: { nazwa: "Wyjaśnij", opis: "Opisz własnymi słowami, co robi kod i po co. Ocenia AI (klucz w ⚙️) albo ty sam według kluczowych punktów." },
  sledz: { nazwa: "Śledź zmienne", opis: "Idziesz przez kod linia po linii i wpisujesz, jakie wartości mają zmienne. Tak czyta kod Python." },
};

const OCENY = {
  dobrze: { klasa: "ok", tekst: "✔ Dobrze!" },
  czesciowo: { klasa: "czesciowo", tekst: "🟡 Częściowo" },
  zle: { klasa: "zle", tekst: "✘ Jeszcze nie" },
};

const stan = {
  cwiczenia: [],      // wszystkie ćwiczenia z exercises.json
  lekcje: null,       // { tematy, slowniczek, recenzent, rodzaje_bledow }
  magazyn: new Magazyn(),
  ustawienia: new Ustawienia(),
  runner: null,
  tryb: "przewidz",
  poziom: 0,          // wybrany poziom: 0 = wszystkie, 1–3 = tylko ten poziom
  temat: null,        // id bieżącego tematu
  lista: [],          // ćwiczenia bieżącego tematu w bieżącym trybie
  indeks: 0,          // które ćwiczenie z listy
  sesja: null,        // dane bieżącego podejścia (podpowiedzi, czas, próby…)
  sesjaPowtorek: null, // { poprawne, wszystkie } podczas sesji powtórek
};

const POZIOMY = { 1: "Podstawowy", 2: "Średni", 3: "Zaawansowany" };
const kropki = (p) => "●".repeat(p) + "○".repeat(3 - p);

const POWTORKI = "powtorki"; // specjalna wartość stan.temat w trakcie sesji powtórek

// ---------- Pomocnicze ----------

// Zabezpiecza tekst przed wstawieniem jako HTML.
function esc(tekst) {
  return String(tekst).replace(/[&<>"']/g, (z) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[z]));
}

// Zamienia [[klucz|etykieta]] na klikalne pojęcia ze słowniczka, a `kod` na <code>.
function zPojeciami(tekst) {
  return esc(tekst).replace(/\[\[([^\]|]+)(?:\|([^\]]+))?\]\]/g,
    (_, klucz, etykieta) => `<button class="pojecie" data-pojecie="${klucz}">${etykieta || klucz}</button>`)
    .replace(/`([^`]+)`/g, "<code>$1</code>");
}

// Tekst do pokazania jako „co wypisał kod" — łącznie z błędem na końcu.
function opisWyniku(w) {
  if (w.przekroczonoCzas) return "(przerwano po 5 s)";
  let t = w.wyjscie.replace(/\n$/, "");
  if (w.blad) t += (t ? "\n" : "") + `${w.blad.typ}${w.blad.komunikat ? ": " + w.blad.komunikat : ""}${w.blad.linia ? ` (linia ${w.blad.linia})` : ""}`;
  return t || "(nic nie wypisuje)";
}

function pokazEkran(nazwa, przewin = true) {
  if (stan.ekran && stan.ekran !== nazwa) stan.poprzedniEkran = stan.ekran;
  stan.ekran = nazwa;
  document.querySelectorAll(".ekran").forEach((e) => (e.hidden = e.id !== "ekran-" + nazwa));
  if (przewin) window.scrollTo(0, 0);
}

function nazwaTematu(id) {
  const t = stan.lekcje.tematy.find((t) => t.id === id);
  return t ? t.nazwa : id;
}

function rodzajBledu(id) {
  return stan.lekcje.rodzaje_bledow.find((r) => r.id === id);
}

// ---------- Start ----------

async function start() {
  const [cw, lek] = await Promise.all([
    fetch("data/exercises.json").then((r) => r.json()),
    fetch("data/lessons.json").then((r) => r.json()),
    wczytajPlan(),
  ]);
  stan.cwiczenia = cw;
  stan.lekcje = lek;
  stan.tryb = TRYBY[stan.magazyn.dane.tryb] ? stan.magazyn.dane.tryb : "przewidz";
  stan.poziom = stan.magazyn.dane.poziom || 0;

  // Python ładuje się w tle od razu — zanim użytkownik dojdzie do „Sprawdź".
  stan.runner = new Runner("worker.js");
  stan.runner.gotowy.then(
    () => { $("status-pythona").innerHTML = '🟢<span class="status-tekst"> Python</span>'; $("status-pythona").classList.add("gotowy"); },
    () => { $("status-pythona").innerHTML = '🔴<span class="status-tekst"> Brak sieci</span>'; }
  );

  podepnijZdarzenia();
  podepnijPisanie();
  pokazTematy();

  if ("serviceWorker" in navigator) navigator.serviceWorker.register("sw.js").catch(() => {});
}

function podepnijZdarzenia() {
  document.querySelectorAll("[data-idz]").forEach((b) =>
    b.addEventListener("click", () => {
      if (b.dataset.idz === "statystyki") pokazStatystyki();
      else if (b.dataset.idz === "ustawienia") pokazUstawienia();
      else if (b.dataset.idz === "slowniczek") pokazSlowniczek();
      else pokazTematy();
    }));
  document.querySelectorAll(".tryb").forEach((b) => b.addEventListener("click", () => {
    stan.tryb = b.dataset.tryb;
    stan.magazyn.ustawTryb(stan.tryb);
    pokazTematy();
  }));
  document.querySelectorAll(".poziom-wybor").forEach((b) => b.addEventListener("click", () => ustawPoziom(Number(b.dataset.poziom))));

  // Kliknięcie w pojęcie gdziekolwiek na stronie otwiera słowniczek.
  document.body.addEventListener("click", (e) => {
    const p = e.target.closest(".pojecie");
    if (p) pokazPojecie(p.dataset.pojecie);
  });
  $("panel-zamknij").addEventListener("click", () => ($("panel").hidden = true));
  $("panel-slowniczek").addEventListener("click", () => { $("panel").hidden = true; pokazSlowniczek(stan.otwartePojecie); });
  $("sl-szukaj").addEventListener("input", filtrujSlowniczek);
  $("sl-wroc").addEventListener("click", wrocZeSlowniczka);
  $("panel").addEventListener("click", (e) => { if (e.target.id === "panel") $("panel").hidden = true; });

  $("cw-podpowiedz").addEventListener("click", pokazPodpowiedz);
  // Ściągawka tematu BIEŻĄCEGO ćwiczenia (w powtórkach stan.temat to "powtorki", a nie temat).
  $("cw-sciagawka").addEventListener("click", () => {
    if (!stan.sesja) return;
    pokazSciagawke(tematLekcji(stan.sesja.cw.temat), () => pokazEkran("cwiczenie"), "Wróć do ćwiczenia");
  });
  $("cw-jak-szukac").addEventListener("click", () => pokazSciagawke(
    stan.sesja && stan.sesja.cw.typ === "sledz" ? stan.lekcje.sledzenie : stan.lekcje.recenzent, () => pokazEkran("cwiczenie"), "Wróć do ćwiczenia"));
  $("cw-co-robi").addEventListener("click", coRobiLinia);

  // Tryb „przewidz"
  $("cw-czy-blad").addEventListener("change", przelaczBlad);
  $("cw-sprawdz").addEventListener("click", sprawdzPrzewidz);
  // Tryb „znajdz_blad"
  $("cw-uruchom").addEventListener("click", uruchomKodBledu);
  $("cw-sprawdz-blad").addEventListener("click", sprawdzBlad);

  // Tryb „wyjasnij"
  $("cw-wyj-uruchom").addEventListener("click", uruchomKodWyj);
  $("cw-ocen-ai").addEventListener("click", ocenWyjasnienieAI);
  $("cw-samoocena").addEventListener("click", () => { if (tekstWyjasnienia()) pokazSamoocene(""); }); // najpierw własne wyjaśnienie
  $("cw-kopiuj").addEventListener("click", kopiujDoCzatu);
  // Ustawienia
  $("ust-model").innerHTML = MODELE.map((m) => `<option value="${m.id}">${esc(m.nazwa)}</option>`).join("") +
    `<option value="">Inny (wpisz niżej)</option>`;
  $("ust-pokaz").addEventListener("change", () => ($("ust-klucz").type = $("ust-pokaz").checked ? "text" : "password"));
  $("ust-zapisz").addEventListener("click", zapiszUstawienia);
  $("ust-test").addEventListener("click", testujUstawienia);
  $("ust-usun").addEventListener("click", () => {
    if (!confirm("Usunąć klucz API z tego urządzenia?")) return;
    stan.ustawienia.kluczApi = "";
    stan.ustawienia.zapisz();
    pokazUstawienia();
    $("ust-wynik").textContent = "Klucz usunięty.";
  });

  $("koniec-nastepny").addEventListener("click", () => (stan.temat === POWTORKI ? startPowtorek() : nastepnyTemat()));
  $("koniec-poziom-wyzej").addEventListener("click", tematPoziomWyzej);
  $("kafel-powtorki").addEventListener("click", startPowtorek);

  $("stat-eksport").addEventListener("click", eksportuj);
  $("stat-import").addEventListener("change", importuj);
  $("stat-wyczysc").addEventListener("click", () => {
    if (confirm("Na pewno usunąć cały postęp? Tego nie da się cofnąć.")) { stan.magazyn.wyczysc(); pokazStatystyki(); }
  });

  // Listy wyboru: wyjątki (przewidz) i rodzaje błędów (znajdz_blad).
  $("cw-rodzaj-bledu").innerHTML = RODZAJE_BLEDOW.map((r) => `<option value="${r.typ}">${r.typ} — ${esc(r.opis)}</option>`).join("");
  $("cw-rodzaj").innerHTML = `<option value="">— wybierz —</option>` +
    stan.lekcje.rodzaje_bledow.map((r) => `<option value="${r.id}">${esc(r.nazwa)}</option>`).join("");
  $("cw-rodzaj").addEventListener("change", pokazOpisRodzaju);
}

function pokazPojecie(klucz) {
  const h = stan.lekcje.slowniczek[klucz];
  if (!h) return;
  stan.otwartePojecie = klucz;
  $("panel-tytul").textContent = h.nazwa;
  $("panel-opis").textContent = h.opis;
  $("panel-przyklad").innerHTML = przykladHasla(h);
  $("panel").hidden = false;
}

function przykladHasla(h) {
  if (!h.przyklad) return "";
  return `<p class="etykieta-mala">Przykład</p><pre class="kod-prosty">${esc(h.przyklad)}</pre>
    <p class="etykieta-mala">Wypisze</p><pre class="kod-prosty wynik">${esc(h.wynik)}</pre>`;
}

// ---------- Słowniczek ----------

function pokazSlowniczek(otworz) {
  const L = stan.lekcje;
  $("sl-typy").innerHTML = L.typy_danych.map((t) => `
    <div class="karta-typu">
      <div class="typ-nazwa">${esc(t.typ)}</div>
      <div class="typ-co">${esc(t.co)}</div>
      <code>${esc(t.przyklady)}</code>
      <p class="etykieta-mala">Zamiana</p><code>${esc(t.zamiana)}</code>
      <div class="typ-pulapka">⚠️ ${esc(t.pulapka)}</div>
    </div>`).join("");
  $("sl-hasla").innerHTML = L.kategorie_slowniczka.map((k) => {
    const hasla = Object.entries(L.slowniczek).filter(([, h]) => h.kategoria === k.id);
    return `<section class="kategoria-hasel"><h2>${esc(k.nazwa)}</h2>` + hasla.map(([klucz, h]) => `
      <details class="haslo" id="haslo-${klucz}" data-szukaj="${esc((h.nazwa + " " + h.opis + " " + (h.przyklad || "")).toLowerCase())}">
        <summary>${esc(h.nazwa)}</summary>
        <div class="tresc-hasla"><p>${esc(h.opis)}</p>${przykladHasla(h)}</div>
      </details>`).join("") + `</section>`;
  }).join("");
  $("sl-szukaj").value = "";
  filtrujSlowniczek();
  pokazEkran("slowniczek");
  if (otworz && $("haslo-" + otworz)) {
    $("haslo-" + otworz).open = true;
    $("haslo-" + otworz).scrollIntoView({ block: "center" });
  }
}

function filtrujSlowniczek() {
  const fraza = $("sl-szukaj").value.trim().toLowerCase();
  let ile = 0;
  document.querySelectorAll("details.haslo").forEach((d) => {
    const pasuje = !fraza || d.dataset.szukaj.includes(fraza);
    d.hidden = !pasuje;
    if (pasuje) ile++;
    d.open = Boolean(fraza) && pasuje && ile <= 3; // przy szukaniu otwieramy pierwsze trafienia
  });
  document.querySelectorAll(".kategoria-hasel").forEach((s) => (s.hidden = !s.querySelector("details.haslo:not([hidden])")));
  $("sl-typy-blok").hidden = Boolean(fraza) && !"typy int float str bool list dict none".includes(fraza);
  $("sl-brak").hidden = ile > 0;
}

// „Wróć" — do miejsca, z którego otwarto słowniczek (np. do ćwiczenia, bez utraty postępu w nim).
function wrocZeSlowniczka() {
  const cel = stan.poprzedniEkran;
  if (cel === "cwiczenie" && stan.sesja) pokazEkran("cwiczenie");
  else if (cel === "statystyki") pokazStatystyki();
  else if (cel && cel !== "slowniczek" && $("ekran-" + cel)) pokazEkran(cel);
  else pokazTematy();
}

function tematLekcji(id) {
  return stan.lekcje.tematy.find((t) => t.id === id);
}

// ---------- Tematy ----------

// Ćwiczenia tematu w danym trybie; poziom 0 = wszystkie (od najłatwiejszego), 1–3 = tylko ten poziom.
function cwiczeniaTematu(id, tryb = stan.tryb, poziom = stan.poziom) {
  return stan.cwiczenia
    .filter((c) => c.temat === id && c.typ === tryb && (!poziom || c.poziom === poziom))
    .sort((a, b) => a.poziom - b.poziom);
}

function tematyTrybu(tryb = stan.tryb, poziom = stan.poziom) {
  return stan.lekcje.tematy.filter((t) => cwiczeniaTematu(t.id, tryb, poziom).length > 0);
}

function ustawPoziom(poziom) {
  stan.poziom = poziom;
  stan.magazyn.ustawPoziom(poziom);
  pokazTematy();
}

// 1 ćwiczenie, 2–4 ćwiczenia, 5+ ćwiczeń (ale 22–24 ćwiczenia).
function ileCwiczen(n) {
  const forma = n === 1 ? "ćwiczenie"
    : [2, 3, 4].includes(n % 10) && ![12, 13, 14].includes(n % 100) ? "ćwiczenia" : "ćwiczeń";
  return `${n} ${forma}`;
}

// „● 2 · ●● 3" — ile ćwiczeń na każdym poziomie (pokazywane, gdy wybrano „Wszystkie").
function rozkladPoziomow(lista) {
  return [1, 2, 3].map((p) => [p, lista.filter((c) => c.poziom === p).length])
    .filter(([, n]) => n > 0).map(([p, n]) => `${"●".repeat(p)} ${n}`).join(" · ");
}

function pokazTematy() {
  odswiezKafelPowtorek();
  document.querySelectorAll(".tryb").forEach((b) => b.classList.toggle("aktywny", b.dataset.tryb === stan.tryb));
  $("tryb-opis").textContent = TRYBY[stan.tryb].opis;
  document.querySelectorAll(".poziom-wybor").forEach((b) => b.classList.toggle("aktywny", Number(b.dataset.poziom) === stan.poziom));

  const ostatnie = stan.magazyn.ostatnieWyniki();
  $("lista-tematow").innerHTML = tematyTrybu().map((t) => {
    const lista = cwiczeniaTematu(t.id);
    const dobre = lista.filter((c) => ostatnie[c.id] && ostatnie[c.id].poprawnie).length;
    const proc = Math.round((dobre / lista.length) * 100);
    return `<button class="temat" data-temat="${t.id}">
      <div class="temat-nazwa">${esc(t.nazwa)}</div>
      <div class="temat-info">${ileCwiczen(lista.length)} · poprawnie ${dobre}/${lista.length}</div>
      ${stan.poziom ? "" : `<div class="temat-poziomy">${rozkladPoziomow(lista)}</div>`}
      <div class="pasek-postepu"><div style="width:${proc}%"></div></div>
    </button>`;
  }).join("") || `<p class="opis">W tym trybie nie ma jeszcze ćwiczeń na poziomie ${esc(POZIOMY[stan.poziom])}.</p>`;
  document.querySelectorAll(".temat").forEach((b) => b.addEventListener("click", () => wejdzWTemat(b.dataset.temat)));
  pokazEkran("tematy");
}

function wejdzWTemat(id) {
  stan.temat = id;
  stan.sesjaPowtorek = null; // ewentualnie przerwana sesja powtórek już się nie liczy
  stan.lista = cwiczeniaTematu(id);
  // Zaczynamy od pierwszego ćwiczenia, którego jeszcze nie zrobiono poprawnie.
  const ostatnie = stan.magazyn.ostatnieWyniki();
  const pierwszeNiezrobione = stan.lista.findIndex((c) => !(ostatnie[c.id] && ostatnie[c.id].poprawnie));
  stan.indeks = pierwszeNiezrobione === -1 ? 0 : pierwszeNiezrobione;

  // Ściągawki, których użytkownik jeszcze nie widział — po kolei, potem ćwiczenie.
  const doPokazania = [];
  if (stan.tryb === "znajdz_blad" && !stan.magazyn.widzialSciagawke("recenzent")) doPokazania.push(stan.lekcje.recenzent);
  if (stan.tryb === "sledz" && !stan.magazyn.widzialSciagawke("sledzenie")) doPokazania.push(stan.lekcje.sledzenie);
  if (!stan.magazyn.widzialSciagawke(id)) doPokazania.push(tematLekcji(id));
  const pokazKolejna = () => {
    const s = doPokazania.shift();
    if (s) pokazSciagawke(s, pokazKolejna, doPokazania.length ? "Dalej" : "Zaczynamy");
    else pokazCwiczenie();
  };
  pokazKolejna();
}

// Pokazuje ściągawkę (tematu albo „Jak szukać błędów"). Przycisk na dole wywołuje poKliknieciu.
function pokazSciagawke(sciagawka, poKliknieciu, etykieta) {
  $("sciagawka-tytul").textContent = sciagawka.nazwa;
  $("sciagawka-punkty").innerHTML = sciagawka.punkty.map((p) => `<li>${zPojeciami(p)}</li>`).join("");
  // Opcjonalna tabelka „krok po kroku": kod i to, co z niego wynika.
  const kroki = sciagawka.kroki;
  $("sciagawka-kroki").hidden = !kroki;
  if (kroki) $("sciagawka-kroki").innerHTML = `<tr>${kroki.naglowki.map((n) => `<th>${esc(n)}</th>`).join("")}</tr>` +
    kroki.wiersze.map((w) => `<tr>${w.map((k) => `<td>${esc(k)}</td>`).join("")}</tr>`).join("");
  $("sciagawka-przyklad-blok").hidden = !sciagawka.przyklad;
  if (sciagawka.przyklad) {
    $("sciagawka-przyklad").textContent = sciagawka.przyklad;
    $("sciagawka-wynik").textContent = sciagawka.wynik;
  }
  stan.magazyn.oznaczSciagawke(sciagawka.id);
  $("sciagawka-dalej").textContent = etykieta;
  $("sciagawka-dalej").onclick = poKliknieciu;
  pokazEkran("sciagawka");
}

// ---------- Ćwiczenie: część wspólna ----------

// Który wariant pokazać: pierwszy raz — 0, potem zawsze KOLEJNY po ostatnio użytym.
// Dzięki temu przy powtórce wartości są inne i trzeba zrozumieć logikę, a nie pamiętać wynik.
function wybierzWariant(cw) {
  const ile = cw.warianty ? cw.warianty.length : 0;
  if (!ile) return null;
  let ostatni = null;
  for (const w of stan.magazyn.dane.wyniki) if (w.cwiczenie === cw.id && Number.isInteger(w.wariant)) ostatni = w.wariant;
  return ostatni === null ? 0 : (ostatni + 1) % ile;
}

async function pokazCwiczenie() {
  const surowe = stan.lista[stan.indeks];
  const nr = wybierzWariant(surowe);
  const znacznik = {};
  stan.przygotowanie = znacznik;
  // Python wstawia wartości wariantu — zwykle trwa to chwilę; przy pierwszym uruchomieniu czeka na załadowanie.
  stan.sesja = null; // stara sesja nie może reagować na przyciski w trakcie ładowania
  ["cw-cel", "cw-odpowiedz-blok", "cw-blad-blok", "cw-wyj-blok", "cw-sl-blok", "cw-wynik", "cw-objasnienie", "cw-pomoce", "cw-podpowiedzi"]
    .forEach((id) => ($(id).hidden = true));
  $("cw-tytul").textContent = "⏳ Przygotowuję ćwiczenie…";
  $("cw-kod").innerHTML = "";
  pokazEkran("cwiczenie");
  let c;
  try {
    c = nr === null ? surowe : await stan.runner.wypelnij(surowe, nr);
  } catch (e) {
    $("cw-tytul").textContent = "Nie udało się przygotować ćwiczenia. Sprawdź internet i spróbuj ponownie.";
    return;
  }
  if (stan.przygotowanie !== znacznik) return; // w międzyczasie przeszedł gdzie indziej
  pokazPrzygotowane(c, nr);
}

function pokazPrzygotowane(c, nr) {
  const blad = c.typ === "znajdz_blad";
  const wyj = c.typ === "wyjasnij";
  const sl = c.typ === "sledz";
  stan.sesja = {
    cw: c, start: Date.now(), podpowiedzi: 0, linie: new Set(), proba: 1, zakonczone: false,
    wynikKodu: null, wybranaLinia: null, uruchomil: false, wariant: nr,
  };

  $("cw-licznik").textContent = stan.temat === POWTORKI
    ? `🔁 Powtórka · ${stan.indeks + 1} z ${stan.lista.length} · ${TRYBY[c.typ].nazwa}`
    : `${nazwaTematu(c.temat)} · ${stan.indeks + 1} z ${stan.lista.length}`;
  $("cw-poziom").textContent = kropki(c.poziom);
  $("cw-poziom").title = POZIOMY[c.poziom];
  $("cw-tytul").textContent = wyj ? "Co robi ten kod?" : c.tytul; // w „Wyjaśnij" tytuł zdradzałby odpowiedź
  $("cw-polecenie").innerHTML = blad
    ? `Znajdź linię z błędem. <span class="maly">Dotknij jej, żeby ją zaznaczyć.</span>`
    : wyj
      ? `Przeczytaj kod i opisz, co robi i po co. <span class="maly">Dotknij linii, żeby zobaczyć, co robi.</span>`
      : sl
        ? `Wpisuj wartości zmiennych po każdej linii. <span class="maly">Dotknij linii, żeby zobaczyć, co robi.</span>`
        : `Co wypisze cały program? <span class="maly">Dotknij linii, żeby zobaczyć, co robi.</span>`;

  // Kod: każda linia to przycisk.
  $("cw-kod").innerHTML = c.kod.split("\n").map((linia, i) =>
    `<button class="linia" data-nr="${i + 1}" role="listitem">
       <span class="linia-nr">${i + 1}</span><span class="linia-tekst">${esc(linia) || " "}</span>
     </button>`).join("");
  $("cw-kod").querySelectorAll(".linia").forEach((b) =>
    b.addEventListener("click", () => (blad ? zaznaczLinie(b.dataset.nr) : objasnijLinie(b.dataset.nr))));
  dopasujCzcionkeKodu(c.kod);

  $("cw-objasnienie").hidden = true;
  $("cw-pomoce").hidden = false;
  $("cw-podpowiedzi").hidden = false;
  $("cw-podpowiedzi").innerHTML = "";
  $("cw-podpowiedz").hidden = false;
  $("cw-podpowiedz").textContent = "💡 Podpowiedź 1";
  $("cw-co-robi").hidden = !blad;
  $("cw-jak-szukac").hidden = !blad && !sl;
  $("cw-jak-szukac").textContent = sl ? "📋 Jak śledzić" : "🔍 Jak szukać";
  $("cw-wynik").hidden = true;
  $("cw-wynik").innerHTML = "";

  // Prawdziwy wynik liczymy od razu w tle, żeby „Sprawdź" i „Uruchom" działały natychmiast.
  stan.sesja.obietnicaWyniku = sl ? null : stan.runner.uruchom(c.kod);

  $("cw-cel").hidden = !blad;
  $("cw-odpowiedz-blok").hidden = blad || wyj || sl;
  $("cw-blad-blok").hidden = !blad;
  $("cw-wyj-blok").hidden = !wyj;
  $("cw-sl-blok").hidden = !sl;
  if (blad) przygotujBlad(c);
  else if (wyj) przygotujWyjasnij();
  else if (sl) przygotujSledzenie(c);
  else przygotujPrzewidz();
}

// Czcionka kodu tak duża, jak się da (11–15 px), żeby najdłuższa linia zmieściła się bez przewijania.
function dopasujCzcionkeKodu(kod) {
  const najdluzsza = Math.max(...kod.split("\n").map((l) => l.length), 20);
  const szerokosc = $("cw-kod").clientWidth - 50; // minus kolumna z numerami i marginesy
  const rozmiar = Math.max(11, Math.min(15, szerokosc / (najdluzsza * 0.61)));
  $("cw-kod").style.setProperty("--kod-rozmiar", rozmiar.toFixed(1) + "px");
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

// Zapis wyniku + przycisk „Dalej" — wspólne dla obu trybów.
function zapiszIPokaz(poprawnie, html, dodatkowe = {}) {
  const s = stan.sesja;
  if (s.zakonczone) return;
  s.zakonczone = true;
  stan.magazyn.dodajWynik({
    cwiczenie: s.cw.id, typ: s.cw.typ, poprawnie, podejscie: s.proba,
    podpowiedzi: s.podpowiedzi, objasnienia_linii: s.linie.size, wariant: s.wariant,
    czas_s: Math.round((Date.now() - s.start) / 1000), ...dodatkowe,
  });

  // Powtórki: słaba odpowiedź → pudełko 1 (jutro), dobra w terminie → kolejne pudełko.
  const slaba = czySlaba({ poprawnie, podejscie: s.proba, ocena: dodatkowe.ocena });
  const wpis = stan.magazyn.aktualizujPowtorke(s.cw.id, slaba);
  if (stan.sesjaPowtorek) {
    stan.sesjaPowtorek.wszystkie++;
    if (!slaba) stan.sesjaPowtorek.poprawne++;
  }

  // Podświetl linię, w której Python zgłosił błąd (przewidz) albo linię z błędem (znajdz_blad).
  const nrBledu = s.cw.typ === "znajdz_blad" ? s.cw.linia_bledu
    : s.cw.typ === "przewidz" && s.wynikKodu && s.wynikKodu.blad ? s.wynikKodu.blad.linia : null;
  if (nrBledu) {
    const el = $("cw-kod").querySelector(`.linia[data-nr="${nrBledu}"]`);
    if (el) el.classList.add("z-bledem");
  }

  const etykieta = s.cw.typ === "wyjasnij" ? `Wzorcowe wyjaśnienie — „${esc(s.cw.tytul)}”` : "Wyjaśnienie";
  html += `<div class="wyjasnienie"><b>${etykieta}</b><br>${zPojeciami(s.cw.wyjasnienie)}</div>`;
  if (s.cw.pulapka) html += `<div class="pulapka">⚠️ <b>Pułapka:</b> ${zPojeciami(s.cw.pulapka)}</div>`;
  html += infoOPowtorce(slaba, wpis);
  html += `<button id="cw-dalej" class="glowny">Dalej</button>`;

  $("cw-odpowiedz-blok").hidden = true;
  $("cw-blad-blok").hidden = true;
  $("cw-wyj-blok").hidden = true;
  $("cw-sl-blok").hidden = true;
  $("cw-wynik").innerHTML = html;
  $("cw-wynik").hidden = false;
  $("cw-dalej").addEventListener("click", dalej);
  const gwiazdka = $("cw-do-powtorek");
  if (gwiazdka) gwiazdka.addEventListener("click", () => {
    stan.magazyn.dodajDoPowtorek(s.cw.id);
    gwiazdka.textContent = "⭐ Dodane — wróci jutro";
    gwiazdka.disabled = true;
  });
  $("cw-wynik").scrollIntoView({ behavior: "smooth", block: "start" });
}

// Pierwsza błędna odpowiedź: bez zdradzania rozwiązania, zachęta do drugiej próby.
function drugaSzansa(wskazowka, pokazRozwiazanie) {
  stan.sesja.proba = 2;
  $("cw-wynik").innerHTML = `
    <div class="werdykt zle">Jeszcze nie — spróbuj raz jeszcze.
      <span class="maly">${wskazowka}</span>
    </div>
    <button id="cw-pokaz-rozwiazanie" class="poboczny pelny">Pokaż rozwiązanie</button>`;
  $("cw-wynik").hidden = false;
  $("cw-pokaz-rozwiazanie").addEventListener("click", pokazRozwiazanie);
}

// ---------- Tryb „Przewidź wynik" ----------

function przygotujPrzewidz() {
  $("cw-odpowiedz").value = "";
  $("cw-czy-blad").checked = false;
  przelaczBlad();
  $("cw-sprawdz").disabled = false;
  $("cw-sprawdz").textContent = "Sprawdź";
}

function przelaczBlad() {
  const blad = $("cw-czy-blad").checked;
  $("cw-rodzaj-bledu").hidden = !blad;
  $("cw-odpowiedz-etykieta").textContent = blad
    ? "Co zdąży się wypisać PRZED błędem (może być puste)"
    : "Wpisz wszystko, co wypisze cały program — każdy print w osobnej linii, po kolei";
}

function odpowiedzPrzewidz() {
  return { tekst: $("cw-odpowiedz").value, blad: $("cw-czy-blad").checked ? $("cw-rodzaj-bledu").value : null };
}

async function sprawdzPrzewidz() {
  const s = stan.sesja;
  $("cw-sprawdz").disabled = true;
  $("cw-sprawdz").textContent = "Uruchamiam kod…";

  s.wynikKodu = await s.obietnicaWyniku;
  const ocena = porownaj(odpowiedzPrzewidz(), s.wynikKodu);

  if (ocena.poprawnie) return zakonczPrzewidz(true, ocena);
  if (s.proba === 1) {
    drugaSzansa(wskazowkaPrzewidz(ocena),
      () => zakonczPrzewidz(false, porownaj(odpowiedzPrzewidz(), s.wynikKodu)));
    $("cw-sprawdz").disabled = false;
    $("cw-sprawdz").textContent = "Sprawdź ponownie";
    return;
  }
  zakonczPrzewidz(false, ocena);
}

// Wskazówka po pierwszej złej odpowiedzi — mówi, CO jest nie tak, ale nie zdradza wyniku.
function wskazowkaPrzewidz(ocena) {
  if (ocena.bladPrawdziwy && !ocena.bladTwoj) return "Czy program na pewno dojdzie do końca? Sprawdź, czy któraś linia nie spowoduje błędu.";
  if (!ocena.bladPrawdziwy && ocena.bladTwoj) return "Ten kod działa bez błędu — wpisz, co wypisze.";
  if (ocena.wielkoscLiter) return "Prawie! Sprawdź wielkie i małe litery — Python wypisuje tekst dokładnie tak, jak jest w kodzie.";
  if (ocena.brakuje && !ocena.nadmiar) return "Program wypisuje więcej, niż wpisałeś. Wpisz wynik CAŁEGO programu — sprawdź każdy print, także te poza if i pętlą.";
  if (ocena.nadmiar && !ocena.brakuje) return "Wpisałeś więcej linii, niż wypisze program — któryś print się nie wykona (np. warunek jest fałszywy).";
  return "Któraś linia wyniku się nie zgadza. Dotknij linii kodu, żeby zobaczyć, co robią, albo weź podpowiedź.";
}

function zakonczPrzewidz(poprawnie, ocena) {
  const s = stan.sesja;
  const w = s.wynikKodu;

  const drobne = poprawnie && ocena.drobne.length
    ? `<span class="maly">Zaliczone mimo drobnej różnicy w pisowni: ${ocena.drobne.map((r) => `„${esc(r.twoja)}” → „${esc(r.prawdziwa)}”`).join(", ")}.</span>` : "";
  let html = poprawnie
    ? `<div class="werdykt ok">✔ Dobrze!${s.proba === 2 ? ' <span class="maly">Za drugim podejściem — też się liczy.</span>' : ""}${drobne}</div>`
    : `<div class="werdykt zle">✘ Tym razem nie. Zobacz, czym różni się wynik.</div>`;

  // Tabela: twoja odpowiedź vs prawdziwy wynik, linia po linii.
  if (!poprawnie) {
    html += `<table class="roznice"><tr><th></th><th>Twoja odpowiedź</th><th>Prawdziwy wynik</th></tr>` +
      ocena.roznice.map((r) => `<tr>
        <td class="znak">${r.zgodna ? "✔" : "✘"}</td>
        <td>${r.twoja === null ? '<span class="brak">(nie wpisano)</span>' : esc(r.twoja) || '<span class="brak">(pusta)</span>'}</td>
        <td>${r.prawdziwa === null ? '<span class="brak">(tego nie wypisuje)</span>' : esc(r.prawdziwa) || '<span class="brak">(pusta)</span>'}</td>
      </tr>`).join("") + `</table>`;
    if (!ocena.roznice.length) html += `<p class="brak">Kod nic nie wypisał.</p>`;
  }

  if (w.przekroczonoCzas) html += `<p class="werdykt zle">Kod działał dłużej niż 5 s i został przerwany.</p>`;
  if (w.blad) {
    html += `<div class="pulapka">Kod rzucił błąd <b>${esc(w.blad.typ)}</b>${w.blad.linia ? ` w linii ${w.blad.linia}` : ""}` +
      `${ocena.bladTwoj && ocena.bladTwoj !== w.blad.typ ? ` (Ty: ${esc(ocena.bladTwoj)})` : ""}.` +
      `${w.blad.komunikat ? `<br><code>${esc(w.blad.typ)}: ${esc(w.blad.komunikat)}</code>` : ""}</div>`;
  } else if (ocena.bladTwoj) {
    html += `<div class="pulapka">Przewidziałeś błąd ${esc(ocena.bladTwoj)}, ale kod działa bez błędu.</div>`;
  }
  zapiszIPokaz(poprawnie, html);
}

// ---------- Tryb „Znajdź błąd" ----------

function przygotujBlad(c) {
  const s = stan.sesja;
  $("cw-cel-tekst").innerHTML = zPojeciami(c.cel);
  $("cw-oczekiwany").textContent = "liczę…";
  s.obietnicaOczekiwanego = stan.runner.uruchom(kodPoprawiony(c));
  s.obietnicaOczekiwanego.then((w) => {
    if (stan.sesja === s) $("cw-oczekiwany").textContent = opisWyniku(w);
  });
  $("cw-uruchomiony").hidden = true;
  $("cw-uruchom").hidden = false;
  $("cw-wybrana-linia").textContent = "Krok 1: dotknij linii z błędem";
  $("cw-rodzaj").value = "";
  pokazOpisRodzaju();
  $("cw-sprawdz-blad").textContent = "Sprawdź";
}

// Pod listą pokazujemy przykład wybranego rodzaju błędu (na telefonie nie mieści się w liście).
function pokazOpisRodzaju() {
  const r = rodzajBledu($("cw-rodzaj").value);
  $("cw-rodzaj-opis").textContent = r ? "Np. " + r.opis : "";
}

function zaznaczLinie(nr) {
  const s = stan.sesja;
  if (s.zakonczone) return;
  s.wybranaLinia = Number(nr);
  $("cw-kod").querySelectorAll(".linia").forEach((b) => b.classList.toggle("wybrana", b.dataset.nr === nr));
  $("cw-wybrana-linia").textContent = `Krok 1: wybrana linia ${nr} ✔`;
  $("cw-objasnienie").hidden = true;
}

function coRobiLinia() {
  const s = stan.sesja;
  if (!s.wybranaLinia) {
    $("cw-objasnienie").innerHTML = "Najpierw dotknij linii w kodzie — potem pokażę, co robi.";
  } else {
    const nr = String(s.wybranaLinia);
    s.linie.add(nr);
    $("cw-objasnienie").innerHTML = `<b>Linia ${nr}:</b> ${zPojeciami(s.cw.linie[nr])}`;
  }
  $("cw-objasnienie").hidden = false;
}

async function uruchomKodBledu() {
  const s = stan.sesja;
  s.uruchomil = true;
  $("cw-uruchom").textContent = "Uruchamiam…";
  s.wynikKodu = await s.obietnicaWyniku;
  $("cw-prawdziwy").textContent = opisWyniku(s.wynikKodu);
  $("cw-uruchomiony").hidden = false;
  $("cw-uruchom").hidden = true;
}

async function sprawdzBlad() {
  const s = stan.sesja;
  const odp = { linia: s.wybranaLinia, rodzaj: $("cw-rodzaj").value };
  if (!odp.linia || !odp.rodzaj) {
    $("cw-wynik").innerHTML = `<div class="werdykt zle">Brakuje odpowiedzi.<span class="maly">${!odp.linia ? "Dotknij linii z błędem w kodzie." : "Wybierz rodzaj błędu z listy."}</span></div>`;
    $("cw-wynik").hidden = false;
    return;
  }
  s.wynikKodu = await s.obietnicaWyniku;
  const ocena = ocenBlad(odp, s.cw);

  if (ocena.poprawnie) return zakonczBlad(true, ocena, odp);
  if (s.proba === 1) {
    const wsk = ocena.liniaOk ? "Linia jest dobra, ale rodzaj błędu nie." :
      ocena.rodzajOk ? "Rodzaj błędu się zgadza, ale błąd jest w innej linii." :
      "Uruchom kod i porównaj z oczekiwanym wynikiem — albo weź podpowiedź.";
    drugaSzansa(wsk, () => {
      const teraz = { linia: s.wybranaLinia, rodzaj: $("cw-rodzaj").value };
      zakonczBlad(false, ocenBlad(teraz, s.cw), teraz);
    });
    $("cw-sprawdz-blad").textContent = "Sprawdź ponownie";
    return;
  }
  zakonczBlad(false, ocena, odp);
}

async function zakonczBlad(poprawnie, ocena, odp) {
  const s = stan.sesja;
  const c = s.cw;
  const oczekiwany = await s.obietnicaOczekiwanego;
  const rodzaj = rodzajBledu(c.rodzaj);
  const staraLinia = c.kod.split("\n")[c.linia_bledu - 1];

  let html = poprawnie
    ? `<div class="werdykt ok">✔ Dobrze!${s.proba === 2 ? ' <span class="maly">Za drugim podejściem — też się liczy.</span>' : ""}</div>`
    : `<div class="werdykt zle">✘ Tym razem nie.
         <span class="maly">${ocena.liniaOk ? "Linię wskazałeś dobrze." : `Wskazałeś linię ${odp.linia || "—"}.`}
         ${ocena.rodzajOk ? "Rodzaj błędu dobry." : ""}</span></div>`;

  html += `<div class="wyjasnienie"><b>Błąd: linia ${c.linia_bledu}</b> — ${esc(rodzaj ? rodzaj.nazwa : c.rodzaj)}
    <div class="poprawka"><div class="minus">- ${esc(staraLinia)}</div><div class="plus">+ ${esc(c.poprawka)}</div></div></div>`;

  html += `<table class="roznice"><tr><th>Z błędem wypisuje</th><th>Po poprawce</th></tr>
    <tr><td><pre class="brak-margin">${esc(opisWyniku(s.wynikKodu))}</pre></td><td><pre class="brak-margin">${esc(opisWyniku(oczekiwany))}</pre></td></tr></table>`;

  zapiszIPokaz(poprawnie, html, { linia_ok: ocena.liniaOk, rodzaj_ok: ocena.rodzajOk, uruchomil: s.uruchomil });
}

// ---------- Tryb „Wyjaśnij" ----------

function przygotujWyjasnij() {
  $("cw-wyj-tekst").value = "";
  $("cw-wyj-tekst").disabled = false;
  $("cw-wyj-wynik").hidden = true;
  $("cw-wyj-uruchom").hidden = false;
  $("cw-kopia-reczna").hidden = true;
  $("cw-samoocena").hidden = false;
  $("cw-kopiuj").hidden = false;
  const maKlucz = stan.ustawienia.maKlucz();
  $("cw-ocen-ai").hidden = !maKlucz;
  $("cw-ocen-ai").disabled = false;
  $("cw-ocen-ai").textContent = "🤖 Oceń z AI";
  $("cw-wyj-info").innerHTML = maKlucz ? "" :
    `Bez klucza AI: oceń sam albo skopiuj do darmowego czatu. Klucz dodasz w <button class="pojecie" id="cw-do-ustawien">⚙️ Ustawieniach</button>.`;
  const link = $("cw-do-ustawien");
  if (link) link.addEventListener("click", pokazUstawienia);
}

async function uruchomKodWyj() {
  const s = stan.sesja;
  s.uruchomil = true;
  s.wynikKodu = await s.obietnicaWyniku;
  $("cw-wyj-wynik").textContent = opisWyniku(s.wynikKodu);
  $("cw-wyj-wynik").hidden = false;
  $("cw-wyj-uruchom").hidden = true;
}

function tekstWyjasnienia() {
  const t = $("cw-wyj-tekst").value.trim();
  if (t.length < 10) {
    $("cw-wynik").innerHTML = `<div class="werdykt zle">Napisz trochę więcej.<span class="maly">Wystarczą 1–2 zdania: co kod robi i po co.</span></div>`;
    $("cw-wynik").hidden = false;
    return null;
  }
  return t;
}

async function ocenWyjasnienieAI() {
  const s = stan.sesja;
  const tekst = tekstWyjasnienia();
  if (!tekst) return;
  const przycisk = $("cw-ocen-ai");
  przycisk.disabled = true;
  przycisk.textContent = "🤖 Oceniam…";
  $("cw-wynik").hidden = true;
  try {
    const wynik = await ocenAI(s.cw, tekst, stan.ustawienia);
    if (stan.sesja !== s) return; // użytkownik przeszedł dalej w trakcie
    pokazOceneWyj(wynik, "ai", tekst);
  } catch (e) {
    $("cw-wynik").innerHTML = `<div class="werdykt zle">Nie udało się ocenić.<span class="maly">${esc(e.message)} Możesz też ocenić sam.</span></div>`;
    $("cw-wynik").hidden = false;
  } finally {
    przycisk.disabled = false;
    przycisk.textContent = s.proba === 2 ? "🤖 Oceń ponownie" : "🤖 Oceń z AI";
  }
}

// Wynik oceny AI: punkty, wskazówka i — jeśli nie wszystko — druga szansa.
function pokazOceneWyj(wynik, sposob, tekst) {
  const s = stan.sesja;
  const c = s.cw;
  const o = OCENY[wynik.ocena];
  const lista = c.punkty.map((p, i) => `<li>${wynik.punkty[i] ? "✔" : "✘"} <span>${esc(p)}</span></li>`).join("");
  const html = `<div class="werdykt ${o.klasa}">${o.tekst}
      ${wynik.wskazowka ? `<span class="maly">${esc(wynik.wskazowka)}</span>` : ""}</div>
    <div class="wyjasnienie"><b>Kluczowe punkty</b><ul class="lista-punktow">${lista}</ul></div>`;

  if (wynik.ocena !== "dobrze" && s.proba === 1) {
    s.proba = 2;
    $("cw-wynik").innerHTML = html + `
      <p class="opis maly">Popraw wyjaśnienie (dopisz brakujące punkty) i oceń jeszcze raz — albo zobacz wzorzec.</p>
      <button id="cw-pokaz-wzorzec" class="poboczny pelny">Pokaż wzorcowe wyjaśnienie</button>`;
    $("cw-wynik").hidden = false;
    $("cw-pokaz-wzorzec").addEventListener("click", () => zakonczWyj(wynik, sposob, html));
    return;
  }
  zakonczWyj(wynik, sposob, html);
}

function zakonczWyj(wynik, sposob, html) {
  const s = stan.sesja;
  const prefix = wynik.ocena === "dobrze" && s.proba === 2
    ? html.replace("✔ Dobrze!", "✔ Dobrze! (za drugim podejściem)") : html;
  zapiszIPokaz(wynik.ocena === "dobrze", prefix, {
    ocena: wynik.ocena, sposob, punkty_ok: wynik.punkty.filter(Boolean).length, uruchomil: s.uruchomil,
  });
}

// Samoocena: pokazujemy wzorzec i punkty, użytkownik zaznacza, które ujął.
function pokazSamoocene(info) {
  const s = stan.sesja;
  const c = s.cw;
  $("cw-wyj-tekst").disabled = true;
  $("cw-ocen-ai").hidden = true;
  $("cw-samoocena").hidden = true;
  $("cw-kopiuj").hidden = true;
  $("cw-wynik").innerHTML = `
    ${info ? `<p class="opis maly">${info}</p>` : ""}
    <div class="wyjasnienie"><b>Wzorcowe wyjaśnienie</b><br>${zPojeciami(c.wyjasnienie)}</div>
    <div class="wyjasnienie"><b>Zaznacz punkty, które ująłeś</b>
      <ul class="lista-punktow">${c.punkty.map((p, i) =>
        `<li><input type="checkbox" id="sam-${i}"><label for="sam-${i}">${esc(p)}</label></li>`).join("")}</ul></div>
    <button id="cw-zapisz-samoocene" class="glowny">Zapisz ocenę</button>`;
  $("cw-wynik").hidden = false;
  $("cw-zapisz-samoocene").addEventListener("click", () => {
    const punkty = c.punkty.map((_, i) => $("sam-" + i).checked);
    const ocena = ocenaZPunktow(punkty);
    const o = OCENY[ocena];
    zapiszIPokaz(ocena === "dobrze", `<div class="werdykt ${o.klasa}">${o.tekst}
      <span class="maly">Samoocena: ${punkty.filter(Boolean).length} z ${punkty.length} punktów.</span></div>`,
      { ocena, sposob: "samoocena", punkty_ok: punkty.filter(Boolean).length, uruchomil: s.uruchomil });
  });
}

async function kopiujDoCzatu() {
  const tekst = tekstWyjasnienia();
  if (!tekst) return;
  const doCzatu = tekstDoCzatu(stan.sesja.cw, tekst);
  try {
    await navigator.clipboard.writeText(doCzatu);
    pokazSamoocene("📋 Skopiowane. Wklej w Claude albo ChatGPT, a potem zaznacz tu punkty, które czat uznał.");
  } catch (e) {
    // Gdy przeglądarka nie pozwala kopiować — pokazujemy tekst do ręcznego zaznaczenia.
    $("cw-kopia-reczna").value = doCzatu;
    $("cw-kopia-reczna").hidden = false;
    $("cw-kopia-reczna").select();
    pokazSamoocene("Nie udało się skopiować automatycznie — zaznacz tekst powyżej i skopiuj ręcznie.");
  }
}

// ---------- Tryb „Śledź zmienne" ----------

async function przygotujSledzenie(c) {
  const s = stan.sesja;
  s.krok = 0;
  s.wynikiKrokow = []; // dla każdego kroku: { ok, wpisane: {zmienna: tekst} }
  $("cw-sl-tabela").innerHTML = "";
  $("cw-sl-pytanie").hidden = false;
  $("cw-sl-pytanie").innerHTML = "⏳ Python wykonuje kod…";
  $("cw-sl-wyjscie").textContent = "";
  const slad = await stan.runner.sledz(c.kod, c.sledz);
  if (stan.sesja !== s) return;
  if (slad.przekroczonoCzas || !slad.kroki || !slad.kroki.length) {
    $("cw-sl-pytanie").textContent = "Nie udało się prześledzić tego kodu.";
    return;
  }
  s.slad = slad;
  rysujSledzenie();
}

// Rysuje tabelę: zrobione kroki + bieżący wiersz z pytaniem, podświetla bieżącą linię kodu.
function rysujSledzenie(informacja) {
  const s = stan.sesja;
  const c = s.cw;
  const kroki = s.slad.kroki;
  const koniec = s.krok >= kroki.length;

  let html = `<tr><th>Linia</th>${c.sledz.map((z) => `<th>${esc(z)}</th>`).join("")}</tr>`;
  const ostatni = Math.min(s.krok, kroki.length - 1);
  for (let i = 0; i <= ostatni; i++) {
    const k = kroki[i];
    const biezacy = i === s.krok;
    html += `<tr class="${biezacy ? "biezacy" : ""}"><td>${k.linia}</td>` + c.sledz.map((z) => {
      const zmieniona = k.zmienione.includes(z);
      if (biezacy && zmieniona) return `<td class="pytanie">❓</td>`;
      if (!(z in k.wartosci)) return `<td class="brak">–</td>`;
      if (zmieniona && s.wynikiKrokow[i]) {
        const ok = s.wynikiKrokow[i].zmienne[z];
        return `<td class="zmienione ${ok ? "ok" : "zle"}">${esc(k.wartosci[z])} ${ok ? "✔" : "✘"}</td>`;
      }
      return `<td>${esc(k.wartosci[z])}</td>`;
    }).join("") + `</tr>`;
  }
  $("cw-sl-tabela").innerHTML = html;

  // Bieżąca linia w kodzie (▶).
  const linia = koniec ? null : String(kroki[s.krok].linia);
  $("cw-kod").querySelectorAll(".linia").forEach((b) => b.classList.toggle("biezaca", b.dataset.nr === linia));

  const doTeraz = koniec ? s.slad.wyjscie : kroki[s.krok].wyjscie; // łącznie z linią, która właśnie się wykonała
  $("cw-sl-wyjscie").textContent = doTeraz.replace(/\n$/, "") || "(na razie nic)";

  if (koniec) return zakonczSledzenie();

  const k = kroki[s.krok];
  $("cw-sl-pytanie").innerHTML = `
    ${informacja || ""}
    <div><b>Krok ${s.krok + 1} z ${kroki.length}:</b> wykonała się linia ${k.linia}.
      Jaka jest teraz wartość ${k.zmienione.map((z) => `<code>${esc(z)}</code>`).join(", ")}?</div>
    ${k.zmienione.map((z) => `<label class="pole-wartosci"><code>${esc(z)} =</code>
      <input type="text" data-zmienna="${esc(z)}" autocomplete="off" autocapitalize="off" autocorrect="off" spellcheck="false"></label>`).join("")}
    <button id="cw-sl-sprawdz" class="glowny">Sprawdź krok</button>
    <button id="cw-sl-pokaz" class="poboczny pelny">Pokaż wartość</button>`;
  const pola = $("cw-sl-pytanie").querySelectorAll("input");
  pola.forEach((p) => p.addEventListener("keydown", (e) => { if (e.key === "Enter") sprawdzKrok(false); }));
  $("cw-sl-sprawdz").addEventListener("click", () => sprawdzKrok(false));
  $("cw-sl-pokaz").addEventListener("click", () => sprawdzKrok(true));
}

// Ocena jednego kroku. pokaz = true → „Pokaż wartość" (krok liczy się jako błędny).
function sprawdzKrok(pokaz) {
  const s = stan.sesja;
  const k = s.slad.kroki[s.krok];
  const zmienne = {};
  for (const pole of $("cw-sl-pytanie").querySelectorAll("input")) {
    zmienne[pole.dataset.zmienna] = !pokaz && porownajWartosc(pole.value, k.wartosci[pole.dataset.zmienna]);
  }
  if (!pokaz && Object.keys(zmienne).some((z) => !$("cw-sl-pytanie").querySelector(`input[data-zmienna="${z}"]`).value.trim())) {
    $("cw-sl-pytanie").querySelector("input").focus();
    return;
  }
  const ok = Object.values(zmienne).every(Boolean);
  s.wynikiKrokow[s.krok] = { ok, zmienne };
  s.krok++;
  const info = ok ? `<p class="info-kroku ok">✔ Dobrze!</p>`
    : `<p class="info-kroku zle">${pokaz ? "👀" : "✘"} Było: ${k.zmienione.map((z) => `<code>${esc(z)} = ${esc(k.wartosci[z])}</code>`).join(", ")}</p>`;
  rysujSledzenie(info);
  const pierwsze = $("cw-sl-pytanie").querySelector("input");
  if (pierwsze) pierwsze.focus({ preventScroll: true });
}

function zakonczSledzenie() {
  const s = stan.sesja;
  const ile = s.slad.kroki.length;
  const trafione = s.wynikiKrokow.filter((w) => w && w.ok).length;
  const poprawnie = trafione === ile;
  $("cw-sl-pytanie").innerHTML = "";
  $("cw-sl-blok").hidden = false;
  const html = `<div class="werdykt ${poprawnie ? "ok" : trafione >= ile / 2 ? "czesciowo" : "zle"}">
      ${poprawnie ? "✔ Wszystkie kroki dobrze!" : `Trafione kroki: ${trafione} z ${ile}`}
      <span class="maly">${poprawnie ? "Śledzisz kod jak Python." : "Zobacz w tabeli kroki z ✘ — tam warto wrócić."}</span></div>
    ${s.slad.blad ? `<div class="pulapka">Kod zakończył się błędem <b>${esc(s.slad.blad)}</b>.</div>` : ""}`;
  zapiszIPokaz(poprawnie, html, { kroki_ok: trafione, kroki: ile });
  $("cw-sl-blok").hidden = false; // tabela zostaje widoczna nad wynikiem
  $("cw-sl-pytanie").hidden = true;
}

// ---------- Ustawienia ----------

function pokazUstawienia() {
  const u = stan.ustawienia;
  $("ust-klucz").value = u.kluczApi;
  $("ust-klucz").type = "password";
  $("ust-pokaz").checked = false;
  const znany = MODELE.some((m) => m.id === u.model);
  $("ust-model").value = znany ? u.model : "";
  $("ust-model-inny").value = znany ? "" : u.model;
  $("ust-wynik").textContent = u.maKlucz() ? "Klucz zapisany na tym urządzeniu." : "Brak klucza.";
  pokazEkran("ustawienia");
}

function odczytajFormularz() {
  const u = stan.ustawienia;
  u.kluczApi = $("ust-klucz").value.trim();
  u.model = $("ust-model-inny").value.trim() || $("ust-model").value || MODELE[0].id;
}

function zapiszUstawienia() {
  odczytajFormularz();
  stan.ustawienia.zapisz();
  $("ust-wynik").textContent = "✔ Zapisano.";
}

async function testujUstawienia() {
  odczytajFormularz();
  if (!stan.ustawienia.maKlucz()) { $("ust-wynik").textContent = "Najpierw wklej klucz."; return; }
  $("ust-wynik").textContent = "Łączę się…";
  try {
    const odp = await testujPolaczenie(stan.ustawienia);
    stan.ustawienia.zapisz();
    $("ust-wynik").textContent = `✔ Działa (model odpowiedział: „${odp}”). Zapisano.`;
  } catch (e) {
    $("ust-wynik").textContent = "✘ " + e.message;
  }
}

// ---------- Nawigacja między ćwiczeniami ----------

function dalej() {
  if (stan.indeks + 1 < stan.lista.length) {
    stan.indeks++;
    pokazCwiczenie();
  } else if (stan.temat === POWTORKI) {
    pokazKoniecPowtorek();
  } else {
    pokazKoniecTematu();
  }
}

// ---------- Powtórki ----------

// Id ćwiczeń na dziś (tylko te, które nadal istnieją w pliku ćwiczeń).
function powtorkiNaDzis() {
  return naDzis(stan.magazyn.dane.powtorki, dzisiaj()).filter((id) => stan.cwiczenia.some((c) => c.id === id));
}

function odswiezKafelPowtorek() {
  const ile = powtorkiNaDzis().length;
  $("kafel-powtorki").hidden = ile === 0;
  $("kafel-powtorki").innerHTML = `🔁 Powtórki na dziś: ${ile}
    <span class="maly">${ile > MAKS_W_SESJI ? `Sesja po ${MAKS_W_SESJI} ćwiczeń · ` : ""}dotknij, żeby zacząć</span>`;
  const nast = najblizszyTermin(stan.magazyn.dane.powtorki, dzisiaj());
  $("info-powtorki").hidden = ile > 0 || !nast;
  if (nast) $("info-powtorki").textContent = `🔁 Następne powtórki: ${kiedySlownie(nast.termin, dzisiaj())} (${nast.ile}).`;
}

function startPowtorek() {
  const ids = powtorkiNaDzis().slice(0, MAKS_W_SESJI);
  if (!ids.length) return pokazTematy();
  stan.temat = POWTORKI;
  stan.lista = ids.map((id) => stan.cwiczenia.find((c) => c.id === id));
  stan.indeks = 0;
  stan.sesjaPowtorek = { poprawne: 0, wszystkie: 0 };
  pokazCwiczenie();
}

// Krótka informacja pod wynikiem: kiedy ćwiczenie wróci albo przycisk ⭐.
function infoOPowtorce(slaba, wpis) {
  if (slaba) return `<p class="opis maly gwiazdka">🔁 To ćwiczenie wróci w powtórkach jutro.</p>`;
  if (wpis && wpis.opanowane) return `<p class="opis maly gwiazdka">✅ Opanowane — znika z powtórek.</p>`;
  if (wpis && stan.temat === POWTORKI) return `<p class="opis maly gwiazdka">🔁 Następna powtórka: ${kiedySlownie(wpis.termin, dzisiaj())}.</p>`;
  if (wpis) return "";
  return `<button id="cw-do-powtorek" class="poboczny pelny gwiazdka">⭐ Do powtórek (było trudne)</button>`;
}

function pokazKoniecPowtorek() {
  const sp = stan.sesjaPowtorek || { poprawne: 0, wszystkie: 0 };
  stan.sesjaPowtorek = null;
  const zostalo = powtorkiNaDzis().length;
  const nast = najblizszyTermin(stan.magazyn.dane.powtorki, dzisiaj());
  $("koniec-tytul").textContent = "Powtórki zrobione 🎉";
  $("koniec-podsumowanie").textContent = `Poprawnie za pierwszym razem: ${sp.poprawne} z ${sp.wszystkie}. ` +
    (zostalo ? `Na dziś zostało jeszcze ${zostalo}.` :
      nast ? `Następne powtórki: ${kiedySlownie(nast.termin, dzisiaj())} (${nast.ile}).` : "Brak kolejnych powtórek.");
  $("koniec-nastepny").hidden = zostalo === 0;
  $("koniec-poziom-wyzej").hidden = true;
  $("koniec-nastepny").textContent = "Kolejne powtórki";
  pokazEkran("koniec");
}

function pokazKoniecTematu() {
  $("koniec-tytul").textContent = "Temat ukończony 🎉";
  $("koniec-nastepny").textContent = "Następny temat";
  const ostatnie = stan.magazyn.ostatnieWyniki();
  const dobre = stan.lista.filter((c) => ostatnie[c.id] && ostatnie[c.id].poprawnie).length;
  $("koniec-podsumowanie").textContent = `${nazwaTematu(stan.temat)}: poprawnie ${dobre} z ${stan.lista.length}.` +
    (dobre < stan.lista.length ? " Błędne ćwiczenia możesz powtórzyć, wchodząc w temat jeszcze raz." : "");
  const tematy = tematyTrybu();
  const i = tematy.findIndex((t) => t.id === stan.temat);
  $("koniec-nastepny").hidden = i + 1 >= tematy.length;
  // Wybrany konkretny poziom, a ten temat ma ćwiczenia poziom wyżej → zaproponuj je (nic nie blokujemy).
  const wyzej = stan.poziom && stan.poziom < 3 && cwiczeniaTematu(stan.temat, stan.tryb, stan.poziom + 1).length > 0;
  $("koniec-poziom-wyzej").hidden = !wyzej;
  if (wyzej) $("koniec-poziom-wyzej").textContent = `Ten temat poziom wyżej: ${kropki(stan.poziom + 1)} ${POZIOMY[stan.poziom + 1]}`;
  pokazEkran("koniec");
}

function tematPoziomWyzej() {
  stan.poziom += 1;
  stan.magazyn.ustawPoziom(stan.poziom);
  wejdzWTemat(stan.temat);
}

function nastepnyTemat() {
  const tematy = tematyTrybu();
  const i = tematy.findIndex((t) => t.id === stan.temat);
  if (i + 1 < tematy.length) wejdzWTemat(tematy[i + 1].id);
}

// ---------- Statystyki ----------

function pokazStatystyki() {
  const ostatnie = stan.magazyn.ostatnieWyniki();
  $("stat-tematy").innerHTML = Object.entries(TRYBY).map(([tryb, info]) =>
    `<p class="etykieta">${esc(info.nazwa)}</p>` +
    tematyTrybu(tryb, 0).map((t) => {
      const lista = cwiczeniaTematu(t.id, tryb, 0);
      const dobre = lista.filter((c) => ostatnie[c.id] && ostatnie[c.id].poprawnie).length;
      return `<div class="stat-wiersz"><span>${esc(t.nazwa)}</span><span>${dobre}/${lista.length}</span></div>`;
    }).join("")
  ).join("");

  // Plan nauki: zadania napisane samodzielnie i z pomocą rozwiązania.
  const napisane = Object.values(stan.magazyn.dane.plan.zadania);
  $("stat-plan").innerHTML = [["⌨️ Napisane samodzielnie", "sam"], ["👀 Z pomocą rozwiązania", "z_pomoca"]].map(([opis, jak]) =>
    `<div class="stat-wiersz"><span>${opis}</span><span>${napisane.filter((w) => w.zaliczone === jak).length}/${pis.zadania.length}</span></div>`).join("");

  // Powtórki: ile w każdym pudełku, ile opanowanych.
  const pw = Object.values(stan.magazyn.dane.powtorki);
  const wPudelku = (n) => pw.filter((w) => !w.opanowane && w.pudelko === n).length;
  $("stat-powtorki").innerHTML = pw.length
    ? `<div class="pudelka">${ODSTEPY_DNI.map((dni, i) =>
        `<div class="pudelko"><b>${wPudelku(i + 1)}</b>${i + 1}. · ${dni} d</div>`).join("")}</div>
       <div class="stat-wiersz"><span>Na dziś</span><span>${powtorkiNaDzis().length}</span></div>
       <div class="stat-wiersz"><span>✅ Opanowane</span><span>${pw.filter((w) => w.opanowane).length}</span></div>`
    : `<p class="opis">Pusto — ćwiczenia z błędami trafią tu same.</p>`;

  // Ile razy każde ćwiczenie było źle — top 5.
  const bledy = {};
  for (const w of stan.magazyn.dane.wyniki) if (!w.poprawnie) bledy[w.cwiczenie] = (bledy[w.cwiczenie] || 0) + 1;
  const top = Object.entries(bledy).sort((a, b) => b[1] - a[1]).slice(0, 5);
  $("stat-mylone").innerHTML = top.length
    ? top.map(([id, ile]) => {
        const c = stan.cwiczenia.find((c) => c.id === id);
        const tryb = c ? (c.typ === "znajdz_blad" ? "🔍 " : "🔮 ") : "";
        return `<div class="stat-wiersz"><span>${tryb}${esc(c ? c.tytul : id)}</span><span>${ile}× źle</span></div>`;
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
      stan.tryb = stan.magazyn.dane.tryb;
      stan.poziom = stan.magazyn.dane.poziom || 0;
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
