"""Warianty ćwiczeń: ten sam kod i ta sama lekcja, ale inne wartości.

Teksty ćwiczenia (kod, opisy linii, wyjaśnienie…) mogą zawierać:
  {{nazwa}}      — wstaw wartość z wariantu dokładnie tak, jak jest zapisana,
  {{= wyrazenie}} — policz wyrażenie Pythona na wartościach wariantu i wstaw wynik.

Przykład: kod "print({{a}} // {{b}})" z wariantem {"a": "7", "b": "2"}
oraz wyjaśnienie "{{a}} // {{b}} = {{= a // b}}" dają "7 // 2 = 3".
Dzięki temu liczby w wyjaśnieniu zawsze zgadzają się z kodem.

W wyrażeniach wartości są odczytywane jak w Pythonie ("120" → 120, "1, 2" → krotka (1, 2)).
Wyjątek: klucze zaczynające się od "txt" zostają zawsze tekstem (np. "12,5" to tekst, nie para liczb).
"""
import ast
import re
from datetime import date, timedelta

# {{nazwa}} albo {{= wyrażenie}}; "?" = najkrótsze dopasowanie, żeby nie połknąć dalszego tekstu
WZOR = re.compile(r"\{\{(=?)\s*(.+?)\s*\}\}")

# Tylko te wbudowane funkcje są dostępne w wyrażeniach (treść piszemy sami, ale ostrożności nigdy za wiele).
DOZWOLONE = {
    "len": len, "round": round, "int": int, "float": float, "str": str, "abs": abs,
    "sum": sum, "min": min, "max": max, "list": list, "dict": dict, "range": range, "sorted": sorted, "repr": repr,
    "date": date, "timedelta": timedelta,
}


def _wartosc(tekst):
    """Zamienia "120" na 120, "1, 2" na (1, 2); tekst, którego nie da się odczytać, zostaje tekstem."""
    try:
        return ast.literal_eval(tekst)
    except (ValueError, SyntaxError):
        return tekst


def wypelnij(tekst, wariant):
    """Wstawia wartości wariantu do jednego tekstu."""
    zmienne = {k: (v if k.startswith("txt") else _wartosc(v)) for k, v in wariant.items()}

    def zamien(dopasowanie):
        czy_wyrazenie, tresc = dopasowanie.group(1), dopasowanie.group(2)
        if czy_wyrazenie == "=":
            # Zmienne podajemy jako globalne — tylko wtedy widzą je też wyrażenia typu [x for x in lista].
            return str(eval(tresc, {"__builtins__": DOZWOLONE, **zmienne}))
        return str(wariant[tresc])

    return WZOR.sub(zamien, tekst)


def _wypelnij_wszystko(obiekt, wariant):
    """Przechodzi przez teksty, listy i słowniki i wypełnia każdy tekst."""
    if isinstance(obiekt, str):
        return wypelnij(obiekt, wariant)
    if isinstance(obiekt, list):
        return [_wypelnij_wszystko(x, wariant) for x in obiekt]
    if isinstance(obiekt, dict):
        return {k: _wypelnij_wszystko(v, wariant) for k, v in obiekt.items()}
    return obiekt  # liczby (np. linia_bledu) zostają bez zmian


def wypelnij_cwiczenie(cwiczenie, nr):
    """Zwraca kopię ćwiczenia z wariantem numer nr (bez listy wariantów)."""
    wariant = cwiczenie["warianty"][nr]
    bez_wariantow = {k: v for k, v in cwiczenie.items() if k != "warianty"}
    wynik = _wypelnij_wszystko(bez_wariantow, wariant)
    wynik["wariant"] = nr
    return wynik
