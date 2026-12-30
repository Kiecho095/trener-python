"""Testy treści ćwiczeń i ściągawek — dla KAŻDEGO wariantu każdego ćwiczenia.

Uruchomienie:  python3 tests/test_exercises.py      (albo: pytest tests/)
"""
import json
import re
import subprocess
import sys
from pathlib import Path

FOLDER = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(FOLDER / "py"))
import sledzenie  # noqa: E402  (ten sam plik, którego używa aplikacja)
import udawane_api  # noqa: E402
import warianty   # noqa: E402

sys.modules["requests"] = udawane_api  # ćwiczenia z API używają symulowanego requests

SUROWE = json.loads((FOLDER / "data" / "exercises.json").read_text(encoding="utf-8"))
LEKCJE = json.loads((FOLDER / "data" / "lessons.json").read_text(encoding="utf-8"))

WYMAGANE_POLA = ["id", "typ", "temat", "poziom", "tytul", "kod", "podpowiedzi", "linie", "wyjasnienie", "pulapka", "warianty"]
POLA_TYPU = {
    "przewidz": [],
    "znajdz_blad": ["cel", "linia_bledu", "poprawka", "rodzaj"],
    "wyjasnij": ["punkty"],
    "sledz": ["sledz"],
}
ZAKAZANE = ["input(", "import random", "import time", "open(", "import urllib", "import socket"]
MAKS_KROKOW = 10
MAKS_LINII = {"skrypty": 40}  # dłuższe skrypty; pozostałe tematy do 15 linii


def wszystkie_warianty():
    """Każde ćwiczenie w każdym wariancie, już z wstawionymi wartościami."""
    for c in SUROWE:
        for nr in range(len(c["warianty"])):
            yield warianty.wypelnij_cwiczenie(c, nr)


WARIANTY = list(wszystkie_warianty())


def nazwa(c):
    return f"{c['id']} (wariant {c['wariant']})"


def kod_poprawiony(c):
    """Kod ćwiczenia z podmienioną błędną linią (tak samo liczy to aplikacja)."""
    linie = c["kod"].split("\n")
    linie[c["linia_bledu"] - 1] = c["poprawka"]
    return "\n".join(linie)


def uruchom(kod):
    """Uruchamia kod w osobnym procesie Pythona (limit 5 s). Zwraca wypisany tekst (+ znacznik błędu)."""
    wrapper = (
        "import sys\n"
        f"sys.path.insert(0, {str(FOLDER / 'py')!r})\n"
        "import udawane_api\n"
        "sys.modules['requests'] = udawane_api\n"
        "kod = sys.stdin.read()\n"
        "try:\n"
        "    exec(compile(kod, '<cwiczenie>', 'exec'), {'__name__': '__main__'})\n"
        "except BaseException as e:\n"
        "    print('@@BLAD@@' + type(e).__name__)\n"
    )
    wynik = subprocess.run([sys.executable, "-I", "-c", wrapper], input=kod,
                           capture_output=True, text=True, timeout=5)
    return wynik.stdout


# ---------- Budowa ćwiczeń ----------

def test_pola_i_unikalne_id():
    idy = [c["id"] for c in SUROWE]
    assert len(idy) == len(set(idy)), "powtórzone id"
    for c in SUROWE:
        for pole in WYMAGANE_POLA + POLA_TYPU[c["typ"]]:
            assert pole in c, f"{c['id']}: brak pola {pole}"
        assert c["poziom"] in (1, 2, 3), c["id"]
        assert len(c["podpowiedzi"]) == 2, f"{c['id']}: mają być 2 podpowiedzi"
        assert len(c["warianty"]) >= 2, f"{c['id']}: mają być co najmniej 2 warianty"
        if c["typ"] == "wyjasnij":
            assert 2 <= len(c["punkty"]) <= 4, f"{c['id']}: 2–4 punkty kluczowe"


def test_warianty_wypelnione_do_konca():
    for c in WARIANTY:
        tekst = json.dumps(c, ensure_ascii=False)
        assert "{{" not in tekst, f"{nazwa(c)}: zostało {{...}}"


def test_warianty_rozne():
    for c in SUROWE:
        kody = {warianty.wypelnij_cwiczenie(c, nr)["kod"] for nr in range(len(c["warianty"]))}
        assert len(kody) == len(c["warianty"]), f"{c['id']}: dwa warianty mają identyczny kod"


def test_opis_kazdej_linii():
    for c in WARIANTY:
        ile = len(c["kod"].split("\n"))
        assert sorted(c["linie"], key=int) == [str(i) for i in range(1, ile + 1)], f"{nazwa(c)}: opisy linii nie pasują do kodu"


def test_dlugosc_linii_i_rozmiar():
    for c in WARIANTY:
        linie = c["kod"].split("\n")
        assert 2 <= len(linie) <= MAKS_LINII.get(c["temat"], 15), f"{nazwa(c)}: {len(linie)} linii"
        for linia in linie:
            assert len(linia) <= 50, f"{nazwa(c)}: za długa linia: {linia}"


def test_brak_zakazanych_rzeczy():
    for c in WARIANTY:
        for z in ZAKAZANE:
            assert z not in c["kod"], f"{nazwa(c)}: zawiera {z}"


# ---------- Ściągawki i słowniczek ----------

def test_kazdy_temat_ma_sciagawke_i_cwiczenia():
    tematy = {t["id"] for t in LEKCJE["tematy"]}
    for c in SUROWE:
        assert c["temat"] in tematy, f"{c['id']}: brak ściągawki dla tematu {c['temat']}"
    for t in tematy:
        assert any(c["temat"] == t for c in SUROWE), f"temat {t} bez ćwiczeń"


def test_odnosniki_do_slowniczka():
    """Każde [[pojęcie]] w tekstach musi istnieć w słowniczku."""
    slowa = LEKCJE["slowniczek"]
    teksty = []
    for c in WARIANTY:
        teksty += [c["wyjasnienie"], *c["linie"].values(), *c["podpowiedzi"]]
    teksty += [p for t in LEKCJE["tematy"] for p in t["punkty"]]
    teksty += LEKCJE["recenzent"]["punkty"] + LEKCJE["sledzenie"]["punkty"]
    for tekst in teksty:
        for klucz in re.findall(r"\[\[([^\]|]+)", tekst):
            assert klucz in slowa, f"brak w słowniczku: {klucz}"


def test_przyklady_w_sciagawkach_sa_prawdziwe():
    for t in LEKCJE["tematy"]:
        assert uruchom(t["przyklad"]).rstrip("\n") == t["wynik"], f"ściągawka {t['id']}: zły wynik przykładu"
        for kod, wynik in t.get("kroki", {}).get("wiersze", []):
            pelny = (t["przyklad"] + "\n" if t["id"] == "zagniezdzone" else "") + f"print('@@', repr({kod}))"
            assert uruchom(pelny).split("@@ ")[-1].strip() == wynik, f"ściągawka {t['id']}: zły krok {kod}"


def test_slowniczek_budowa_i_przyklady():
    kategorie = {k["id"] for k in LEKCJE["kategorie_slowniczka"]}
    for klucz, h in LEKCJE["slowniczek"].items():
        assert h.get("nazwa") and h.get("opis"), f"hasło {klucz}: brak nazwy/opisu"
        assert h.get("kategoria") in kategorie, f"hasło {klucz}: nieznana kategoria {h.get('kategoria')}"
        assert ("przyklad" in h) == ("wynik" in h), f"hasło {klucz}: przykład bez wyniku (albo odwrotnie)"
        if "przyklad" in h:
            assert uruchom(h["przyklad"]).rstrip("\n") == h["wynik"], f"hasło {klucz}: przykład daje inny wynik"
    for kat in kategorie:
        assert any(h["kategoria"] == kat for h in LEKCJE["slowniczek"].values()), f"pusta kategoria {kat}"
    assert {t["typ"] for t in LEKCJE["typy_danych"]} >= {"int", "float", "str", "bool", "list", "dict", "None"}


# ---------- Działanie kodu ----------

def test_kod_dziala_i_jest_powtarzalny():
    for c in WARIANTY:
        a = uruchom(c["kod"])
        assert a == uruchom(c["kod"]), f"{nazwa(c)}: różne wyniki"
        assert "@@BLAD@@SyntaxError" not in a, f"{nazwa(c)}: błąd składni"


def test_bledy_jedna_linia_i_rozne_wyniki():
    rodzaje = {r["id"] for r in LEKCJE["rodzaje_bledow"]}
    for c in WARIANTY:
        if c["typ"] != "znajdz_blad":
            continue
        assert 1 <= c["linia_bledu"] <= len(c["kod"].split("\n")), f"{nazwa(c)}: zła linia_bledu"
        assert c["rodzaj"] in rodzaje, f"{nazwa(c)}: nieznany rodzaj {c['rodzaj']}"
        assert c["kod"].split("\n")[c["linia_bledu"] - 1] != c["poprawka"], f"{nazwa(c)}: poprawka taka sama jak błąd"
        poprawny = uruchom(kod_poprawiony(c))
        assert "@@BLAD@@" not in poprawny, f"{nazwa(c)}: poprawiony kod rzuca błąd: {poprawny}"
        assert poprawny.strip(), f"{nazwa(c)}: poprawiony kod nic nie wypisuje"
        assert uruchom(c["kod"]) != poprawny, f"{nazwa(c)}: błąd nie zmienia wyniku"


def test_sledzenie_ma_rozsadna_liczbe_krokow():
    for c in WARIANTY:
        if c["typ"] != "sledz":
            continue
        kroki = sledzenie.sledz(c["kod"], c["sledz"])["kroki"]
        assert 1 <= len(kroki) <= MAKS_KROKOW, f"{nazwa(c)}: {len(kroki)} kroków"
        widziane = {z for k in kroki for z in k["zmienione"]}
        assert widziane == set(c["sledz"]), f"{nazwa(c)}: śledzone zmienne bez kroków: {set(c['sledz']) - widziane}"


if __name__ == "__main__":
    # Prosty uruchamiacz bez pytest.
    testy = [(n, f) for n, f in globals().items() if n.startswith("test_")]
    oblane = 0
    for nazwa_testu, f in testy:
        try:
            f()
            print("✔", nazwa_testu)
        except AssertionError as e:
            oblane += 1
            print("✘", nazwa_testu, "—", e)
    print(f"\nĆwiczeń: {len(SUROWE)}, wariantów: {len(WARIANTY)}")
    print(f"Zaliczone: {len(testy) - oblane}, oblane: {oblane}")
    sys.exit(1 if oblane else 0)
