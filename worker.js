// worker.js — działa w tle (Web Worker), żeby zawieszony kod nie zablokował strony.
// Ładuje Pythona (Pyodide) i wykonuje pięć rodzajów zadań:
//   uruchom  — wykonaj kod ćwiczenia, odeślij wypisany tekst + ewentualny błąd,
//   wypelnij — wstaw wartości wariantu do ćwiczenia (py/warianty.py),
//   sledz    — wykonaj kod linia po linii i zapisz wartości zmiennych (py/sledzenie.py),
//   pakiety  — wczytaj biblioteki (numpy, pandas) dopiero, gdy są potrzebne,
//   ocen     — sprawdź kod napisany przez użytkownika (py/ocena_kodu.py).

const PYODIDE_URL = "https://cdn.jsdelivr.net/pyodide/v0.29.3/full/";
importScripts(PYODIDE_URL + "pyodide.js");

// Pliki Pythona z folderu py/ — te same, których używają testy na Macu.
const PLIKI_PY = ["warianty.py", "sledzenie.py", "udawane_api.py", "ocena_kodu.py"];

// Funkcja w Pythonie, która uruchamia kod ćwiczenia w czystym środowisku
// i przechwytuje wszystko, co wypisze print().
const PY_HELPER = `
import sys, io, json, traceback

def _uruchom(zrodlo):
    bufor = io.StringIO()
    stary_stdout = sys.stdout
    sys.stdout = bufor
    blad = None
    try:
        kod = compile(zrodlo, "<cwiczenie>", "exec")
        exec(kod, {"__name__": "__main__"})
    except SyntaxError as e:
        blad = {"typ": "SyntaxError", "komunikat": str(e.msg), "linia": e.lineno}
    except BaseException as e:
        linia = None
        for ramka in traceback.extract_tb(e.__traceback__):
            if ramka.filename == "<cwiczenie>":
                linia = ramka.lineno
        blad = {"typ": type(e).__name__, "komunikat": str(e), "linia": linia}
    finally:
        sys.stdout = stary_stdout
    return json.dumps({"wyjscie": bufor.getvalue(), "blad": blad})

import warianty, sledzenie, udawane_api, ocena_kodu
sys.modules["requests"] = udawane_api  # symulowane API do ćwiczeń (bez internetu)

def _wypelnij(cwiczenie_json, nr):
    return json.dumps(warianty.wypelnij_cwiczenie(json.loads(cwiczenie_json), nr), ensure_ascii=False)

def _ocen(zrodlo, zadanie_json):
    return json.dumps(ocena_kodu.ocen(zrodlo, json.loads(zadanie_json)), ensure_ascii=False)

def _sledz(zrodlo, zmienne_json):
    return json.dumps(sledzenie.sledz(zrodlo, json.loads(zmienne_json)), ensure_ascii=False)
`;

async function przygotuj() {
  const [pyodide, ...teksty] = await Promise.all([
    loadPyodide({ indexURL: PYODIDE_URL }),
    ...PLIKI_PY.map((p) => fetch("py/" + p).then((r) => { if (!r.ok) throw new Error("Brak py/" + p); return r.text(); })),
  ]);
  // Zapisujemy pliki w wirtualnym dysku Pyodide, żeby działało zwykłe "import".
  PLIKI_PY.forEach((p, i) => pyodide.FS.writeFile("/home/pyodide/" + p, teksty[i]));
  pyodide.runPython(PY_HELPER);
  return pyodide;
}

const gotowy = przygotuj().then(
  (py) => { self.postMessage({ rodzaj: "gotowy" }); return py; },
  (err) => { self.postMessage({ rodzaj: "blad_ladowania", komunikat: String(err) }); throw err; }
);

// Wywołuje funkcję Pythona po nazwie z argumentami-tekstami i zwraca odczytany JSON.
function wywolaj(pyodide, nazwa, ...argumenty) {
  const funkcja = pyodide.globals.get(nazwa);
  try { return JSON.parse(funkcja(...argumenty)); }
  finally { funkcja.destroy(); }
}

self.onmessage = async (event) => {
  const { id, zadanie } = event.data;
  try {
    const pyodide = await gotowy;
    let wynik;
    if (zadanie.rodzaj === "uruchom") wynik = wywolaj(pyodide, "_uruchom", zadanie.kod);
    else if (zadanie.rodzaj === "wypelnij") wynik = { cwiczenie: wywolaj(pyodide, "_wypelnij", JSON.stringify(zadanie.cwiczenie), zadanie.nr) };
    else if (zadanie.rodzaj === "sledz") wynik = wywolaj(pyodide, "_sledz", zadanie.kod, JSON.stringify(zadanie.zmienne));
    else if (zadanie.rodzaj === "ocen") wynik = wywolaj(pyodide, "_ocen", zadanie.kod, JSON.stringify(zadanie.zadanie));
    else if (zadanie.rodzaj === "pakiety") {
      await pyodide.loadPackage(zadanie.nazwy);
      // Import od razu: pierwszy import Pandas trwa kilka sekund i nie może zjadać limitu 5 s na kod.
      for (const nazwa of zadanie.nazwy) pyodide.runPython("import " + nazwa);
      wynik = { ok: true };
    }
    else throw new Error("Nieznane zadanie: " + zadanie.rodzaj);
    self.postMessage({ rodzaj: "wynik", id, wynik });
  } catch (err) {
    self.postMessage({ rodzaj: "wynik", id, wynik: { wyjscie: "", blad: { typ: "BladAplikacji", komunikat: String(err), linia: null } } });
  }
};
