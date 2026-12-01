"""Testy treści ćwiczeń i ściągawek.

Uruchomienie:  python3 tests/test_exercises.py      (albo: pytest tests/)
Sprawdza, czy pliki JSON są kompletne i czy każdy kod działa przewidywalnie.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

FOLDER = Path(__file__).resolve().parent.parent
CWICZENIA = json.loads((FOLDER / "data" / "exercises.json").read_text(encoding="utf-8"))
LEKCJE = json.loads((FOLDER / "data" / "lessons.json").read_text(encoding="utf-8"))

WYMAGANE_POLA = ["id", "typ", "temat", "poziom", "tytul", "kod", "podpowiedzi", "linie", "wyjasnienie", "pulapka"]
ZAKAZANE = ["input(", "import random", "import time", "open(", "import urllib", "import requests", "import socket"]


def uruchom(kod):
    """Uruchamia kod w osobnym procesie Pythona (limit 5 s). Zwraca (wyjście, nazwa_błędu)."""
    wrapper = (
        "import sys\n"
        "kod = sys.stdin.read()\n"
        "try:\n"
        "    exec(compile(kod, '<cwiczenie>', 'exec'), {'__name__': '__main__'})\n"
        "except BaseException as e:\n"
        "    print('@@BLAD@@' + type(e).__name__)\n"
    )
    wynik = subprocess.run([sys.executable, "-I", "-c", wrapper], input=kod,
                           capture_output=True, text=True, timeout=5)
    return wynik.stdout


def test_pola_i_unikalne_id():
    idy = [c["id"] for c in CWICZENIA]
    assert len(idy) == len(set(idy)), "powtórzone id"
    for c in CWICZENIA:
        for pole in WYMAGANE_POLA:
            assert pole in c, f"{c.get('id')}: brak pola {pole}"
        assert c["typ"] == "przewidz", c["id"]
        assert c["poziom"] in (1, 2, 3), c["id"]
        assert len(c["podpowiedzi"]) == 2, f"{c['id']}: mają być 2 podpowiedzi"


def test_opis_kazdej_linii():
    for c in CWICZENIA:
        ile = len(c["kod"].split("\n"))
        assert sorted(c["linie"], key=int) == [str(i) for i in range(1, ile + 1)], f"{c['id']}: opisy linii nie pasują do kodu"


def test_dlugosc_linii_i_rozmiar():
    for c in CWICZENIA:
        linie = c["kod"].split("\n")
        assert 2 <= len(linie) <= 15, f"{c['id']}: {len(linie)} linii"
        for l in linie:
            assert len(l) <= 50, f"{c['id']}: za długa linia: {l}"


def test_brak_zakazanych_rzeczy():
    for c in CWICZENIA:
        for z in ZAKAZANE:
            assert z not in c["kod"], f"{c['id']}: zawiera {z}"


def test_kazdy_temat_ma_sciagawke():
    tematy_lekcji = {t["id"] for t in LEKCJE["tematy"]}
    for c in CWICZENIA:
        assert c["temat"] in tematy_lekcji, f"{c['id']}: brak ściągawki dla tematu {c['temat']}"


def test_odnosniki_do_slowniczka():
    """Każde [[pojęcie]] w tekstach musi istnieć w słowniczku."""
    slowa = LEKCJE["slowniczek"]
    teksty = [c["wyjasnienie"] for c in CWICZENIA] + [t for c in CWICZENIA for t in c["linie"].values()]
    teksty += [p for t in LEKCJE["tematy"] for p in t["punkty"]]
    for tekst in teksty:
        for klucz in re.findall(r"\[\[([^\]|]+)", tekst):
            assert klucz in slowa, f"brak w słowniczku: {klucz}"


def test_przyklady_w_sciagawkach_sa_prawdziwe():
    for t in LEKCJE["tematy"]:
        assert uruchom(t["przyklad"]).rstrip("\n") == t["wynik"], f"ściągawka {t['id']}: zły wynik przykładu"


def test_kod_dziala_i_jest_powtarzalny():
    for c in CWICZENIA:
        a = uruchom(c["kod"])
        b = uruchom(c["kod"])
        assert a == b, f"{c['id']}: różne wyniki"
        assert "@@BLAD@@SyntaxError" not in a, f"{c['id']}: błąd składni"


if __name__ == "__main__":
    # Prosty uruchamiacz bez pytest.
    testy = [(n, f) for n, f in globals().items() if n.startswith("test_")]
    oblane = 0
    for nazwa, f in testy:
        try:
            f()
            print("✔", nazwa)
        except AssertionError as e:
            oblane += 1
            print("✘", nazwa, "—", e)
    print(f"\nZaliczone: {len(testy) - oblane}, oblane: {oblane}")
    sys.exit(1 if oblane else 0)
