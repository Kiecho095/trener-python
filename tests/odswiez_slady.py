"""Przelicza wzorcowe ślady śledzenia (tests/slady_wzorcowe.json).

Uruchom po każdej zmianie ćwiczeń „Śledź zmienne”:  python3 tests/odswiez_slady.py
Test w przeglądarce (tests.html) sprawdza, czy Python w przeglądarce daje dokładnie te same kroki.
"""
import json
import sys
from pathlib import Path

FOLDER = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(FOLDER / "py"))
import sledzenie  # noqa: E402
import warianty   # noqa: E402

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
