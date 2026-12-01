// storage.js — zapis postępu w pamięci przeglądarki (localStorage) + eksport/import do pliku JSON.
// Wszystko trzymamy pod jednym kluczem jako jeden obiekt JSON.

const WERSJA_DANYCH = 1;

class Magazyn {
  constructor(klucz = "trener.v1") {
    this.klucz = klucz;
    this.dane = this.wczytaj();
  }

  pusteDane() {
    return { wersja: WERSJA_DANYCH, wyniki: [], widziane_sciagawki: [], tryb: "przewidz" };
  }

  wczytaj() {
    try {
      const tekst = localStorage.getItem(this.klucz);
      if (!tekst) return this.pusteDane();
      return this.sprawdzDane(JSON.parse(tekst));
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

  ustawTryb(tryb) {
    this.dane.tryb = tryb;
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
