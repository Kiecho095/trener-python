"""Śledzenie zmiennych: zapisuje, jak zmieniają się wybrane zmienne linia po linii.

Python ma wbudowany mechanizm sys.settrace — przed każdą linią kodu woła naszą funkcję.
Dzięki temu wiemy, która linia się wykonała i jakie wartości mają zmienne PO niej.
Zapisujemy tylko kroki, w których któraś ze śledzonych zmiennych się zmieniła.
"""
import io
import sys

PLIK = "<cwiczenie>"   # nazwa, pod którą kompilujemy kod ćwiczenia
MAKS_ZDARZEN = 2000     # bezpiecznik na wypadek bardzo długiej pętli


def sledz(zrodlo, zmienne):
    """Uruchamia kod i zwraca słownik:
    kroki   — lista {"linia": nr, "wartosci": {nazwa: repr}, "zmienione": [nazwy], "wyjscie": tekst do tej pory}
    wyjscie — wszystko, co wypisał print
    blad    — nazwa wyjątku albo None
    """
    globalne = {"__name__": "__main__"}
    bufor = io.StringIO()
    kroki = []
    znane = {}                 # ostatnio widziane wartości śledzonych zmiennych (jako tekst repr)
    ostatnia_linia = {}        # dla każdej ramki (wywołania funkcji): numer ostatnio rozpoczętej linii
    licznik = [0]

    def migawka(ramka):
        """Aktualne wartości śledzonych zmiennych: najpierw lokalne (w funkcji), potem globalne."""
        wartosci = {}
        for nazwa in zmienne:
            if nazwa in ramka.f_locals:
                wartosci[nazwa] = repr(ramka.f_locals[nazwa])
            elif nazwa in globalne:
                wartosci[nazwa] = repr(globalne[nazwa])
        return wartosci

    def zapisz_krok(linia, ramka):
        """Jeśli po tej linii któraś zmienna ma nową wartość — zapisz krok."""
        teraz = migawka(ramka)
        zmienione = [n for n in zmienne if n in teraz and znane.get(n) != teraz[n]]
        if zmienione:
            znane.update(teraz)
            kroki.append({"linia": linia, "wartosci": dict(znane), "zmienione": zmienione,
                          "wyjscie": bufor.getvalue()})

    def tracer(ramka, zdarzenie, arg):
        if ramka.f_code.co_filename != PLIK:
            return None
        licznik[0] += 1
        if licznik[0] > MAKS_ZDARZEN:
            raise RuntimeError("Za dużo kroków")
        klucz = id(ramka)
        if zdarzenie == "call" and ramka.f_code.co_name != "<module>":
            # Wywołanie funkcji: argumenty dostają wartości — krok na linii z def.
            zapisz_krok(ramka.f_code.co_firstlineno, ramka)
        elif zdarzenie in ("line", "return"):
            poprzednia = ostatnia_linia.get(klucz)
            if poprzednia is not None:
                zapisz_krok(poprzednia, ramka)   # stan PO poprzedniej linii
            ostatnia_linia[klucz] = ramka.f_lineno if zdarzenie == "line" else None
        return tracer

    blad = None
    stary_stdout = sys.stdout
    sys.stdout = bufor
    sys.settrace(tracer)
    try:
        exec(compile(zrodlo, PLIK, "exec"), globalne)
    except BaseException as e:
        blad = type(e).__name__
    finally:
        sys.settrace(None)
        sys.stdout = stary_stdout
    return {"kroki": kroki, "wyjscie": bufor.getvalue(), "blad": blad}
