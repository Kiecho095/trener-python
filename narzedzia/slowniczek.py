"""Słowniczek pojęć i funkcji + porównanie typów danych → data/lessons.json.

Uruchom:  python3 narzedzia/slowniczek.py
Nadpisuje w lessons.json: "slowniczek", "kategorie_slowniczka", "typy_danych" oraz ściągawkę tematu „typy”.
Każdy przykład jest sprawdzany przez tests/test_exercises.py (musi dać podany wynik).
"""
import json
from pathlib import Path

PLIK = Path(__file__).resolve().parent.parent / "data" / "lessons.json"

KATEGORIE = [
    {"id": "typy", "nazwa": "Typy danych"},
    {"id": "podstawy", "nazwa": "Podstawy składni"},
    {"id": "kolekcje", "nazwa": "Listy i słowniki"},
    {"id": "wbudowane", "nazwa": "Funkcje wbudowane"},
    {"id": "metody", "nazwa": "Metody (napisy, listy, słowniki)"},
    {"id": "funkcje", "nazwa": "Własne funkcje i klasy"},
    {"id": "bledy", "nazwa": "Błędy i wyjątki"},
    {"id": "moduly", "nazwa": "Moduły i biblioteki"},
]

S = {}
def h(klucz, nazwa, kategoria, opis, przyklad=None, wynik=None):
    """Jedno hasło słowniczka. przyklad/wynik — opcjonalny kod i to, co wypisze."""
    S[klucz] = {"nazwa": nazwa, "kategoria": kategoria, "opis": opis}
    if przyklad is not None:
        S[klucz]["przyklad"] = przyklad
        S[klucz]["wynik"] = wynik

# ---------- Typy danych ----------
h("typ", "typ", "typy", "Rodzaj wartości. Od typu zależy, co można z wartością zrobić: liczby dodajesz, teksty sklejasz. type(x) pokazuje typ.",
  "print(type(5), type(5.0), type(\"5\"))", "<class 'int'> <class 'float'> <class 'str'>")
h("int", "int", "typy", "Liczba CAŁKOWITA, bez kropki: 5, -50, 1200. int(\"12\") zamienia tekst na liczbę całkowitą (tekst musi zawierać same cyfry).",
  "a = int(\"12\")\nprint(a + 1)", "13")
h("float", "float", "typy", "Liczba z częścią ułamkową, zapisana z KROPKĄ (nie przecinkiem): 2.5, 12.0. Wynik dzielenia / to zawsze float. float(\"2.5\") zamienia tekst na liczbę.",
  "print(6 / 2)\nprint(float(\"2.5\") * 2)", "3.0\n5.0")
h("string", "str (tekst)", "typy", "Tekst, czyli napis w cudzysłowach: \"Anna\", \"12\". \"12\" to tekst, a nie liczba — + skleja teksty. str(5) zamienia liczbę na tekst.",
  "print(\"12\" + \"3\")\nprint(str(12) + \" zł\")", "123\n12 zł")
h("bool", "bool (prawda/fałsz)", "typy", "Wartość logiczna: True (prawda) albo False (fałsz). Wynik każdego porównania, np. 5 > 3, to bool. Z wielkiej litery!",
  "print(5 > 3, 2 == 3)", "True False")
h("none", "None", "typy", "Specjalna wartość „nic, brak wartości”. Zwraca ją funkcja bez return.",
  "def f():\n    x = 1\n\nprint(f())", "None")
h("konwersja", "zamiana typów", "typy", "Zamiana wartości na inny typ: int(), float(), str(). Potrzebna np. przy danych z formularzy, CSV i arkuszy, które zawsze przychodzą jako tekst.",
  "kwota = \"80.50\"\nprint(float(kwota) + 1)", "81.5")

# ---------- Podstawy składni ----------
h("zmienna", "zmienna", "podstawy", "Nazwa, pod którą przechowujemy wartość. Znak = oznacza „włóż do zmiennej”. Nowe przypisanie zastępuje starą wartość.",
  "x = 5\nx = x + 1\nprint(x)", "6")
h("print", "print()", "podstawy", "Wypisuje wartości na ekran. Kilka wartości po przecinku = jedna linia, rozdzielona spacjami.",
  "print(\"Lokal\", 12)", "Lokal 12")
h("operatory", "+ - * / // %", "podstawy", "Działania: + dodawanie (albo sklejanie tekstów), - odejmowanie, * mnożenie, / dzielenie (wynik float), // dzielenie całkowite, % reszta z dzielenia.",
  "print(7 / 2, 7 // 2, 7 % 2)", "3.5 3 1")
h("porownanie", "== != > < >= <=", "podstawy", "Porównania. == to „czy równe” (jedno = to przypisanie!), != „czy różne”. Wynik to True albo False.",
  "print(5 == 5, \"5\" == 5)", "True False")
h("if", "if", "podstawy", "Warunek: wcięte linie pod if wykonują się tylko wtedy, gdy warunek jest prawdziwy.",
  "x = 7\nif x > 5:\n    print(\"duże\")", "duże")
h("elif", "elif", "podstawy", "„W przeciwnym razie, jeśli…” — kolejny warunek po if, sprawdzany tylko gdy poprzednie były fałszywe.")
h("else", "else", "podstawy", "„W przeciwnym razie” — wykonuje się, gdy żaden warunek nie był prawdziwy.")
h("wciecie", "wcięcie", "podstawy", "Spacje na początku linii (zwykle 4). Pokazują, które linie należą do if, pętli, funkcji. Zmiana wcięcia zmienia działanie programu.")
h("for", "for", "podstawy", "Pętla: powtarza wcięte linie dla każdego elementu listy (albo liczby z range).",
  "for x in [1, 2]:\n    print(x * 10)", "10\n20")
h("fstring", "f-string", "podstawy", "Tekst z literą f przed cudzysłowem; {nazwa} w środku zamienia się na wartość. {x:.2f} — liczba z 2 miejscami po kropce.",
  "kwota = 5\nprint(f\"Do zapłaty: {kwota:.2f} zł\")", "Do zapłaty: 5.00 zł")

# ---------- Listy i słowniki ----------
h("lista", "lista (list)", "kolekcje", "Uporządkowany zbiór wartości w nawiasach kwadratowych: [10, 20, 30]. Elementy mają numery (indeksy) od 0.",
  "a = [10, 20, 30]\nprint(a[0], len(a))", "10 3")
h("indeks", "indeks", "kolekcje", "Numer pozycji w liście. Liczymy od 0: lista[0] to pierwszy element, lista[-1] ostatni. Indeks spoza listy → IndexError.",
  "a = [\"x\", \"y\", \"z\"]\nprint(a[1], a[-1])", "y z")
h("slownik", "słownik (dict)", "kolekcje", "Zbiór par klucz → wartość w nawiasach klamrowych: {\"imie\": \"Anna\"}. Wartość pobiera się po kluczu, nie po numerze.",
  "d = {\"imie\": \"Anna\", \"lokal\": 12}\nprint(d[\"lokal\"])", "12")
h("klucz", "klucz", "kolekcje", "Nazwa, po której szukamy wartości w słowniku. Wielkość liter ma znaczenie: \"woda\" ≠ \"Woda\". Brak klucza → KeyError.")
h("skladana", "lista składana", "kolekcje", "Pętla w jednej linii, która tworzy nową listę: [x * 2 for x in lista]. Z filtrem: [x for x in lista if x > 0].",
  "print([x * 2 for x in [1, 2, 3] if x > 1])", "[4, 6]")
h("json", "JSON", "kolekcje", "Tekstowy format danych, w którym API wysyła odpowiedzi. Wygląda jak słowniki i listy Pythona, ale to TEKST — zamienia go json.loads.")

# ---------- Funkcje wbudowane ----------
h("len", "len()", "wbudowane", "Liczba elementów: listy, słownika albo znaków w tekście.",
  "print(len([5, 6, 7]), len(\"Anna\"))", "3 4")
h("type", "type()", "wbudowane", "Pokazuje typ wartości.",
  "print(type([1]))", "<class 'list'>")
h("range", "range()", "wbudowane", "Zakres liczb do pętli. range(3) = 0, 1, 2; range(1, 4) = 1, 2, 3. Górna granica NIE jest wliczana.",
  "print(list(range(1, 4)))", "[1, 2, 3]")
h("round", "round()", "wbudowane", "Zaokrągla liczbę: round(x, 2) — do 2 miejsc po kropce.",
  "print(round(12.3456, 2))", "12.35")
h("sum", "sum()", "wbudowane", "Suma wszystkich liczb z listy.",
  "print(sum([10, 20, 5]))", "35")
h("minmax", "min() / max()", "wbudowane", "Najmniejsza / największa wartość z listy.",
  "print(min([4, 1, 9]), max([4, 1, 9]))", "1 9")
h("sorted", "sorted()", "wbudowane", "Zwraca NOWĄ, posortowaną listę (stara się nie zmienia).",
  "print(sorted([3, 1, 2]))", "[1, 2, 3]")

# ---------- Metody ----------
h("metoda", "metoda", "metody", "Funkcja „przypięta” do wartości albo obiektu, wywoływana po kropce: lista.append(5), tekst.lower().")
h("append", "lista.append()", "metody", "Dodaje element na KONIEC listy (zmienia tę listę).",
  "a = [1, 2]\na.append(3)\nprint(a)", "[1, 2, 3]")
h("copy", "lista.copy()", "metody", "Tworzy kopię listy. Samo b = a NIE kopiuje — to dwie nazwy jednej listy.",
  "a = [1]\nb = a.copy()\nb.append(2)\nprint(a, b)", "[1] [1, 2]")
h("get", "słownik.get()", "metody", "Pobiera wartość spod klucza, a gdy klucza nie ma — zwraca wartość zapasową zamiast błędu.",
  "d = {\"a\": 1}\nprint(d.get(\"b\", 0))", "0")
h("items", "słownik.items()", "metody", "Pary (klucz, wartość) — wygodne w pętli: for klucz, wartosc in d.items().",
  "d = {\"woda\": 4, \"gaz\": 30}\nfor k, v in d.items():\n    print(k, v)", "woda 4\ngaz 30")
h("lower", "tekst.lower()", "metody", "Ten sam tekst małymi literami (upper() — wielkimi).",
  "print(\"Anna\".lower())", "anna")
h("replace", "tekst.replace()", "metody", "Zamienia fragment tekstu na inny, np. przecinek na kropkę.",
  "print(\"12,5\".replace(\",\", \".\"))", "12.5")

# ---------- Własne funkcje i klasy ----------
h("def", "def", "funkcje", "Początek definicji funkcji: def nazwa(argumenty):. Sama definicja nic nie robi — kod działa dopiero przy wywołaniu.")
h("funkcja", "funkcja", "funkcje", "Nazwany fragment kodu, który można wywołać wiele razy z różnymi wartościami.",
  "def podwoj(x):\n    return x * 2\n\nprint(podwoj(4))", "8")
h("argument", "argument", "funkcje", "Wartość przekazywana do funkcji w nawiasie: koszt(10, 3) — 10 i 3 to argumenty.")
h("return", "return", "funkcje", "Oddaje wynik funkcji i kończy jej działanie. Bez return funkcja zwraca None.")
h("zasieg", "zasięg (lokalne/globalne)", "funkcje", "Zmienne utworzone w funkcji istnieją tylko w niej. Zmiana zmiennej o tej samej nazwie w funkcji nie zmienia tej spoza funkcji.")
h("klasa", "klasa (class)", "funkcje", "Przepis na obiekty: jakie mają dane (atrybuty) i co potrafią (metody).",
  "class Lokal:\n    def __init__(self, nr):\n        self.nr = nr\n\nprint(Lokal(12).nr)", "12")
h("obiekt", "obiekt", "funkcje", "Konkretna rzecz utworzona z klasy, np. Lokal(12). Każdy obiekt ma własne atrybuty.")
h("init", "__init__", "funkcje", "Specjalna metoda uruchamiana przy tworzeniu obiektu — ustawia jego atrybuty.")
h("self", "self", "funkcje", "„Ten obiekt” — pierwszy argument metod. self.saldo to atrybut obiektu; samo saldo to zwykła zmienna, która znika po metodzie.")
h("atrybut", "atrybut", "funkcje", "Wartość zapisana w obiekcie: lokal.saldo, odp.status_code.")

# ---------- Błędy i wyjątki ----------
h("wyjatek", "wyjątek (błąd)", "bledy", "Błąd w trakcie działania programu. Niezłapany zatrzymuje program; komunikat mówi rodzaj błędu i linię, np. KeyError: 'Woda'.")
h("try", "try", "bledy", "„Spróbuj” — jeśli w bloku try wystąpi błąd, Python przechodzi do except zamiast się zatrzymać.",
  "try:\n    print(1 / 0)\nexcept ZeroDivisionError:\n    print(\"zero!\")", "zero!")
h("except", "except", "bledy", "Łapie WSKAZANY rodzaj błędu. Inny rodzaj błędu przelatuje dalej.")
h("bledy_typowe", "najczęstsze błędy", "bledy", "IndexError — indeks spoza listy · KeyError — brak klucza · TypeError — zły typ (np. liczba + tekst) · ValueError — zła wartość (int(\"abc\")) · NameError — nieznana nazwa · ZeroDivisionError — dzielenie przez 0 · AttributeError — obiekt nie ma takiego atrybutu.")

# ---------- Moduły i biblioteki ----------
h("import", "import", "moduly", "Dołącza moduł z gotowymi funkcjami: import json, from datetime import date.")
h("modul", "moduł", "moduly", "Plik z gotowymi funkcjami: json, csv, datetime. Biblioteki (np. requests) to moduły do zainstalowania.")
h("loads", "json.loads()", "moduly", "Tekst JSON → słownik/lista Pythona.",
  "import json\nprint(json.loads('{\"a\": 1}')[\"a\"])", "1")
h("dumps", "json.dumps()", "moduly", "Słownik/lista → tekst JSON (True → true, None → null).",
  "import json\nprint(json.dumps({\"ok\": True}))", "{\"ok\": true}")
h("datetime", "date (datetime)", "moduly", "Data: date(rok, miesiąc, dzień). Daty można porównywać i odejmować.",
  "from datetime import date\nprint(date(2026, 3, 1) > date(2026, 2, 28))", "True")
h("timedelta", "timedelta", "moduly", "Odstęp czasu, np. timedelta(days=14). Data + timedelta = nowa data; różnica dat .days = liczba dni.",
  "from datetime import date, timedelta\nprint(date(2026, 1, 30) + timedelta(days=3))", "2026-02-02")
h("csv", "csv", "moduly", "Czyta tabele z plików CSV. DictReader daje wiersze jako słowniki; wszystkie wartości to tekst.")
h("requests", "requests", "moduly", "Biblioteka do zapytań do API: requests.get(adres) zwraca odpowiedź z .status_code i .json(). W aplikacji symulowana (adresy api.test).")
h("status", "status_code", "moduly", "Kod odpowiedzi HTTP: 200 OK · 201 utworzono · 404 nie znaleziono · 500 błąd serwera.")

# ---------- Porównanie typów (karty na górze słowniczka) ----------
TYPY = [
    {"typ": "int", "co": "liczba całkowita", "przyklady": "5   -50   1200", "zamiana": "int(\"12\") → 12", "pulapka": "int(\"12.5\") i int(\"abc\") dają ValueError."},
    {"typ": "float", "co": "liczba z kropką", "przyklady": "2.5   12.0   -0.9", "zamiana": "float(\"2.5\") → 2.5", "pulapka": "Kropka, nie przecinek. 7 / 2 = 3.5 (zawsze float), 7 // 2 = 3 (int)."},
    {"typ": "str", "co": "tekst", "przyklady": "\"Anna\"   \"12\"   'ok'", "zamiana": "str(12) → \"12\"", "pulapka": "\"12\" + \"3\" = \"123\" (sklejanie), a \"5\" == 5 to False."},
    {"typ": "bool", "co": "prawda / fałsz", "przyklady": "True   False", "zamiana": "wynik porównania: 5 > 3 → True", "pulapka": "Z wielkiej litery. W JSON: true / false."},
    {"typ": "list", "co": "lista wartości", "przyklady": "[10, 20, 30]   []", "zamiana": "list(range(3)) → [0, 1, 2]", "pulapka": "Indeksy od 0. b = a to NIE kopia."},
    {"typ": "dict", "co": "słownik klucz → wartość", "przyklady": "{\"woda\": 4}   {}", "zamiana": "json.loads('{\"a\": 1}') → {'a': 1}", "pulapka": "Klucze rozróżniają wielkość liter; brak klucza → KeyError."},
    {"typ": "None", "co": "brak wartości", "przyklady": "None", "zamiana": "funkcja bez return → None", "pulapka": "Wypisuje się „None” — zwykle znak, że zabrakło return."},
]

TYPY_SCIAGAWKA = {"id": "typy", "nazwa": "Zmienne i typy", "punkty": [
    "Każda wartość ma [[typ]] — rodzaj. Najważniejsze: [[int]] liczba całkowita (5), [[float]] liczba z kropką (2.5), [[string|str]] tekst (\"5\").",
    "Rozpoznasz po zapisie: bez kropki → int, z kropką → float, w cudzysłowach → str (nawet \"5\" to tekst!).",
    "+ dla liczb dodaje (5 + 3 = 8), dla tekstów skleja (\"5\" + \"3\" = \"53\"). Liczba + tekst → błąd TypeError.",
    "/ zawsze daje float (6 / 2 = 3.0); // dzieli bez reszty (7 // 2 = 3); % daje resztę (7 % 2 = 1).",
    "Zamiana typu: int(\"12\") → 12, float(\"2.5\") → 2.5, str(12) → \"12\" ([[konwersja|zamiana typów]]).",
    "Pełne porównanie typów jest na górze 📖 Słowniczka.",
], "przyklad": "print(7 // 2)\nprint(\"7\" + \"2\")\nprint(int(\"7\") + 2)", "wynik": "3\n72\n9"}

if __name__ == "__main__":
    lekcje = json.loads(PLIK.read_text(encoding="utf-8"))
    lekcje["slowniczek"] = S
    lekcje["kategorie_slowniczka"] = KATEGORIE
    lekcje["typy_danych"] = TYPY
    lekcje["tematy"] = [TYPY_SCIAGAWKA if t["id"] == "typy" else t for t in lekcje["tematy"]]
    PLIK.write_text(json.dumps(lekcje, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Słowniczek: {len(S)} haseł, z przykładem: {sum('przyklad' in v for v in S.values())}")
