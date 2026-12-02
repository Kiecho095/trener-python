"""Warianty 4 i 5 dla starszych ćwiczeń (te z etapów 1–6 miały po 3).

Uruchomienie:  python3 narzedzia/warianty_dodatkowe.py data/exercises.json
Można puszczać wielokrotnie: warianty 4–5 są zawsze ustawiane od nowa (pierwsze 3 zostają bez zmian).
ZMIANY — drobne poprawki treści potrzebne, żeby nowe warianty miały sens (np. nowy parametr w kodzie).
"""
import json
import sys

PLIK = sys.argv[1]


def w(**k):
    return k


DODATKI = {
    # ---------- START ----------
    "start-01": [w(a="Faktura nr 7", b="Do zapłaty: 120 zł"), w(a="Stan licznika", b="Gaz: 345 m3")],
    "start-02": [w(n="saldo", w="-50"), w(n="pietro", w="3")],
    "start-03": [w(a="7", b="12"), w(a="250", b="0")],
    "blad-start-01": [w(n="lokal", w="A3", etyk="Lokal", zle="lokl", co="numer lokalu"),
                      w(n="termin", w="10 dni", etyk="Termin", zle="Termin", co="termin płatności")],
    "blad-start-02": [w(s="1200", n="1265", zla="nowy"), w(s="45", n="47", zla="stary")],

    # ---------- TYPY ----------
    "typy-01": [w(c="2.5", i="4", typ="float", opis="liczba z kropką, [[float]]"),
                w(c="15", i="2", typ="int", opis="liczba całkowita, [[int]]")],
    "typy-02": [w(a="1", b="5"), w(a="45", b="10")],
    "typy-03": [w(f="15", o="4"), w(f="13", o="2")],
    "blad-typy-01": [w(a="1200", b="350"), w(a="45", b="5")],
    "blad-typy-02": [w(suma="45", ile="6"), w(suma="70", ile="4")],
    "wyj-typy-01": [w(n="400", v="0.23"), w(n="80", v="0.05")],
    "wyj-typy-02": [w(k="100", o="3"), w(k="730", o="4")],
    "sl-typy-01": [w(a="1", b="9"), w(a="6", b="6")],

    # ---------- IF ----------
    "if-01": [w(o="180", p="200"), w(o="400", p="350")],
    "if-02": [w(n="7"), w(n="21")],
    "if-03": [w(z="90", lo="40", hi="75"), w(z="500", lo="150", hi="300")],
    "blad-if-01": [w(p="100"), w(p="50")],
    "blad-if-02": [w(n="7"), w(n="21")],
    "wyj-if-01": [w(s="0"), w(s="-300")],
    "wyj-if-02": [w(z="121", s="100"), w(z="60", s="50")],
    "sl-if-01": [w(s="0"), w(s="-200")],

    # ---------- PĘTLE ----------
    "petle-01": [w(lista='"Iwona", "Adam", "Ida"'), w(lista='"Tomasz", "Ewa"')],
    "petle-02": [w(a="3", b="6"), w(a="5", b="7")],
    "petle-03": [w(x="1", y="2", z="3"), w(x="40", y="30", z="20")],
    "blad-petle-01": [w(k="5"), w(k="6")],
    "blad-petle-02": [w(x="2", y="4", z="6"), w(x="100", y="10", z="1")],
    "wyj-petle-01": [w(lista="5, 6, 7"), w(lista="30, 31")],
    "wyj-petle-02": [w(lista="0, 0, 5"), w(lista="12, 15, 0, 18")],
    "sl-petle-01": [w(lista="3, 3, 4"), w(lista="50, 25, 5")],
    "sl-petle-02": [w(a="2", n="5"), w(a="3", n="6")],

    # ---------- LISTY ----------
    "listy-01": [w(lista='"prąd", "woda", "gaz", "ciepło"'), w(lista='"M1", "M2"')],
    "listy-02": [w(lista="1, 2, 3, 4, 5"), w(lista="250, 260")],
    "listy-03": [w(lista="100, 200", x="300"), w(lista="4, 5, 6", x="7")],
    "blad-listy-01": [w(lista="42, 43, 44"), w(lista="1500, 1600")],
    "blad-listy-02": [w(lista="100, 200", x="300"), w(lista="8, 9, 10", x="11")],
    "wyj-listy-01": [w(lista="15, 25", x="35"), w(lista="700, 800, 900", x="1000")],
    "wyj-listy-02": [w(lista="60, 70, 80", p="75"), w(lista="1, 100, 10, 1000", p="100")],
    "sl-listy-01": [w(lista="15, 4, 22", p="10"), w(lista="1, 2, 3, 4", p="2")],
    "sl-listy-02": [w(lista="0, 0", x="1"), w(lista="100, 200", x="300")],

    # ---------- SŁOWNIKI ----------
    "slowniki-01": [w(imie="Ewa", lokal="30"), w(imie="Marek", lokal="5")],
    "slowniki-02": [w(k="termin", w="14", brak="kod"), w(k="kurs", w="5.12", brak="waluta")],
    "slowniki-03": [w(k1="cieplo", k2="woda", k3="gaz", zly="Cieplo", a="45", b="12.5", c="3.2"),
                    w(k1="woda", k2="prad", k3="gaz", zly="WODA", a="13", b="1.1", c="3.5")],
    "blad-slowniki-01": [w(k="cieplo", k2="gaz", zly="Cieplo", a="45", b="3.2", nazwa="ciepło"),
                         w(k="smieci", k2="woda", zly="Smieci", a="36", b="12.5", nazwa="śmieci")],
    "blad-slowniki-02": [w(k="termin", w="14"), w(k="limit", w="300")],
    "wyj-slowniki-01": [w(imie="Ewa", l="7", t="601301401"), w(imie="Marek", l="30", t="512612712")],
    "wyj-slowniki-02": [w(sw="11", sg="4", zw="5", zg="20"), w(sw="14", sg="2.5", zw="3", zg="40")],
    "sl-slowniki-01": [w(w="12", g="0", d="8"), w(w="300", g="120", d="20")],
    "sl-slowniki-02": [w(lista='"gaz", "prad", "woda"'), w(lista='"woda", "woda", "gaz"')],

    # ---------- FUNKCJE ----------
    "funkcje-01": [w(a="12", b="5"), w(a="3", b="15")],
    "funkcje-02": [w(k="1000"), w(k="40")],
    "funkcje-03": [w(a="7", b="0"), w(a="100", b="50")],
    "blad-funkcje-01": [w(n="1000"), w(n="80")],
    "blad-funkcje-02": [w(a="5", b="7"), w(a="12", b="2")],
    "wyj-funkcje-01": [w(n="1000", v2="0.08"), w(n="80", v2="0.05")],
    "wyj-funkcje-02": [w(n1="21", s1="-120", n2="22", s2="-5"), w(n1="5", s1="0", n2="6", s2="40")],
    "sl-funkcje-01": [w(n="7"), w(n="25")],

    # ---------- WYJĄTKI ----------
    "wyjatki-01": [w(a="99", b="0", msg="Brak lokatorów"), w(a="30", b="3", msg="Nie dziel przez zero")],
    "wyjatki-02": [w(lista='"7", "8", "?"'), w(lista='"brak", "200", "210"')],
    "wyjatki-03": [w(a="12", b="8", c="4"), w(a="500", b="250", c="100")],
    "blad-wyjatki-01": [w(s="300", n="5"), w(s="45", n="2")],
    "blad-wyjatki-02": [w(lista='"9", "brak", "11"'), w(lista='"x", "1", "2"')],
    "wyj-wyjatki-01": [w(txt="3,75"), w(txt="42")],
    "wyj-wyjatki-02": [w(w="9", g="150", brak="prad"), w(w="60", g="20", brak="internet")],
    "sl-wyjatki-01": [w(lista='"b/d", "3", "15"'), w(lista='"20", "30", "x"')],

    # ---------- ŻYCIE ----------
    "blad-zycie-01": [w(lista="10, 20, 30, 40, 50"), w(lista="75, 25")],
    "blad-zycie-02": [w(n1="31", s1="-100", n2="32", s2="20", n3="33", s3="-40"),
                      w(n1="41", s1="0", n2="42", s2="-10", n3="43", s3="5")],
    "blad-zycie-03": [w(lista="0, 5, 12"), w(lista="1000, 1010, 1030, 1045, 1050")],
    "blad-zycie-04": [w(a="250.00", b="49.99"), w(a="12.30", b="7.70")],
    "wyj-zycie-01": [w(lista="0, 12, 30"), w(lista="500, 505, 512, 530")],
    "wyj-zycie-02": [w(n1="21", s1="-120", n2="22", s2="-80"), w(n1="5", s1="0", n2="6", s2="25")],
    "sl-zycie-01": [w(lista="10, 15, 21"), w(lista="0, 7, 7, 12")],
    "sl-zycie-02": [w(n1="21", s1="-120", n2="22", s2="-80"), w(n1="5", s1="25", n2="6", s2="0")],

    # ---------- F-STRINGI ----------
    "fstr-01": [w(l="30", k="99.99"), w(l="5", k="0")],
    "fstr-02": [w(k="1234.5"), w(k="10")],
    "blad-fstr-01": [w(imie="Ewa", s="35"), w(imie="Marek", s="-210")],
    "blad-fstr-02": [w(n="1000"), w(n="12.5")],
    "wyj-fstr-01": [w(imie="Ewa", l="7", d="30"), w(imie="Marek", l="30", d="5")],
    "sl-fstr-01": [w(lista="5, 6"), w(lista="100, 200, 300")],

    # ---------- SKŁADANE ----------
    "skl-01": [w(lista="1, 2, 3", m="5"), w(lista="100, 50", m="3")],
    "skl-02": [w(lista="0, -1, 5, 6"), w(lista="8, 0, 10")],
    "blad-skl-01": [w(lista="-100, 50"), w(lista="0, -7, -8, 9")],
    "blad-skl-02": [w(lista="1000, 300"), w(lista="12.5, 7")],
    "wyj-skl-01": [w(lista='"Iwona", "Adam"'), w(lista='"Tomasz", "Ida", "Ewa"')],
    "sl-skl-01": [w(lista="100, 50, 75", p="60"), w(lista="4, 4, 5", p="4")],

    # ---------- KLASY ----------
    "kl-01": [w(nr="7", s="35"), w(nr="30", s="-210")],
    "kl-02": [w(a="1000", b="1010", c="1030"), w(a="5", b="5", c="9")],
    "blad-kl-01": [w(imie="Ewa"), w(imie="Marek")],
    "blad-kl-02": [w(a="200", b="1"), w(a="15", b="15")],
    "wyj-kl-01": [w(n="400", v="0.23"), w(n="80", v="0.05")],

    # ---------- JSON ----------
    "js-01": [w(l="7", s="35"), w(l="30", s="-210")],
    "js-02": [w(l="7", ok="False"), w(l="30", ok="True")],
    "blad-js-01": [w(k="4.52"), w(k="0.37")],
    "blad-js-02": [w(a="7", b="8"), w(a="30", b="31")],
    "wyj-js-01": [w(a="1", b="2", c="3"), w(a="250", b="250", c="0")],
    "sl-js-01": [w(w="0", g="12"), w(w="35", g="7")],

    # ---------- DATY ----------
    "dt-01": [w(r="2026", m="3", d="28", n="7"), w(r="2027", m="12", d="30", n="2")],
    "dt-02": [w(r1="2026", m1="4", d1="1", r2="2026", m2="4", d2="30"),
              w(r1="2026", m1="12", d1="24", r2="2027", m2="1", d2="6")],
    "blad-dt-01": [w(r="2026", m="9", d="5", d2="25"), w(r="2026", m="11", d="1", d2="2")],
    "blad-dt-02": [w(r="2026", m="7", d="4"), w(r="2027", m="2", d="28")],
    "wyj-dt-01": [w(r="2026", m="4", d="15", m2="4", d2="15"), w(r="2026", m="10", d="25", m2="11", d2="2")],
    "sl-dt-01": [w(r="2026", m1="1", d1="1", m2="1", d2="15"), w(r="2026", m1="9", d1="10", m2="12", d2="10")],

    # ---------- CSV ----------
    "csv-01": [w(a="M1", x="310", b="M2", y="0.5"), w(a="A3", x="99", b="B12", y="100")],
    "csv-02": [w(a="1", b="1"), w(a="250", b="50")],
    "blad-csv-01": [w(a="C7", x="300"), w(a="M4", x="0.5")],
    "blad-csv-02": [w(a="1", b="2"), w(a="300", b="25")],
    "wyj-csv-01": [w(a="M", x="0.5", b="N", y="1.25"), w(a="A3", x="210", b="B1", y="90")],
    "sl-csv-01": [w(a="1", b="1"), w(a="300", b="25")],

    # ---------- API ----------
    "api-01": [w(w="GBP"), w(w="NOK")],
    "api-02": [w(nr="7"), w(nr="50")],
    "blad-api-01": [w(w="CHF"), w(w="CZK")],
    "blad-api-02": [w(nr="7"), w(nr="30")],
    "wyj-api-01": [w(b="4"), w(b="5")],
    "sl-api-01": [w(w="GBP", k="20"), w(w="CZK", k="1000")],

    # ---------- SKRYPTY ----------
    "blad-skr-01": [w(sw="11", sg="3.5", aw="3", ag="20", bw="5", bg="15"),
                    w(sw="14", sg="2.8", aw="1", ag="0", bw="6", bg="40")],
    "wyj-skr-01": [w(sw="11", sg="3.5", aw="3", ag="20", bw="5", bg="15"),
                   w(sw="14", sg="2.8", aw="1", ag="0", bw="6", bg="40")],
    "blad-skr-02": [w(r="2026", m="4", d="28", i1="Ewa", t1="30", k1="900", i2="Marek", t2="20", k2="1300"),
                    w(r="2026", m="11", d="15", i1="Iwona", t1="10", k1="650", i2="Adam", t2="25", k2="1450")],
    "wyj-skr-02": [w(r="2026", m="4", d="28", i1="Ewa", t1="30", k1="900", i2="Marek", t2="20", k2="1300"),
                   w(r="2026", m="11", d="15", i1="Iwona", t1="10", k1="650", i2="Adam", t2="25", k2="1450")],
    "skr-03": [w(b1="4", b2="5"), w(b1="5", b2="9")],
}

# Zmiany treści, bez których nowe warianty nie działają.
ZMIANY = {
    # range(1, n) z n > 5 dawało ponad 10 kroków śledzenia — dodany początek zakresu {{a}}.
    "sl-petle-02": {
        "kod": "licznik = 0\nfor i in range({{a}}, {{n}}):\n    licznik = licznik + i",
        "wyjasnienie": "i = {{= ', '.join(str(i) for i in range(a, n))}}; licznik rośnie: "
                       "{{= ', '.join(str(sum(range(a, i + 1))) for i in range(a, n))}}.",
        "_dopisz_klucz": {"a": "1"},  # pierwsze 3 warianty zaczynały od 1
    },
}


# Wyjaśnienia z wpisaną na stałe tabelą danych z udawanego API — dopisane nowe pozycje (NOK, CZK, najemcy 7 i 30, budynki 4 i 5).
KURSY_STARE = "{'EUR': 4.31, 'USD': 3.98, 'CHF': 4.52, 'GBP': 5.12}"
KURSY_NOWE = "{'EUR': 4.31, 'USD': 3.98, 'CHF': 4.52, 'GBP': 5.12, 'NOK': 0.37, 'CZK': 0.17}"
ZAMIANY = {
    "api-01": [(KURSY_STARE, KURSY_NOWE)],
    "sl-api-01": [(KURSY_STARE, KURSY_NOWE)],
    "api-02": [("{12: 'Anna', 14: 'Jan', 21: 'Ola'}", "{12: 'Anna', 14: 'Jan', 21: 'Ola', 7: 'Ewa', 30: 'Marek'}"),
               ("if nr in (12, 14, 21)", "if nr in (12, 14, 21, 7, 30)")],
    "skr-03": [("{1: 70, 2: 15, 3: 85}", "{1: 70, 2: 15, 3: 85, 4: 70, 5: 75}"),
               ("{1: 2, 2: 1, 3: 2}", "{1: 2, 2: 1, 3: 2, 4: 2, 5: 1}")],
}

cwiczenia = json.load(open(PLIK, encoding="utf-8"))
po_id = {c["id"]: c for c in cwiczenia}
for id, dodatki in DODATKI.items():
    c = po_id[id]
    stare = c["warianty"][:3]
    zmiana = ZMIANY.get(id, {})
    for k, v in zmiana.get("_dopisz_klucz", {}).items():
        for s in stare:
            s.setdefault(k, v)
    for pole, tresc in zmiana.items():
        if not pole.startswith("_"):
            c[pole] = tresc
    for stary, nowy in ZAMIANY.get(id, []):
        if nowy not in c["wyjasnienie"]:
            assert stary in c["wyjasnienie"], (id, stary)
            c["wyjasnienie"] = c["wyjasnienie"].replace(stary, nowy)
    for d in dodatki:
        assert set(d) == set(stare[0]), (id, sorted(d), sorted(stare[0]))
    c["warianty"] = stare + dodatki

json.dump(cwiczenia, open(PLIK, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
ile = sum(len(c["warianty"]) for c in cwiczenia)
mniej = [c["id"] for c in cwiczenia if len(c["warianty"]) < 5]
print(f"Ustawiono warianty 4–5 dla {len(DODATKI)} ćwiczeń | wszystkich wariantów: {ile} | nadal < 5: {len(mniej)}")
