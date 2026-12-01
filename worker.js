// worker.js — działa w tle (Web Worker), żeby zawieszony kod nie zablokował strony.
// Ładuje Pythona (Pyodide), uruchamia kod ćwiczenia i odsyła: co zostało wypisane + ewentualny błąd.

const PYODIDE_URL = "https://cdn.jsdelivr.net/pyodide/v0.29.3/full/";
importScripts(PYODIDE_URL + "pyodide.js");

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
`;

async function przygotuj() {
  const pyodide = await loadPyodide({ indexURL: PYODIDE_URL });
  pyodide.runPython(PY_HELPER);
  return pyodide;
}

const gotowy = przygotuj().then(
  (py) => { self.postMessage({ rodzaj: "gotowy" }); return py; },
  (err) => { self.postMessage({ rodzaj: "blad_ladowania", komunikat: String(err) }); throw err; }
);

self.onmessage = async (event) => {
  const { id, kod } = event.data;
  try {
    const pyodide = await gotowy;
    const uruchom = pyodide.globals.get("_uruchom");
    const wynik = JSON.parse(uruchom(kod));
    uruchom.destroy();
    self.postMessage({ rodzaj: "wynik", id, ...wynik });
  } catch (err) {
    self.postMessage({ rodzaj: "wynik", id, wyjscie: "", blad: { typ: "BladAplikacji", komunikat: String(err), linia: null } });
  }
};
