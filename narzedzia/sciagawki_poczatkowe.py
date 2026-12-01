import json, sys

tematy = [
 {"id": "start", "nazwa": "Start: print i zmienne", "punkty": [
   "[[print]](...) wypisuje na ekran to, co jest w nawiasie. Każdy print = nowa linia.",
   "Tekst piszemy w cudzysłowach: \"Dzień dobry\". Cudzysłowy nie są wypisywane.",
   "[[zmienna|Zmienna]] to nazwane pudełko na wartość: licznik = 120.",
   "Znak = oznacza „włóż do zmiennej”, a nie „równa się”.",
   "print(a, b) wypisuje a i b w jednej linii, ze spacją pomiędzy.",
  ], "przyklad": "imie = \"Anna\"\nprint(\"Cześć\", imie)", "wynik": "Cześć Anna"},
 {"id": "typy", "nazwa": "Zmienne i typy", "punkty": [
   "Każda wartość ma [[typ]]: [[int]] (liczba całkowita), [[float]] (z kropką), [[string|str]] (tekst).",
   "Działania: + - * / oraz // (dzielenie całkowite) i % (reszta).",
   "/ zawsze daje float: 6 / 2 = 3.0.",
   "+ na tekstach skleja je: \"ab\" + \"c\" = \"abc\".",
   "type(x) mówi, jakiego typu jest x.",
  ], "przyklad": "print(7 // 2)\nprint(\"7\" + \"2\")", "wynik": "3\n72"},
 {"id": "if", "nazwa": "Warunki (if)", "punkty": [
   "[[if]] warunek: — wykonaj wciętą część tylko wtedy, gdy warunek jest prawdziwy.",
   "Porównania: == (równe), != (różne), >, <, >=, <=.",
   "[[elif]] — kolejny warunek, sprawdzany tylko gdy poprzednie były fałszywe.",
   "[[else]] — gdy żaden warunek nie był prawdziwy.",
   "[[wciecie|Wcięcie]] (4 spacje) pokazuje, co należy do if.",
  ], "przyklad": "x = 7\nif x > 5:\n    print(\"duże\")\nelse:\n    print(\"małe\")", "wynik": "duże"},
 {"id": "petle", "nazwa": "Pętle (for)", "punkty": [
   "[[for]] x in lista: — powtórz wciętą część dla każdego elementu.",
   "[[range]](3) daje 0, 1, 2 — bez górnej granicy.",
   "range(1, 4) daje 1, 2, 3.",
   "To, co wcięte, wykonuje się w KAŻDYM obrocie; to, co nie — raz, po pętli.",
  ], "przyklad": "for i in range(3):\n    print(i)", "wynik": "0\n1\n2"},
 {"id": "listy", "nazwa": "Listy", "punkty": [
   "[[lista|Lista]] to uporządkowany zbiór: [10, 20, 30].",
   "[[indeks|Indeksy]] liczymy od 0: lista[0] to pierwszy element.",
   "lista[-1] to ostatni element.",
   "[[len]](lista) — liczba elementów. [[append]](x) — dodaje x na koniec.",
   "Indeks spoza listy → błąd IndexError.",
   "b = a NIE kopiuje listy — to dwie nazwy tej samej listy.",
  ], "przyklad": "a = [5, 6, 7]\nprint(a[1])\nprint(len(a))", "wynik": "6\n3"},
 {"id": "slowniki", "nazwa": "Słowniki (dict)", "punkty": [
   "[[slownik|Słownik]] to pary [[klucz]] → wartość: {\"imie\": \"Anna\"}.",
   "Wartość pobieramy po kluczu: d[\"imie\"].",
   "Brak klucza → błąd KeyError. Wielkość liter ma znaczenie.",
   "d.[[get]](\"klucz\", zapas) — zwraca zapas zamiast błędu.",
   "Odpowiedzi z API ([[json|JSON]]) w Pythonie to właśnie słowniki i listy.",
  ], "przyklad": "d = {\"a\": 1}\nprint(d.get(\"b\", 0))", "wynik": "0"},
 {"id": "funkcje", "nazwa": "Funkcje", "punkty": [
   "[[def]] nazwa(argumenty): — definiuje [[funkcja|funkcję]], czyli „przepis”. Sama definicja nic nie robi.",
   "Funkcja działa dopiero, gdy ją wywołasz: nazwa(10).",
   "[[return]] oddaje wynik. Bez return funkcja zwraca [[none|None]].",
   "Zmienne utworzone w funkcji są widoczne tylko w niej ([[zasieg|zasięg]]).",
  ], "przyklad": "def podwoj(x):\n    return x * 2\n\nprint(podwoj(4))", "wynik": "8"},
 {"id": "wyjatki", "nazwa": "Wyjątki (błędy)", "punkty": [
   "[[wyjatek|Wyjątek]] to błąd w trakcie działania — program się zatrzymuje.",
   "[[try]]: … [[except]] RodzajBłędu: … — łapie błąd i pozwala działać dalej.",
   "except łapie TYLKO wskazany rodzaj błędu.",
   "Najczęstsze: ValueError (zła wartość), TypeError (zły typ), KeyError, IndexError, ZeroDivisionError.",
   "W odpowiedzi: jeśli kod się wysypie, wpisz nazwę błędu jako ostatnią linię albo zaznacz „kod rzuci błąd”.",
  ], "przyklad": "try:\n    int(\"abc\")\nexcept ValueError:\n    print(\"to nie liczba\")", "wynik": "to nie liczba"},
]

slowniczek = {
 "print": "Funkcja wypisująca wartości na ekran.",
 "string": "Tekst (typ str). Zapisywany w cudzysłowach: \"ala\".",
 "zmienna": "Nazwa, pod którą przechowujemy wartość, np. licznik = 120.",
 "typ": "Rodzaj wartości: liczba całkowita (int), z kropką (float), tekst (str), lista, słownik…",
 "int": "Liczba całkowita, np. 72. int(\"5\") zamienia tekst na liczbę.",
 "float": "Liczba z częścią ułamkową, np. 3.5 (z kropką, nie przecinkiem).",
 "if": "Instrukcja warunkowa: wykonaj kod tylko, gdy warunek jest prawdziwy.",
 "elif": "„else if” — kolejny warunek po if, sprawdzany tylko gdy poprzednie były fałszywe.",
 "else": "Część wykonywana, gdy żaden warunek nie był prawdziwy.",
 "wciecie": "Spacje na początku linii (zwykle 4). Pokazują, które linie należą do if, pętli lub funkcji.",
 "for": "Pętla — powtarza kod dla każdego elementu listy lub zakresu.",
 "range": "Zakres liczb do pętli. range(3) = 0, 1, 2. Górna granica nie jest wliczana.",
 "lista": "Uporządkowany zbiór wartości w nawiasach kwadratowych: [1, 2, 3].",
 "indeks": "Numer pozycji w liście. Liczymy od 0. -1 to ostatni element.",
 "len": "Funkcja zwracająca liczbę elementów (listy, tekstu, słownika).",
 "append": "Metoda listy: dodaje element na koniec.",
 "slownik": "Zbiór par klucz → wartość w nawiasach klamrowych: {\"imie\": \"Anna\"}.",
 "klucz": "Nazwa, po której szukamy wartości w słowniku.",
 "json": "Format danych z API. W Pythonie zamienia się na słowniki i listy.",
 "get": "Metoda słownika: pobiera wartość lub zwraca zapasową, gdy klucza brak.",
 "def": "Słowo, którym zaczyna się definicja funkcji.",
 "funkcja": "Nazwany fragment kodu, który można wywołać wiele razy.",
 "argument": "Wartość przekazywana do funkcji w nawiasie, np. koszt(10, 3).",
 "return": "Oddaje wynik funkcji. Kończy jej działanie.",
 "none": "Specjalna wartość „nic”. Zwraca ją funkcja bez return.",
 "zasieg": "Gdzie zmienna jest widoczna. Zmienna z funkcji nie istnieje poza nią.",
 "wyjatek": "Błąd w trakcie działania programu, np. IndexError. Niezłapany zatrzymuje program.",
 "try": "Blok „spróbuj” — jeśli w nim wystąpi błąd, Python skacze do except.",
 "except": "Blok łapiący wskazany rodzaj błędu.",
}

json.dump({"tematy": tematy, "slowniczek": slowniczek}, open(sys.argv[1], "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("ok")
