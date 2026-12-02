// compare.js — porównuje odpowiedź użytkownika z prawdziwym wynikiem kodu.
// Ignoruje spacje na końcu linii i puste linie na końcu. Rozpoznaje przewidziany błąd (wyjątek).

// Rodzaje błędów do wyboru w aplikacji (najczęstsze u początkujących).
const RODZAJE_BLEDOW = [
  { typ: "IndexError", opis: "indeks poza listą" },
  { typ: "KeyError", opis: "brak klucza w słowniku" },
  { typ: "TypeError", opis: "zły typ, np. tekst + liczba" },
  { typ: "ValueError", opis: "zła wartość, np. int('abc')" },
  { typ: "NameError", opis: "nieznana nazwa zmiennej" },
  { typ: "ZeroDivisionError", opis: "dzielenie przez zero" },
  { typ: "AttributeError", opis: "brak takiej metody/atrybutu" },
  { typ: "SyntaxError", opis: "błąd składni" },
  { typ: "JSONDecodeError", opis: "zły tekst JSON" },
  { typ: "HTTPError", opis: "błąd odpowiedzi API (4xx/5xx)" },
];

// Zamienia tekst na listę linii: bez \r, bez spacji na końcu linii, bez pustych linii na końcu.
function normalizujLinie(tekst) {
  const linie = (tekst || "").replace(/\r\n?/g, "\n").split("\n").map((l) => l.replace(/\s+$/, ""));
  while (linie.length && linie[linie.length - 1] === "") linie.pop();
  return linie;
}

// Jeśli ostatnia linia odpowiedzi to nazwa wyjątku (np. "IndexError"), traktujemy ją jako przewidziany błąd.
function rozdzielOdpowiedz(tekst, wybranyBlad) {
  const linie = normalizujLinie(tekst);
  let blad = wybranyBlad || null;
  if (!blad && linie.length) {
    const ostatnia = linie[linie.length - 1].trim();
    if (/^[A-Za-z]*(Error|Exception)$/.test(ostatnia)) {
      blad = ostatnia;
      linie.pop();
    }
  }
  return { linie, blad };
}

// ---------- Wyrozumiałość dla pisowni ----------
// Liczy się logika, nie klawiatura telefonu. Zaliczamy: brak polskich znaków, nadmiarowe spacje
// i JEDNĄ literówkę w literach. NIE zaliczamy różnic w cyfrach, znakach i wielkości liter
// (np. 12 ≠ 120, [1,2] ≠ [1, 2], true ≠ True) — bo to właśnie są lekcje.

const OGONKI = { ą: "a", ć: "c", ę: "e", ł: "l", ń: "n", ó: "o", ś: "s", ź: "z", ż: "z",
                 Ą: "A", Ć: "C", Ę: "E", Ł: "L", Ń: "N", Ó: "O", Ś: "S", Ź: "Z", Ż: "Z" };

function bezOgonkow(tekst) {
  return tekst.replace(/[ąćęłńóśźżĄĆĘŁŃÓŚŹŻ]/g, (z) => OGONKI[z]).replace(/ {2,}/g, " ").trim();
}

// Odległość edycyjna: ile pojedynczych zmian liter dzieli dwa teksty.
function odleglosc(a, b) {
  let poprzedni = Array.from({ length: b.length + 1 }, (_, j) => j);
  for (let i = 1; i <= a.length; i++) {
    const biezacy = [i];
    for (let j = 1; j <= b.length; j++)
      biezacy[j] = Math.min(poprzedni[j] + 1, biezacy[j - 1] + 1, poprzedni[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
    poprzedni = biezacy;
  }
  return poprzedni[b.length];
}

// "dokladnie" | "pisownia" (ogonki/spacje) | "literowka" (jedna litera) | null (różne).
function porownajLinie(twoja, prawdziwa) {
  if (twoja === prawdziwa) return "dokladnie";
  const a = bezOgonkow(twoja), b = bezOgonkow(prawdziwa);
  if (a === b) return "pisownia";
  const bezLiter = (t) => t.replace(/[a-zA-Z]/g, "");
  const tylkoWielkoscLiter = a.toLowerCase() === b.toLowerCase();
  if (b.length >= 5 && !tylkoWielkoscLiter && bezLiter(a) === bezLiter(b) && odleglosc(a, b) <= 1) return "literowka";
  return null;
}

// Zestawia linie odpowiedzi z prawdziwymi tak, jak robią to narzędzia do porównywania tekstu:
// najpierw szuka najdłuższego wspólnego ciągu linii (te są ✔), a resztę ustawia obok siebie.
// Dzięki temu brakująca linia na początku nie psuje oceny wszystkich kolejnych.
function dopasujLinie(twoje, prawdziwe) {
  const n = twoje.length, m = prawdziwe.length;
  const d = Array.from({ length: n + 1 }, () => Array(m + 1).fill(0));
  for (let i = n - 1; i >= 0; i--)
    for (let j = m - 1; j >= 0; j--)
      d[i][j] = porownajLinie(twoje[i], prawdziwe[j]) ? d[i + 1][j + 1] + 1 : Math.max(d[i + 1][j], d[i][j + 1]);

  const wiersze = [];
  let i = 0, j = 0, zaTwoje = [], zaPrawdziwe = [];
  const oproznij = () => { // niedopasowane kawałki z obu stron — obok siebie
    for (let k = 0; k < Math.max(zaTwoje.length, zaPrawdziwe.length); k++)
      wiersze.push({ twoja: zaTwoje[k] ?? null, prawdziwa: zaPrawdziwe[k] ?? null, zgodna: false });
    zaTwoje = []; zaPrawdziwe = [];
  };
  while (i < n && j < m) {
    const zgodnosc = porownajLinie(twoje[i], prawdziwe[j]);
    if (zgodnosc) {
      oproznij();
      wiersze.push({ twoja: twoje[i], prawdziwa: prawdziwe[j], zgodna: true, drobna: zgodnosc === "dokladnie" ? null : zgodnosc });
      i++; j++;
    }
    else if (d[i + 1][j] >= d[i][j + 1]) zaTwoje.push(twoje[i++]);
    else zaPrawdziwe.push(prawdziwe[j++]);
  }
  while (i < n) zaTwoje.push(twoje[i++]);
  while (j < m) zaPrawdziwe.push(prawdziwe[j++]);
  oproznij();
  return wiersze.map((w, k) => ({ nr: k + 1, ...w }));
}

// Główna funkcja. odpowiedz = { tekst, blad }, wynik = { wyjscie, blad, przekroczonoCzas }.
// Zwraca { poprawnie, roznice: [{ nr, twoja, prawdziwa, zgodna }], bladOk, bladPrawdziwy, bladTwoj }.
function porownaj(odpowiedz, wynik) {
  const twoja = rozdzielOdpowiedz(odpowiedz.tekst, odpowiedz.blad);
  const prawdziwe = normalizujLinie(wynik.wyjscie);
  const bladPrawdziwy = wynik.blad ? wynik.blad.typ : null;

  const roznice = dopasujLinie(twoja.linie, prawdziwe);
  const wyjscieOk = roznice.every((r) => r.zgodna);
  const bladOk = (twoja.blad || null) === bladPrawdziwy;

  return {
    poprawnie: !wynik.przekroczonoCzas && wyjscieOk && bladOk,
    roznice,
    bladOk,
    bladPrawdziwy,
    bladTwoj: twoja.blad || null,
    drobne: roznice.filter((r) => r.drobna),                     // zaliczone mimo drobnej różnicy w pisowni
    // linie różniące się TYLKO wielkością liter (np. koniec / Koniec) — do konkretnej podpowiedzi
    wielkoscLiter: roznice.filter((r) => !r.zgodna && r.twoja !== null && r.prawdziwa !== null &&
      bezOgonkow(r.twoja).toLowerCase() === bezOgonkow(r.prawdziwa).toLowerCase()).length,
    brakuje: roznice.filter((r) => r.twoja === null).length,    // linie, których nie wpisano
    nadmiar: roznice.filter((r) => r.prawdziwa === null).length, // linie wpisane, a niewypisywane
  };
}

// ---------- Tryb „Znajdź błąd" ----------

// Kod ćwiczenia z podmienioną błędną linią — z niego liczymy oczekiwany wynik.
function kodPoprawiony(cw) {
  const linie = cw.kod.split("\n");
  linie[cw.linia_bledu - 1] = cw.poprawka;
  return linie.join("\n");
}

// odpowiedz = { linia: numer wskazanej linii, rodzaj: id rodzaju błędu }.
function ocenBlad(odpowiedz, cw) {
  const liniaOk = Number(odpowiedz.linia) === cw.linia_bledu;
  const rodzajOk = odpowiedz.rodzaj === cw.rodzaj;
  return { poprawnie: liniaOk && rodzajOk, liniaOk, rodzajOk };
}

// ---------- Tryb „Śledź zmienne" ----------

// Ujednolica zapis wartości: bez spacji, ' zamiast ", przecinek dziesiętny → kropka, True/False/None.
function normalizujWartosc(tekst) {
  let t = String(tekst).trim();
  if (/^-?\d+,\d+$/.test(t)) t = t.replace(",", ".");
  t = t.replace(/"/g, "'").replace(/\s+/g, "");
  if (/^(true|false|none)$/i.test(t)) t = t[0].toUpperCase() + t.slice(1).toLowerCase();
  return t;
}

// wpisane — to, co wpisał użytkownik; repr — wartość z Pythona (np. "'ok'", "[1, 2]", "2.5").
function porownajWartosc(wpisane, repr) {
  const a = normalizujWartosc(wpisane);
  const b = normalizujWartosc(repr);
  if (!a) return false;
  if (a === b) return true;
  // Tekst w cudzysłowach: można bez cudzysłowów (ok = 'ok') i z drobną różnicą w pisowni ('zaleglosc' = 'zaległość').
  const r = String(repr).trim();
  if (/^'.*'$/.test(r)) {
    const wpisany = String(wpisane).trim().replace(/^["']|["']$/g, "");
    if (porownajLinie(wpisany, r.slice(1, -1))) return true;
  }
  // Liczby: 2.50 = 2.5, ale 3 ≠ 3.0 (int i float to w Pythonie różne typy).
  const liczba = /^-?\d+(\.\d+)?$/;
  if (liczba.test(a) && liczba.test(b) && a.includes(".") === b.includes(".")) return Number(a) === Number(b);
  return false;
}

// Pozwala użyć pliku także w testach Node (jeśli kiedyś będą potrzebne).
if (typeof module !== "undefined") module.exports = { normalizujLinie, rozdzielOdpowiedz, porownaj, kodPoprawiony, ocenBlad, porownajWartosc, RODZAJE_BLEDOW };
