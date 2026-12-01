// powtorki.js — harmonogram powtórek metodą pudełek (Leitnera).
// Ćwiczenie z problemem trafia do pudełka 1 (powtórka jutro). Dobra odpowiedź w terminie → kolejne pudełko,
// zła → z powrotem do pudełka 1. Po dobrej odpowiedzi w pudełku 5 ćwiczenie jest „opanowane".
// Daty trzymamy jako tekst "RRRR-MM-DD" w czasie LOKALNYM (północ w Polsce, nie w Londynie).

const ODSTEPY_DNI = [1, 3, 7, 14, 30]; // pudełko 1 → za 1 dzień, pudełko 2 → za 3 dni, …
const MAKS_W_SESJI = 10;

function dzisiaj(teraz = new Date()) {
  const r = teraz.getFullYear();
  const m = String(teraz.getMonth() + 1).padStart(2, "0");
  const d = String(teraz.getDate()).padStart(2, "0");
  return `${r}-${m}-${d}`;
}

function dodajDni(data, ile) {
  const [r, m, d] = data.split("-").map(Number);
  return dzisiaj(new Date(r, m - 1, d + ile)); // Date sam przechodzi przez koniec miesiąca i roku
}

// Czy odpowiedź była „słaba" — wtedy ćwiczenie idzie (z powrotem) do pudełka 1.
function czySlaba(wynik) {
  return !wynik.poprawnie || wynik.podejscie === 2 || wynik.ocena === "czesciowo";
}

// Nowy stan wpisu po odpowiedzi. wpis = { pudelko, termin, opanowane? } albo undefined.
function poOdpowiedzi(wpis, slaba, dzis) {
  if (slaba) return { pudelko: 1, termin: dodajDni(dzis, ODSTEPY_DNI[0]) };
  if (!wpis || wpis.opanowane) return wpis;      // nie ma w powtórkach — nic nie robimy
  if (wpis.termin > dzis) return wpis;           // jeszcze nie pora — dobra odpowiedź nie przyspiesza
  if (wpis.pudelko >= ODSTEPY_DNI.length) return { ...wpis, opanowane: true };
  const nastepne = wpis.pudelko + 1;
  return { pudelko: nastepne, termin: dodajDni(dzis, ODSTEPY_DNI[nastepne - 1]) };
}

// Id ćwiczeń do powtórki na dziś — najpierw te, które czekają najdłużej.
function naDzis(powtorki, dzis) {
  return Object.entries(powtorki)
    .filter(([, w]) => !w.opanowane && w.termin <= dzis)
    .sort((a, b) => (a[1].termin < b[1].termin ? -1 : a[1].termin > b[1].termin ? 1 : 0))
    .map(([id]) => id);
}

// Najbliższy przyszły termin i ile ćwiczeń wtedy czeka (do komunikatu „następne powtórki: …").
function najblizszyTermin(powtorki, dzis) {
  const przyszle = Object.values(powtorki).filter((w) => !w.opanowane && w.termin > dzis).map((w) => w.termin).sort();
  if (!przyszle.length) return null;
  return { termin: przyszle[0], ile: przyszle.filter((t) => t === przyszle[0]).length };
}

// Słownie: „jutro", „za 3 dni", „1 grudnia".
function kiedySlownie(termin, dzis) {
  if (termin === dodajDni(dzis, 1)) return "jutro";
  for (let n = 2; n <= 6; n++) if (termin === dodajDni(dzis, n)) return `za ${n} dni`;
  const [r, m, d] = termin.split("-").map(Number);
  return new Date(r, m - 1, d).toLocaleDateString("pl-PL", { day: "numeric", month: "long" });
}

// Pierwsze uruchomienie po aktualizacji: ćwiczenia ze słabym ostatnim wynikiem trafiają do powtórek na dziś.
function powtorkiZHistorii(wyniki, dzis) {
  const ostatnie = {};
  for (const w of wyniki) ostatnie[w.cwiczenie] = w;
  const powtorki = {};
  for (const [id, w] of Object.entries(ostatnie)) if (czySlaba(w)) powtorki[id] = { pudelko: 1, termin: dzis };
  return powtorki;
}

if (typeof module !== "undefined") module.exports = { ODSTEPY_DNI, MAKS_W_SESJI, dzisiaj, dodajDni, czySlaba, poOdpowiedzi, naDzis, najblizszyTermin, kiedySlownie, powtorkiZHistorii };
