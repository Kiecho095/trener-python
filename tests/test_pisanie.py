"""Test zadań „Napisz kod" i planu: python3 tests/test_pisanie.py (wymaga numpy i pandas)."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "py"))
import numpy, pandas  # noqa: E401,F401  (muszą być wczytane przed oceną, jak w przeglądarce)
from ocena_kodu import ocen, takie_same

zadania = json.loads((ROOT / "data/pisanie.json").read_text(encoding="utf-8"))
plan = json.loads((ROOT / "data/plan.json").read_text(encoding="utf-8"))
problemy = []


def sprawdz(warunek, opis):
    if not warunek:
        problemy.append(opis)


for z in zadania:
    w = ocen(z["rozwiazanie"], z)
    sprawdz(w["zaliczone"], f"{z['id']}: wzorzec nie przechodzi: {w}")
    sprawdz(not ocen(z["start"], z)["zaliczone"], f"{z['id']}: kod startowy przechodzi")
    sprawdz(len(z["podpowiedzi"]) == 2, f"{z['id']}: muszą być 2 podpowiedzi")
    if not z["funkcja"]:
        # Program z gotowym wynikiem zamiast obliczenia nie może przejść, jeśli zadanie używa zmiennych lub działań.
        if z["podmien"] or z["wymaga"]:
            sprawdz(not ocen(f"print({w['wyjscie'].rstrip()!r})", z)["zaliczone"], f"{z['id']}: gotowy wynik by przeszedł")
    # Wpisanie na sztywno wyniku pierwszego testu nie może wystarczyć.
    ns = {}
    if z["funkcja"]:
        exec(z["rozwiazanie"], ns)
        exec(z["testy"][0].get("dane", ""), ns)
        ns["STALY"] = eval(z["testy"][0]["wywolanie"], ns)
    trafione = 0
    for t in z["testy"]:
        exec(t.get("dane", ""), ns)
        trafione += takie_same(ns["STALY"], eval(t["wywolanie"], ns))
    sprawdz(not z["funkcja"] or trafione < len(z["testy"]), f"{z['id']}: stały wynik by przeszedł")
    for pole in ("start", "rozwiazanie"):
        for linia in z[pole].splitlines():
            sprawdz(len(linia) <= 70, f"{z['id']}: za długa linia w {pole}: {linia}")
    # Przykład musi się uruchamiać.
    from io import StringIO
    stary, sys.stdout = sys.stdout, StringIO()
    try:
        exec(z["przyklad"], {})
    except Exception as e:
        problemy.append(f"{z['id']}: przykład nie działa: {e!r}")
    finally:
        sys.stdout = stary

lekcje = {t["id"] for t in json.loads((ROOT / "data/lessons.json").read_text(encoding="utf-8"))["tematy"]}
for z in zadania:
    sprawdz(not z.get("sciagawka") or z["sciagawka"] in lekcje, f"{z['id']}: brak ściągawki")

ids = [z["id"] for z in zadania]
w_planie = [i for t in plan["tygodnie"] for d in t["dni"] for i in d["zadania"]]
sprawdz(len(set(ids)) == len(ids), "powtórzone id")
sprawdz(sorted(ids) == sorted(w_planie), "zadania w planie ≠ zadania w pliku")
sprawdz([t["nr"] for t in plan["tygodnie"]] == list(range(9)), "plan: tydzień 0 i 8 tygodni")
sprawdz([len(t["dni"]) for t in plan["tygodnie"]] == [6] * 9, "plan: liczba dni")
sprawdz(ids == sorted(ids), "zadania nie po kolei")

# Zachowanie oceny przy typowych pomyłkach
z1 = next(z for z in zadania if z["id"] == "p1-01")
w = ocen("def zuzycie(stary, nowy):\n    print(nowy - stary)", z1)
sprawdz(not w["zaliczone"] and "return" in w["testy"][0]["uwaga"], "print zamiast return")
sprawdz(ocen("def zuzycie(a, b)\n    return 1", z1)["blad"]["typ"] == "SyntaxError", "SyntaxError")
sprawdz(ocen("x = 1", z1)["blad"]["typ"] == "Brak funkcji", "brak funkcji")
w = ocen("def zuzycie(a, b):\n    return a + c", z1)
b = w["testy"][0]["blad"]
sprawdz(b["typ"] == "NameError" and b["linia"] == 2 and b["po_polsku"], f"linia błędu: {w}")

# Krótkie programy
zad = {z["id"]: z for z in zadania}
sprawdz(ocen(zad["p0-06"]["start"], zad["p0-06"])["blad"]["typ"] == "Została luka", "luka")
sprawdz(ocen(zad["p0-11"]["start"], zad["p0-11"])["blad"]["typ"] == "IndentationError", "wcięcie")
sprawdz(ocen(zad["p0-07"]["start"], zad["p0-07"])["blad"]["typ"] == "TypeError", "tekst + liczba")
sprawdz("wielkość" in ocen('print("dzień dobry")', zad["p0-01"])["testy"][0]["uwaga"], "wielkość liter")
sprawdz("działanie" in ocen('print("Licznik 1")\nprint(15)', zad["p0-04"])["testy"][0]["uwaga"], "gotowa liczba")
sprawdz("zmiennej" in ocen("s = 200\nn = 248\nprint(n - s)", zad["p0-08"])["testy"][1]["uwaga"], "brak zmiennej")
sprawdz(not takie_same(True, 1) and takie_same(1, 1.0) and not takie_same("1", 1), "porównywanie typów")

print("\n".join("✘ " + p for p in problemy) or f"✔ {len(zadania)} zadań i plan: wszystko w porządku")
sys.exit(bool(problemy))
