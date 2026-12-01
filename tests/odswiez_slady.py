"""Przelicza wzorce na Macu: ślady śledzenia i wyniki wszystkich wariantów.

Uruchom po KAŻDEJ zmianie ćwiczeń:  python3 tests/odswiez_slady.py
Zapisuje tests/slady_wzorcowe.json i tests/wyniki_wzorcowe.json.
Test w przeglądarce (tests.html) sprawdza, czy Python w przeglądarce daje dokładnie to samo.
"""
import contextlib
import io
import json
import sys
from pathlib import Path

FOLDER = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(FOLDER / "py"))
import sledzenie  # noqa: E402
import udawane_api  # noqa: E402
import warianty   # noqa: E402

sys.modules["requests"] = udawane_api

cwiczenia = json.loads((FOLDER / "data" / "exercises.json").read_text(encoding="utf-8"))
slady = {}
for c in cwiczenia:
    if c["typ"] != "sledz":
        continue
    for nr in range(len(c["warianty"])):
        w = warianty.wypelnij_cwiczenie(c, nr)
        kroki = sledzenie.sledz(w["kod"], w["sledz"])["kroki"]
        slady[f"{c['id']}#{nr}"] = [[k["linia"], k["zmienione"], k["wartosci"]] for k in kroki]

(FOLDER / "tests" / "slady_wzorcowe.json").write_text(json.dumps(slady, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"Zapisano {len(slady)} śladów.")


def uruchom(kod):
    """Wynik kodu jako [wypisany tekst, nazwa błędu albo None] — tak samo porównuje przeglądarka."""
    bufor = io.StringIO()
    blad = None
    with contextlib.redirect_stdout(bufor):
        try:
            exec(compile(kod, "<cwiczenie>", "exec"), {"__name__": "__main__"})
        except BaseException as e:
            blad = type(e).__name__
    return [bufor.getvalue(), blad]


wyniki = {}
for c in cwiczenia:
    if c["typ"] == "sledz":
        continue
    for nr in range(len(c["warianty"])):
        w = warianty.wypelnij_cwiczenie(c, nr)
        wyniki[f"{c['id']}#{nr}"] = uruchom(w["kod"])
        if c["typ"] == "znajdz_blad":
            linie = w["kod"].split("\n")
            linie[w["linia_bledu"] - 1] = w["poprawka"]
            wyniki[f"{c['id']}#{nr}#poprawiony"] = uruchom("\n".join(linie))
(FOLDER / "tests" / "wyniki_wzorcowe.json").write_text(json.dumps(wyniki, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"Zapisano {len(wyniki)} wyników.")
