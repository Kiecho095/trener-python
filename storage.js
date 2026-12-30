// storage.js — zapis postępu w pamięci przeglądarki (localStorage) + eksport/import do pliku JSON.
// Wszystko trzymamy pod jednym kluczem jako jeden obiekt JSON. Wymaga powtorki.js (harmonogram).

const WERSJA_DANYCH = 1;

class Magazyn {
  constructor(klucz = "trener.v1") {
    this.klucz = klucz;
    this.dane = this.wczytaj();
  }

  pusteDane() {
    return { wersja: WERSJA_DANYCH, wyniki: [], widziane_sciagawki: [], tryb: "przewidz", poziom: 0, powtorki: {}, plan: { odhaczone: [], zadania: {}, przesuniecie: 0 } };
  }

  wczytaj() {
    try {
      const tekst = localStorage.getItem(this.klucz);
      if (!tekst) return this.pusteDane();
      const obj = JSON.parse(tekst);
      const dane = this.sprawdzDane(obj);
      // Pierwsze uruchomienie po dodaniu powtórek: od razu zapisujemy to, co zbudowaliśmy z historii.
      if (!obj.powtorki) localStorage.setItem(this.klucz, JSON.stringify(dane));
      return dane;
    } catch (e) {
      console.warn("Nie udało się wczytać postępu:", e);
      return this.pusteDane();
    }
  }

  // Sprawdza, czy obiekt wygląda jak nasze dane; uzupełnia brakujące pola.
  sprawdzDane(obj) {
    if (!obj || !Array.isArray(obj.wyniki)) throw new Error("To nie jest plik postępu z Trenera.");
    return {
      wersja: obj.wersja || WERSJA_DANYCH,
      wyniki: obj.wyniki,
      widziane_sciagawki: Array.isArray(obj.widziane_sciagawki) ? obj.widziane_sciagawki : [],
      tryb: obj.tryb || "przewidz",
      poziom: [0, 1, 2, 3].includes(obj.poziom) ? obj.poziom : 0, // 0 = wszystkie poziomy
      // Dane sprzed etapu 4 nie mają powtórek — budujemy je z historii wyników.
      powtorki: obj.powtorki && typeof obj.powtorki === "object" ? obj.powtorki : powtorkiZHistorii(obj.wyniki, dzisiaj()),
      // Plan nauki: odhaczone dni i zadania „Napisz kod" ({ id: { kod, proby, zaliczone } }).
      plan: {
        odhaczone: obj.plan && Array.isArray(obj.plan.odhaczone) ? obj.plan.odhaczone : [],
        zadania: obj.plan && obj.plan.zadania && typeof obj.plan.zadania === "object" ? obj.plan.zadania : {},
        przesuniecie: obj.plan && obj.plan.przesuniecie > 0 ? Math.floor(obj.plan.przesuniecie) : 0, // o ile tygodni później
      },
    };
  }

  zapisz() {
    localStorage.setItem(this.klucz, JSON.stringify(this.dane));
  }

  // wynik = { cwiczenie, typ, poprawnie, podejscie, podpowiedzi, objasnienia_linii, czas_s }
  dodajWynik(wynik) {
    this.dane.wyniki.push({ ...wynik, data: new Date().toISOString() });
    this.zapisz();
  }

  // Po każdej odpowiedzi: słaba → pudełko 1, dobra w terminie → następne pudełko.
  aktualizujPowtorke(id, slaba, dzis = dzisiaj()) {
    const nowy = poOdpowiedzi(this.dane.powtorki[id], slaba, dzis);
    if (nowy) this.dane.powtorki[id] = nowy;
    this.zapisz();
    return nowy;
  }

  // „⭐ Do powtórek" — ręczne dodanie (powtórka jutro).
  dodajDoPowtorek(id, dzis = dzisiaj()) {
    const w = this.dane.powtorki[id];
    if (!w || w.opanowane) this.dane.powtorki[id] = { pudelko: 1, termin: dodajDni(dzis, 1) };
    this.zapisz();
  }

  ustawTryb(tryb) {
    this.dane.tryb = tryb;
    this.zapisz();
  }

  ustawPoziom(poziom) {
    this.dane.poziom = poziom;
    this.zapisz();
  }

  oznaczSciagawke(temat) {
    if (!this.dane.widziane_sciagawki.includes(temat)) {
      this.dane.widziane_sciagawki.push(temat);
      this.zapisz();
    }
  }

  widzialSciagawke(temat) {
    return this.dane.widziane_sciagawki.includes(temat);
  }

  // Ostatni wynik każdego ćwiczenia — do liczenia % w temacie.
  ostatnieWyniki() {
    const mapa = {};
    for (const w of this.dane.wyniki) mapa[w.cwiczenie] = w;
    return mapa;
  }

  eksportujTekst() {
    return JSON.stringify(this.dane, null, 2);
  }

  importujTekst(tekst) {
    this.dane = this.sprawdzDane(JSON.parse(tekst));
    this.zapisz();
  }

  wyczysc() {
    this.dane = this.pusteDane();
    localStorage.removeItem(this.klucz);
  }
}
