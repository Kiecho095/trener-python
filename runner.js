// runner.js — pośrednik między stroną a workerem (Python w tle).
// Pilnuje limitu czasu: jeśli zadanie trwa dłużej niż 5 s, worker jest zamykany i tworzony od nowa.

const LIMIT_MS = 5000;
const LIMIT_PAKIETOW_MS = 180000; // pobieranie bibliotek (Pandas ok. 8 MB) na wolnym łączu

class Runner {
  constructor(sciezkaWorkera = "worker.js") {
    this.sciezka = sciezkaWorkera;
    this.licznik = 0;
    this.kolejka = Promise.resolve(); // zadania wykonujemy po kolei, nigdy dwa naraz
    this.nowyWorker();
  }

  // Tworzy workera i obietnicę "gotowy", która spełnia się po załadowaniu Pythona.
  nowyWorker() {
    this.worker = new Worker(this.sciezka);
    this.gotowy = new Promise((ok, blad) => {
      const nasluch = (e) => {
        if (e.data.rodzaj === "gotowy") { this.worker.removeEventListener("message", nasluch); ok(); }
        if (e.data.rodzaj === "blad_ladowania") { this.worker.removeEventListener("message", nasluch); blad(new Error(e.data.komunikat)); }
      };
      this.worker.addEventListener("message", nasluch);
    });
  }

  // Uruchamia kod. Zwraca { wyjscie, blad, przekroczonoCzas }.
  async uruchom(kod) {
    const w = await this.wyslij({ rodzaj: "uruchom", kod });
    return w.przekroczonoCzas ? { wyjscie: "", blad: null, przekroczonoCzas: true } : { ...w, przekroczonoCzas: false };
  }

  // Zwraca ćwiczenie z wstawionymi wartościami wariantu nr.
  async wypelnij(cwiczenie, nr) {
    const w = await this.wyslij({ rodzaj: "wypelnij", cwiczenie, nr });
    if (!w.cwiczenie) throw new Error("Nie udało się przygotować wariantu ćwiczenia.");
    return w.cwiczenie;
  }

  // Śledzi zmienne. Zwraca { kroki, wyjscie, blad } albo { przekroczonoCzas: true }.
  sledz(kod, zmienne) {
    return this.wyslij({ rodzaj: "sledz", kod, zmienne });
  }

  // Wczytuje biblioteki (np. ["pandas"]); gdy już są, trwa to chwilę. Zwraca { ok }.
  pakiety(nazwy) {
    return this.wyslij({ rodzaj: "pakiety", nazwy }, LIMIT_PAKIETOW_MS).catch(() => ({ ok: false }));
  }

  // Sprawdza kod napisany przez użytkownika. Zwraca { zaliczone, testy, blad, wyjscie } albo { przekroczonoCzas: true }.
  ocen(kod, zadanie) {
    return this.wyslij({ rodzaj: "ocen", kod, zadanie });
  }

  wyslij(zadanie, limit = LIMIT_MS) {
    const wynik = this.kolejka.then(() => this._wyslijTeraz(zadanie, limit));
    this.kolejka = wynik.catch(() => {});
    return wynik;
  }

  async _wyslijTeraz(zadanie, limit) {
    await this.gotowy; // czas ładowania Pythona nie wlicza się do limitu
    const id = ++this.licznik;
    return new Promise((ok) => {
      const zegar = setTimeout(() => {
        this.worker.removeEventListener("message", nasluch);
        this.worker.terminate(); // przerywamy zawieszony kod
        this.nowyWorker();
        ok({ przekroczonoCzas: true });
      }, limit);
      const nasluch = (e) => {
        if (e.data.rodzaj === "wynik" && e.data.id === id) {
          clearTimeout(zegar);
          this.worker.removeEventListener("message", nasluch);
          ok(e.data.wynik);
        }
      };
      this.worker.addEventListener("message", nasluch);
      this.worker.postMessage({ id, zadanie });
    });
  }
}
