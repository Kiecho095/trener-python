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

// Zestawia linie odpowiedzi z prawdziwymi tak, jak robią to narzędzia do porównywania tekstu:
// najpierw szuka najdłuższego wspólnego ciągu linii (te są ✔), a resztę ustawia obok siebie.
// Dzięki temu brakująca linia na początku nie psuje oceny wszystkich kolejnych.
function dopasujLinie(twoje, prawdziwe) {
  const n = twoje.length, m = prawdziwe.length;
  const d = Array.from({ length: n + 1 }, () => Array(m + 1).fill(0));
  for (let i = n - 1; i >= 0; i--)
    for (let j = m - 1; j >= 0; j--)
      d[i][j] = twoje[i] === prawdziwe[j] ? d[i + 1][j + 1] + 1 : Math.max(d[i + 1][j], d[i][j + 1]);

  const wiersze = [];
  let i = 0, j = 0, zaTwoje = [], zaPrawdziwe = [];
  const oproznij = () => { // niedopasowane kawałki z obu stron — obok siebie
    for (let k = 0; k < Math.max(zaTwoje.length, zaPrawdziwe.length); k++)
      wiersze.push({ twoja: zaTwoje[k] ?? null, prawdziwa: zaPrawdziwe[k] ?? null, zgodna: false });
    zaTwoje = []; zaPrawdziwe = [];
  };
  while (i < n && j < m) {
    if (twoje[i] === prawdziwe[j]) { oproznij(); wiersze.push({ twoja: twoje[i], prawdziwa: prawdziwe[j], zgodna: true }); i++; j++; }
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
  if (/^'.*'$/.test(b) && `'${a}'` === b) return true; // tekst bez cudzysłowów: ok = 'ok'
  // Liczby: 2.50 = 2.5, ale 3 ≠ 3.0 (int i float to w Pythonie różne typy).
  const liczba = /^-?\d+(\.\d+)?$/;
  if (liczba.test(a) && liczba.test(b) && a.includes(".") === b.includes(".")) return Number(a) === Number(b);
  return false;
}

// Pozwala użyć pliku także w testach Node (jeśli kiedyś będą potrzebne).
if (typeof module !== "undefined") module.exports = { normalizujLinie, rozdzielOdpowiedz, porownaj, kodPoprawiony, ocenBlad, porownajWartosc, RODZAJE_BLEDOW };
