// runner.js — pośrednik między stroną a workerem.
// Pilnuje limitu czasu: jeśli kod działa dłużej niż 5 s, worker jest zamykany i tworzony od nowa.

const LIMIT_MS = 5000;

class Runner {
  constructor(sciezkaWorkera = "worker.js") {
    this.sciezka = sciezkaWorkera;
    this.licznik = 0;
    this.kolejka = Promise.resolve(); // kody uruchamiamy po kolei, nigdy dwa naraz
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
  uruchom(kod) {
    const zadanie = this.kolejka.then(() => this._uruchomTeraz(kod));
    this.kolejka = zadanie.catch(() => {});
    return zadanie;
  }

  async _uruchomTeraz(kod) {
    await this.gotowy; // czas ładowania Pythona nie wlicza się do limitu
    const id = ++this.licznik;
    return new Promise((ok) => {
      const zegar = setTimeout(() => {
        this.worker.removeEventListener("message", nasluch);
        this.worker.terminate(); // przerywamy zawieszony kod
        this.nowyWorker();
        ok({ wyjscie: "", blad: null, przekroczonoCzas: true });
      }, LIMIT_MS);
      const nasluch = (e) => {
        if (e.data.rodzaj === "wynik" && e.data.id === id) {
          clearTimeout(zegar);
          this.worker.removeEventListener("message", nasluch);
          ok({ wyjscie: e.data.wyjscie, blad: e.data.blad, przekroczonoCzas: false });
        }
      };
      this.worker.addEventListener("message", nasluch);
      this.worker.postMessage({ id, kod });
    });
  }
}
