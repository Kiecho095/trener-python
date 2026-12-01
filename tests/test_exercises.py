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
POLA_BLEDU = ["cel", "linia_bledu", "poprawka", "rodzaj"]
TYPY = ("przewidz", "znajdz_blad", "wyjasnij")
BLEDY = [c for c in CWICZENIA if c["typ"] == "znajdz_blad"]


def kod_poprawiony(c):
    """Kod ćwiczenia z podmienioną błędną linią (tak samo liczy to aplikacja)."""
    linie = c["kod"].split("\n")
    linie[c["linia_bledu"] - 1] = c["poprawka"]
    return "\n".join(linie)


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
        assert c["typ"] in TYPY, c["id"]
        if c["typ"] == "znajdz_blad":
            for pole in POLA_BLEDU:
                assert pole in c, f"{c['id']}: brak pola {pole}"
        if c["typ"] == "wyjasnij":
            assert isinstance(c.get("punkty"), list) and 2 <= len(c["punkty"]) <= 4, f"{c['id']}: 2–4 punkty kluczowe"
            assert all(p.strip() for p in c["punkty"]), f"{c['id']}: pusty punkt"
            assert len(c["wyjasnienie"]) >= 30, f"{c['id']}: za krótkie wzorcowe wyjaśnienie"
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
    teksty += LEKCJE["recenzent"]["punkty"]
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


def test_bledy_jedna_linia_i_rozne_wyniki():
    rodzaje = {r["id"] for r in LEKCJE["rodzaje_bledow"]}
    for c in BLEDY:
        n = len(c["kod"].split("\n"))
        assert 1 <= c["linia_bledu"] <= n, f"{c['id']}: zła linia_bledu"
        assert c["rodzaj"] in rodzaje, f"{c['id']}: nieznany rodzaj {c['rodzaj']}"
        stara = c["kod"].split("\n")[c["linia_bledu"] - 1]
        assert stara != c["poprawka"], f"{c['id']}: poprawka taka sama jak błąd"
        assert "\n" not in c["poprawka"], f"{c['id']}: poprawka ma być jedną linią"
        poprawny = uruchom(kod_poprawiony(c))
        assert "@@BLAD@@" not in poprawny, f"{c['id']}: poprawiony kod rzuca błąd: {poprawny}"
        assert poprawny.strip(), f"{c['id']}: poprawiony kod nic nie wypisuje"
        assert uruchom(c["kod"]) != poprawny, f"{c['id']}: błąd nie zmienia wyniku"


def test_kazdy_temat_ma_cwiczenia():
    for t in LEKCJE["tematy"]:
        typy = {c["typ"] for c in CWICZENIA if c["temat"] == t["id"]}
        assert typy, f"temat {t['id']} bez ćwiczeń"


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
