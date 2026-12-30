"""Sprawdza kod napisany w trybie „Napisz kod".

Kod użytkownika i wzorcowe rozwiązanie dostają te same dane, a potem porównujemy wyniki.
Dzięki temu oczekiwanych liczb nie trzeba nigdzie wpisywać ręcznie.
"""
import ast
import io
import math
import sys
import traceback

PLIK = "<twoj kod>"


def _pandas():
    return sys.modules.get("pandas")


def _numpy():
    return sys.modules.get("numpy")


def takie_same(a, b):
    """Porównuje wyniki: liczby z małą tolerancją, tabele bez numerów wierszy."""
    pd, np = _pandas(), _numpy()
    if pd is not None and (isinstance(a, (pd.DataFrame, pd.Series)) or isinstance(b, (pd.DataFrame, pd.Series))):
        if type(a) is not type(b):
            return False
        try:
            if isinstance(a, pd.DataFrame):
                pd.testing.assert_frame_equal(a.reset_index(drop=True), b.reset_index(drop=True), check_dtype=False)
            else:
                pd.testing.assert_series_equal(a, b, check_dtype=False, check_names=False)
            return True
        except AssertionError:
            return False
    if np is not None:
        if isinstance(a, np.ndarray) or isinstance(b, np.ndarray):
            return type(a) is type(b) and takie_same(a.tolist(), b.tolist())
        a = a.item() if isinstance(a, np.generic) else a
        b = b.item() if isinstance(b, np.generic) else b
    if isinstance(a, bool) or isinstance(b, bool):
        return a is b
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        if math.isnan(a) or math.isnan(b):
            return math.isnan(a) and math.isnan(b)
        return math.isclose(a, b, rel_tol=1e-9, abs_tol=1e-6)
    if type(a) is not type(b):
        return False
    if isinstance(a, (list, tuple)):
        return len(a) == len(b) and all(takie_same(x, y) for x, y in zip(a, b))
    if isinstance(a, dict):
        return a.keys() == b.keys() and all(takie_same(a[k], b[k]) for k in a)
    return a == b


def pokaz(x):
    """Czytelny zapis wyniku na ekran."""
    pd, np = _pandas(), _numpy()
    if pd is not None and isinstance(x, pd.DataFrame):
        return x.to_string(index=False)
    if pd is not None and isinstance(x, pd.Series):
        return x.to_string()
    if np is not None and isinstance(x, np.generic):
        x = x.item()
    return repr(x)[:600]


# Komunikaty Pythona są po angielsku, więc najczęstsze tłumaczymy na „co z tym zrobić".
PO_POLSKU = {
    "IndentationError": "Problem z wcięciem. Po linii z dwukropkiem następna musi mieć 4 spacje, a zwykłe linie zaczynają się od brzegu.",
    "TabError": "Wymieszane tabulatory i spacje. Usuń wcięcie i zrób je od nowa przyciskiem ⇥.",
    "SyntaxError": "Python nie rozumie zapisu. Sprawdź tę linię i linię wyżej: nawiasy, cudzysłowy i dwukropek na końcu if, for i def.",
    "NameError": "Python nie zna tej nazwy. To literówka albo tekst bez cudzysłowu. Wielkość liter ma znaczenie.",
    "TypeError": "Mieszasz rzeczy, które do siebie nie pasują, np. tekst z liczbą, albo podajesz złą liczbę argumentów.",
    "ValueError": "Typ się zgadza, ale wartość nie, np. int(\"abc\").",
    "IndexError": "Sięgasz po element, którego na liście nie ma. Numeracja zaczyna się od 0.",
    "KeyError": "W słowniku albo tabeli nie ma takiego klucza. Sprawdź pisownię.",
    "AttributeError": "Ta rzecz nie ma takiego polecenia po kropce. Sprawdź pisownię.",
    "ZeroDivisionError": "Dzielenie przez zero.",
}


def _opis_bledu(e):
    opis = _surowy_blad(e)
    opis["po_polsku"] = PO_POLSKU.get(opis["typ"], "")
    return opis


def _surowy_blad(e):
    if isinstance(e, SyntaxError):
        return {"typ": type(e).__name__, "komunikat": str(e.msg), "linia": e.lineno}
    linia = None
    for ramka in traceback.extract_tb(e.__traceback__):
        if ramka.filename == PLIK:
            linia = ramka.lineno
    return {"typ": type(e).__name__, "komunikat": str(e), "linia": linia}


def _uwaga(wynik, oczekiwane, wypisane):
    """Podpowiedź przy najczęstszych pomyłkach początkujących."""
    if wynik is None and oczekiwane is not None:
        if wypisane:
            return "Funkcja wypisuje wynik (print), ale go nie zwraca. Użyj return."
        return "Funkcja nic nie zwraca (None). Sprawdź, czy masz return i czy nie jest za głęboko wcięty."
    if type(wynik) is not type(oczekiwane) and isinstance(wynik, str) != isinstance(oczekiwane, str):
        return "Nie zgadza się typ: jeden wynik jest tekstem, a drugi nie."
    return ""


# Elementy, których można wymagać w krótkich programach („wymaga" w zadaniu).
WYMAGANE = {
    "dzialanie": (ast.BinOp, "Wynik się zgadza, ale niech policzy go Python: wpisz działanie, a nie gotową liczbę."),
    "for": (ast.For, "Wynik się zgadza, ale użyj tu pętli for."),
}


def _podmien(drzewo, wartosci):
    """Zmienia początkowe wartości zmiennych (np. stary = 120 → 200). Zwraca nazwy, których nie znalazł."""
    brak = dict(wartosci)
    for wezel in drzewo.body:
        if isinstance(wezel, ast.Assign) and isinstance(wezel.targets[0], ast.Name) and wezel.targets[0].id in brak:
            wezel.value = ast.parse(repr(brak.pop(wezel.targets[0].id)), mode="eval").body
    ast.fix_missing_locations(drzewo)
    return list(brak)


def _wypisz(zrodlo, wartosci):
    """Uruchamia program ze zmienionymi wartościami i zwraca (wypisany tekst, błąd, brakujące zmienne)."""
    bufor, stary = io.StringIO(), sys.stdout
    blad, brak = None, []
    sys.stdout = bufor
    try:
        drzewo = ast.parse(zrodlo, PLIK)
        brak = _podmien(drzewo, wartosci)
        exec(compile(drzewo, PLIK, "exec"), {"__name__": "__main__"})
    except BaseException as e:
        blad = _opis_bledu(e)
    finally:
        sys.stdout = stary
    return bufor.getvalue(), blad, brak


def _linie(tekst):
    return [linia.rstrip() for linia in tekst.rstrip().split("\n")]


def _uwaga_do_tekstu(moj, oczekiwany):
    if not moj.strip() and oczekiwany.strip():
        return "Program nic nie wypisał. Czy jest w nim print?"
    if [x.lower() for x in _linie(moj)] == [x.lower() for x in _linie(oczekiwany)]:
        return "Różni się tylko wielkość liter."
    if "".join(moj.split()) == "".join(oczekiwany.split()):
        return "Różnią się tylko spacje albo podział na linie."
    return ""


def _ocen_program(zrodlo, cw):
    """Krótki program bez funkcji: porównujemy to, co wypisuje, także po zmianie wartości zmiennych."""
    wynik = {"blad": None, "wyjscie": "", "testy": [], "zaliczone": False}
    for nr, wartosci in enumerate([{}] + cw.get("podmien", [])):
        moj, blad, brak = _wypisz(zrodlo, wartosci)
        if nr == 0:
            wynik["wyjscie"] = moj[:2000]
            if blad:
                wynik["blad"] = blad
                return wynik
        oczekiwany = _wypisz(cw["rozwiazanie"], wartosci)[0]
        opis = "Twój program" if nr == 0 else "gdy " + ", ".join(f"{k} = {v!r}" for k, v in wartosci.items())
        wiersz = {"wywolanie": opis, "dane": "", "oczekiwane": oczekiwany.rstrip() or "(nic)",
                  "dostalem": moj.rstrip()[:600] or "(nic)", "blad": blad, "uwaga": "",
                  "ok": not blad and not brak and _linie(moj) == _linie(oczekiwany)}
        if brak:
            wiersz["uwaga"] = "Nie widzę zmiennej " + ", ".join(brak) + ". Sprawdź jej nazwę."
        elif not wiersz["ok"]:
            wiersz["uwaga"] = _uwaga_do_tekstu(moj, oczekiwany)
            if nr > 0 and not wiersz["uwaga"]:
                wiersz["uwaga"] = "Po zmianie liczb wynik powinien się zmienić. Użyj nazw zmiennych zamiast gotowych liczb."
        wynik["testy"].append(wiersz)
    if all(w["ok"] for w in wynik["testy"]):
        wezly = list(ast.walk(ast.parse(zrodlo)))
        for nazwa in cw.get("wymaga", []):
            typ, uwaga = WYMAGANE[nazwa]
            if not any(isinstance(w, typ) for w in wezly):
                wynik["testy"][0].update(ok=False, uwaga=uwaga)
    wynik["zaliczone"] = all(w["ok"] for w in wynik["testy"])
    return wynik


def ocen(zrodlo, cw):
    """Zwraca {blad, wyjscie, testy: [...], zaliczone}."""
    if "___" in zrodlo:
        return {"wyjscie": "", "testy": [], "zaliczone": False, "blad": {
            "typ": "Została luka", "komunikat": "zastąp ___ swoim kodem", "po_polsku": "",
            "linia": zrodlo[:zrodlo.index("___")].count("\n") + 1}}
    if not cw["funkcja"]:
        return _ocen_program(zrodlo, cw)
    bufor, stary = io.StringIO(), sys.stdout
    wynik = {"blad": None, "wyjscie": "", "testy": [], "zaliczone": False}
    moje, wzor = {"__name__": "__main__"}, {"__name__": "wzor"}
    sys.stdout = bufor
    try:
        try:
            exec(compile(zrodlo, PLIK, "exec"), moje)
        except BaseException as e:
            wynik["blad"] = _opis_bledu(e)
            return wynik
        if not callable(moje.get(cw["funkcja"])):
            wynik["blad"] = {"typ": "Brak funkcji", "linia": None, "po_polsku": "",
                             "komunikat": "nie widzę funkcji o nazwie " + cw["funkcja"]}
            return wynik
        exec(cw["rozwiazanie"], wzor)
        for t in cw["testy"]:
            # Dane tworzymy od nowa dla każdego testu, żeby zmiany w jednym nie psuły następnego.
            exec(t.get("dane", ""), wzor)
            oczekiwane = eval(t["wywolanie"], wzor)
            wiersz = {"wywolanie": t.get("opis") or t["wywolanie"], "dane": t.get("dane", ""),
                      "oczekiwane": pokaz(oczekiwane), "dostalem": "", "blad": None, "uwaga": "", "ok": False}
            przed = bufor.tell()
            try:
                exec(t.get("dane", ""), moje)
                moj = eval(t["wywolanie"], moje)
                wiersz["ok"] = takie_same(moj, oczekiwane)
                wiersz["dostalem"] = pokaz(moj)
                if not wiersz["ok"]:
                    wiersz["uwaga"] = _uwaga(moj, oczekiwane, bufor.getvalue()[przed:])
            except BaseException as e:
                wiersz["blad"] = _opis_bledu(e)
            wynik["testy"].append(wiersz)
        wynik["zaliczone"] = all(w["ok"] for w in wynik["testy"])
        return wynik
    finally:
        sys.stdout = stary
        wynik["wyjscie"] = bufor.getvalue()[:2000]
