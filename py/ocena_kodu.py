"""Sprawdza kod napisany w trybie „Napisz kod".

Kod użytkownika i wzorcowe rozwiązanie dostają te same dane, a potem porównujemy wyniki.
Dzięki temu oczekiwanych liczb nie trzeba nigdzie wpisywać ręcznie.
"""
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


def _opis_bledu(e):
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


def ocen(zrodlo, cw):
    """Zwraca {blad, wyjscie, testy: [...], zaliczone}."""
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
            wynik["blad"] = {"typ": "Brak funkcji", "linia": None,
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
