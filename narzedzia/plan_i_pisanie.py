"""Źródło zakładki „Plan" i zadań „Napisz kod".
Po zmianie: python3 narzedzia/plan_i_pisanie.py  →  data/plan.json, data/pisanie.json
"""
import json
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"
Z = []


def zadanie(id, tytul, poziom, wstep, przyklad, polecenie, start, rozwiazanie, podpowiedzi, wyjasnienie, testy, pakiety=()):
    funkcja = rozwiazanie.split("def ", 1)[1].split("(", 1)[0]
    Z.append(dict(id=id, tytul=tytul, poziom=poziom, funkcja=funkcja, pakiety=list(pakiety), wstep=wstep,
                  przyklad=przyklad.strip("\n"), polecenie=polecenie, start=start.strip("\n") + "\n",
                  rozwiazanie=rozwiazanie.strip("\n") + "\n", podpowiedzi=podpowiedzi, wyjasnienie=wyjasnienie,
                  testy=[t if isinstance(t, dict) else {"wywolanie": t} for t in testy]))


def program(id, tytul, wstep, przyklad, polecenie, start, rozwiazanie, podpowiedzi, wyjasnienie, podmien=(), wymaga=(), sciagawka=""):
    """Mini-zadanie bez funkcji: liczy się to, co program wypisze (także po podmianie wartości zmiennych)."""
    Z.append(dict(id=id, tytul=tytul, poziom=1, funkcja="", pakiety=[], wstep=wstep, przyklad=przyklad.strip("\n"),
                  polecenie=polecenie, start=start.strip("\n") + "\n", rozwiazanie=rozwiazanie.strip("\n") + "\n",
                  podpowiedzi=podpowiedzi, wyjasnienie=wyjasnienie, testy=[], podmien=list(podmien), wymaga=list(wymaga), sciagawka=sciagawka))


# ---------------- Tydzień 0: pierwsze kroki ----------------
PUSTO = "# pisz pod tą linią"

program("p0-01", "Przepisz: pierwszy program",
 "Program to lista poleceń, które Python wykonuje od góry do dołu. `print` znaczy „wypisz na ekranie”. Tekst zawsze bierzemy w cudzysłów.",
 'print("Dzień dobry")',
 "Przepisz linię z przykładu do pola „Twój kod” i kliknij „Uruchom i sprawdź”. Linię z # możesz zostawić, Python ją pomija.",
 PUSTO, 'print("Dzień dobry")',
 ["Słowo `print` piszemy małymi literami.", 'Cała linia: `print("Dzień dobry")`. Sprawdź, czy są oba cudzysłowy i oba nawiasy.'],
 "To już jest cały program. W nawiasie podajesz to, co ma się pojawić na ekranie.")

program("p0-02", "Uzupełnij: liczba",
 "Liczby piszemy bez cudzysłowu. Dzięki temu Python może na nich liczyć.",
 "print(50)",
 "Zastąp ___ liczbą 135, żeby program ją wypisał.",
 "print(___)", "print(135)",
 ["Usuń trzy podkreślenia i w ich miejsce wpisz liczbę.", "Cała linia: `print(135)`."],
 '`135` to liczba, a `"135"` to tekst złożony z cyfr. Na ekranie wyglądają tak samo, ale liczyć można tylko na liczbie.')

program("p0-03", "Zmień: tekst i liczba razem",
 "W jednym `print` możesz podać kilka rzeczy po przecinku. Python wypisze je obok siebie i sam wstawi spację.",
 'print("Wiek:", 30)',
 "Ten program działa, ale pokazuje złą liczbę. Zmień go tak, żeby wypisał: Zużycie: 15",
 'print("Zużycie:", 10)', 'print("Zużycie:", 15)',
 ["Zmień tylko liczbę, resztę zostaw.", 'Cała linia: `print("Zużycie:", 15)`.'],
 "Zmienianie działającego kodu to najlepszy sposób nauki: od razu widać, co za co odpowiada.")

program("p0-04", "Napisz sam: działanie",
 "Python liczy jak kalkulator: `+` dodaje, `-` odejmuje, `*` mnoży, `/` dzieli. Każde polecenie piszemy w osobnej linii.",
 'print("Suma")\nprint(2 + 3)',
 "Napisz dwie linie. Pierwsza wypisuje tekst: Licznik 1. Druga wypisuje wynik działania 135 - 120, ale policzony przez Pythona.",
 PUSTO, 'print("Licznik 1")\nprint(135 - 120)',
 ["Pierwsza linia to `print` z tekstem w cudzysłowie, druga to `print` z działaniem bez cudzysłowu.", "Druga linia: `print(135 - 120)`."],
 'Bez cudzysłowu Python liczy. `print("135 - 120")` wypisałoby po prostu ten napis.', wymaga=["dzialanie"])

program("p0-05", "Przepisz: zmienna",
 "Zmienna to pudełko z nazwą. `stan = 120` znaczy: zapamiętaj 120 pod nazwą stan. Potem używasz samej nazwy.",
 "stan = 120\nprint(stan)",
 "Przepisz obie linie z przykładu i uruchom.",
 PUSTO, "stan = 120\nprint(stan)",
 ["Najpierw linia z `=`, potem linia z `print`.", "W `print(stan)` nie ma cudzysłowu, bo chodzi o zawartość pudełka."],
 'Znak `=` nie znaczy „równa się”, tylko „zapamiętaj”. `print("stan")` wypisałoby słowo stan, a nie liczbę.', [{"stan": 200}])

program("p0-06", "Uzupełnij: zużycie z dwóch odczytów",
 "Na zmiennych liczy się tak samo jak na liczbach. Python sam podstawi ich wartości.",
 "cena = 10\nsztuk = 3\nprint(cena * sztuk)",
 "Zastąp obie luki nazwami zmiennych, żeby program wypisał zużycie, czyli nowy odczyt minus stary.",
 "stary = 120\nnowy = 135\nprint(___ - ___)", "stary = 120\nnowy = 135\nprint(nowy - stary)",
 ["W luki wpisz nazwy, a nie liczby.", "`print(nowy - stary)`"],
 "Teraz wystarczy zmienić liczby na górze, a obliczenie zostaje bez zmian. Po to są zmienne.", [{"stary": 200, "nowy": 248}])

program("p0-07", "Zmień: napraw pierwszy błąd",
 "Błędy są normalne, każdy programista widzi je codziennie. Komunikat mówi, w której linii szukać. Tekstu i liczby nie da się dodać.",
 'wiek = 30\nprint(wiek + 1)   # działa, bo wiek to liczba',
 "Uruchom program i przeczytaj błąd. Potem popraw kod tak, żeby wypisał 125.",
 'stan = "120"\nprint(stan + 5)', "stan = 120\nprint(stan + 5)",
 ["Problem jest w linii 1. Czy 120 jest tam liczbą, czy tekstem?", "Usuń cudzysłowy: `stan = 120`."],
 "Błąd pojawił się w linii 2, ale przyczyna była w linii 1. To częste, więc zawsze patrz też wyżej.", [{"stan": 300}])

program("p0-08", "Napisz sam: zmienne",
 "Wynik też można zapamiętać w zmiennej: `suma = a + b`. Potem wypisujesz `suma`.",
 "a = 2\nb = 3\nsuma = a + b\nprint(suma)",
 "Napisz program z czterech linii: zapamiętaj stary = 200 i nowy = 248, policz różnicę w zmiennej zuzycie i wypisz ją.",
 PUSTO, "stary = 200\nnowy = 248\nzuzycie = nowy - stary\nprint(zuzycie)",
 ["Układ jest taki sam jak w przykładzie, zmieniają się tylko nazwy, liczby i znak działania.", "Trzecia linia: `zuzycie = nowy - stary`. Czwarta: `print(zuzycie)`."],
 "Dane, obliczenie, wynik. Tak wygląda większość programów, nawet dużych.", [{"stary": 10, "nowy": 17}])

program("p0-09", "Przepisz: pierwszy warunek",
 "`if` znaczy „jeśli”. Na końcu linii jest dwukropek, a linia pod spodem ma wcięcie: 4 spacje albo przycisk ⇥. Wcięta linia wykona się tylko, gdy warunek jest prawdziwy.",
 'zuzycie = 35\nif zuzycie > 20:\n    print("wysokie")',
 "Przepisz program z przykładu. Po dwukropku naciśnij Enter, a wcięcie zrobi się samo.",
 PUSTO, 'zuzycie = 35\nif zuzycie > 20:\n    print("wysokie")',
 ["Sprawdź dwukropek na końcu linii z `if`.", "Trzecia linia musi zaczynać się od 4 spacji."],
 "Gdy zużycie wynosi 10, program nic nie wypisze, bo warunek jest fałszywy.", [{"zuzycie": 10}])

program("p0-10", "Uzupełnij: znak porównania",
 "Porównania: `>` większe, `<` mniejsze, `==` równe. `else` znaczy „w przeciwnym razie” i też kończy się dwukropkiem.",
 'wiek = 15\nif wiek < 18:\n    print("dziecko")\nelse:\n    print("dorosły")',
 "Zastąp ___ znakiem porównania. Program ma wypisać „wysokie”, gdy zużycie jest większe niż 20, a w przeciwnym razie „norma”.",
 'zuzycie = 35\nif zuzycie ___ 20:\n    print("wysokie")\nelse:\n    print("norma")',
 'zuzycie = 35\nif zuzycie > 20:\n    print("wysokie")\nelse:\n    print("norma")',
 ["Potrzebujesz znaku „większe niż”.", "`if zuzycie > 20:`"],
 "Zawsze wykona się tylko jedna z dwóch części: albo ta pod `if`, albo ta pod `else`.", [{"zuzycie": 12}, {"zuzycie": 20}])

program("p0-11", "Zmień: brakujące wcięcie",
 "Wcięcie mówi Pythonowi, co należy do `if`. Bez niego pojawi się IndentationError. To najczęstszy błąd na początku.",
 'x = 5\nif x > 3:\n    print("duże")   # 4 spacje na początku',
 "Uruchom program i zobacz błąd. Potem dodaj to, czego brakuje, żeby wypisał: alarm",
 'temperatura = 90\nif temperatura > 60:\nprint("alarm")', 'temperatura = 90\nif temperatura > 60:\n    print("alarm")',
 ["Ustaw kursor na początku ostatniej linii.", "Naciśnij ⇥ pod polem z kodem, wstawi 4 spacje."],
 "Zapamiętaj: po linii z dwukropkiem na końcu następna linia zawsze jest wcięta.", [{"temperatura": 40}])

program("p0-12", "Napisz sam: wysokie czy norma",
 "Składasz to, co już znasz: zmienna, `if`, `else` i dwa razy `print`.",
 'punkty = 40\nif punkty > 50:\n    print("zdane")\nelse:\n    print("niezdane")',
 "Zmienna zuzycie jest już wpisana. Dopisz warunek: gdy jest większa niż 20, wypisz „wysokie”, a w przeciwnym razie „norma”.",
 "zuzycie = 12", 'zuzycie = 12\nif zuzycie > 20:\n    print("wysokie")\nelse:\n    print("norma")',
 ["Potrzebujesz 4 linii: `if ...:`, wcięty `print`, `else:`, wcięty `print`.", "Zacznij od `if zuzycie > 20:`. Słowo `else:` stoi przy samym brzegu, na równi z `if`."],
 "Aplikacja sprawdziła Twój program także dla innych liczb. Dobry warunek działa dla każdej.", [{"zuzycie": 35}, {"zuzycie": 20}])

program("p0-13", "Przepisz: lista i pętla",
 "Lista to kilka wartości w nawiasie kwadratowym. `for o in odczyty:` znaczy: weź po kolei każdy element, nazwij go o i wykonaj wciętą linię.",
 "odczyty = [10, 20, 30]\nfor o in odczyty:\n    print(o)",
 "Przepisz program z przykładu i zobacz, ile razy zadziała print.",
 PUSTO, "odczyty = [10, 20, 30]\nfor o in odczyty:\n    print(o)",
 ["Lista ma nawiasy kwadratowe `[ ]`, a elementy oddziela przecinek.", "Na końcu linii z `for` jest dwukropek, a `print(o)` jest wcięty."],
 "Jeden `print`, a trzy linie na ekranie. Dla 300 odczytów kod byłby taki sam.", [{"odczyty": [5, 7]}])

program("p0-14", "Uzupełnij: suma",
 "Żeby coś zsumować, zacznij od zera i w pętli dokładaj kolejne wartości. `suma = suma + 5` znaczy: weź starą sumę, dodaj 5 i zapamiętaj.",
 "ile = 0\nfor x in [7, 8, 9]:\n    ile = ile + 1\nprint(ile)   # 3",
 "Zastąp ___ tak, żeby program zsumował wszystkie zużycia.",
 "zuzycia = [10, 20, 5]\nsuma = 0\nfor z in zuzycia:\n    suma = suma + ___\nprint(suma)",
 "zuzycia = [10, 20, 5]\nsuma = 0\nfor z in zuzycia:\n    suma = suma + z\nprint(suma)",
 ["Jak nazywa się bieżący element listy? Spójrz na linię z `for`.", "`suma = suma + z`"],
 "Suma rośnie krok po kroku: 0, 10, 30, 35. Ten wzór wraca prawie w każdym programie.", [{"zuzycia": [1, 2, 3, 4]}])

program("p0-15", "Zmień: print za głęboko",
 "Wszystko, co wcięte pod `for`, powtarza się dla każdego elementu. To, co przy brzegu, wykona się raz, po zakończeniu pętli.",
 'for x in [1, 2]:\n    print(x)\nprint("koniec")   # tylko raz',
 "Program wypisuje sumę po każdym kroku. Zmień go tak, żeby wypisał tylko wynik końcowy: 60",
 "suma = 0\nfor z in [10, 20, 30]:\n    suma = suma + z\n    print(suma)", "suma = 0\nfor z in [10, 20, 30]:\n    suma = suma + z\nprint(suma)",
 ["Która linia nie powinna się powtarzać?", "Usuń 4 spacje sprzed `print(suma)`."],
 "Jedno wcięcie zmienia działanie programu. Gdy wynik się powtarza, sprawdź je w pierwszej kolejności.", wymaga=["for"])

program("p0-16", "Napisz sam: pętla z warunkiem",
 "`if` może być w środku pętli. Wtedy to, co pod nim, ma podwójne wcięcie: 8 spacji. Enter po dwukropku zrobi je za Ciebie.",
 "for wiek in [15, 30, 17]:\n    if wiek > 18:\n        print(wiek)",
 "Lista jest już wpisana. Dopisz pętlę, która wypisze tylko zużycia większe niż 10.",
 "zuzycia = [5, 12, 30, 8]", "zuzycia = [5, 12, 30, 8]\nfor z in zuzycia:\n    if z > 10:\n        print(z)",
 ["Trzy linie: `for`, wcięty `if`, podwójnie wcięty `print`.", "Zacznij od `for z in zuzycia:`, potem `if z > 10:`."],
 "Tak działa każdy filtr: przejdź po wszystkim i zostaw to, co spełnia warunek.", [{"zuzycia": [11, 3, 40]}, {"zuzycia": [10, 1]}])

program("p0-17", "Przepisz: pierwsza funkcja",
 "Funkcja to przepis z nazwą. `def` go zapisuje, ale jeszcze nic nie robi. Dopiero wywołanie, czyli nazwa z nawiasami, go uruchamia.",
 'def powitaj():\n    print("Cześć")\n\npowitaj()\npowitaj()',
 "Przepisz program z przykładu, z dwoma wywołaniami na końcu.",
 PUSTO, 'def powitaj():\n    print("Cześć")\n\npowitaj()\npowitaj()',
 ["Wywołania stoją przy brzegu, bez wcięcia.", "Po `def powitaj()` musi być dwukropek. W wywołaniu `powitaj()` go nie ma."],
 "Przepis zapisany raz, użyty dwa razy. Bez wywołań program nic by nie wypisał.")

zadanie("p0-18", "Uzupełnij: funkcja oddaje wynik", 1,
 "W nawiasie funkcji podajesz dane, na których ma pracować. `return` oddaje wynik temu, kto ją wywołał.",
 "def dodaj_piec(liczba):\n    return liczba + 5\n\nprint(dodaj_piec(10))   # 15",
 "Zastąp ___ tak, żeby funkcja oddawała podaną liczbę pomnożoną przez 2.",
 "def podwoj(liczba):\n    return ___ * 2", "def podwoj(liczba):\n    return liczba * 2",
 ["W lukę wpisz nazwę z nawiasu funkcji.", "`return liczba * 2`"],
 "Nazwa w nawiasie to zmienna, która dostaje wartość przy wywołaniu. Dla `podwoj(5)` liczba to 5.",
 ["podwoj(5)", "podwoj(12)", "podwoj(0)"])

zadanie("p0-19", "Zmień: return zamiast print", 1,
 "`print` pokazuje wynik człowiekowi, a `return` oddaje go programowi. W kolejnych zadaniach funkcje mają prawie zawsze oddawać wynik.",
 "def dodaj(a, b):\n    return a + b\n\nwynik = dodaj(2, 3)\nprint(wynik * 10)   # 50",
 "Ta funkcja tylko pokazuje różnicę. Zmień ją tak, żeby ją oddawała.",
 "def roznica(a, b):\n    print(a - b)", "def roznica(a, b):\n    return a - b",
 ["Zmieniasz tylko drugą linię.", "Zamiast `print(a - b)` napisz `return a - b`."],
 "Po `return` nie potrzeba nawiasów. Aplikacja sprawdza to, co funkcja oddaje, a nie to, co widać na ekranie.",
 ["roznica(10, 3)", "roznica(5, 8)"])

zadanie("p0-20", "Napisz sam: pierwsza funkcja", 1,
 "Trzy kroki: 1. `def`, nazwa i dane w nawiasie, dwukropek. 2. Enter, wcięcie zrobi się samo. 3. `return` i działanie.",
 "def pole(dlugosc, szerokosc):\n    return dlugosc * szerokosc",
 "Napisz funkcję koszt(zuzycie, stawka), która oddaje zużycie pomnożone przez stawkę. Nie musisz jej wywoływać, aplikacja zrobi to sama.",
 PUSTO, "def koszt(zuzycie, stawka):\n    return zuzycie * stawka",
 ["Pierwsza linia: `def koszt(zuzycie, stawka):`.", "Druga linia, wcięta: `return zuzycie * stawka`."],
 "To dokładnie ten układ, od którego zaczyna się tydzień 1. Możesz iść dalej.",
 ["koszt(10, 5)", "koszt(7, 2.5)", "koszt(0, 9)"])

# Dzień 6: zagnieżdżone słowniki i pułapki (ściągawki z data/lessons.json)
SZ, PU = "zagniezdzone", "pulapki"
LOKAL = 'lokal = {"nr": "M4", "najemca": {"imie": "Anna", "tel": "500"}}'
LOKALE = 'lokale = [\n    {"nr": "M1", "stan": 120},\n    {"nr": "M2", "stan": 98},\n]'
INNY = {"lokal": {"nr": "A7", "najemca": {"imie": "Jan", "tel": "600"}}}
INNE = {"lokale": [{"nr": "B1", "stan": 5}, {"nr": "B2", "stan": 7}, {"nr": "B3", "stan": 9}]}

program("p0-21", "Uzupełnij: szuflada w szufladzie",
 "Słownik to szafa z szufladami. W szufladzie może leżeć kolejna szafa. Każdy nawias `[ ]` otwiera jedną szufladę.",
 'auto = {"marka": "Fiat", "silnik": {"moc": 90}}\nprint(auto["silnik"]["moc"])   # 90',
 "Zastąp ___ nazwą szuflady, żeby program wypisał imię najemcy. Pamiętaj o cudzysłowie.",
 LOKAL + '\nprint(lokal[___]["imie"])', LOKAL + '\nprint(lokal["najemca"]["imie"])',
 ["W której szufladzie leży pudełko z imieniem?", '`print(lokal["najemca"]["imie"])`'],
 "Dwa nawiasy to dwa kroki do jednej wartości, a nie dwie wartości.", [INNY], sciagawka=SZ)

program("p0-22", "Zmień: zła droga",
 "KeyError znaczy: na tym poziomie nie ma takiej szuflady. Python nie szuka głębiej za Ciebie.",
 'auto = {"marka": "Fiat", "silnik": {"moc": 90}}\nprint(auto["marka"])\n# auto["moc"] dałoby KeyError',
 "Program ma wypisać telefon najemcy, ale rzuca błąd. Uruchom go, a potem popraw drogę.",
 LOKAL + '\nprint(lokal["tel"])', LOKAL + '\nprint(lokal["najemca"]["tel"])',
 ["Bezpośrednio w `lokal` są tylko dwie nazwy: nr i najemca.", 'Najpierw otwórz `["najemca"]`, potem `["tel"]`.'],
 "Gdy widzisz KeyError, wypisz to, co masz o krok wcześniej, np. `print(lokal)`. Od razu widać, jakie są szuflady.", [INNY], sciagawka=SZ)

program("p0-23", "Napisz sam: trzy szuflady",
 "Znajdź wartość i cofaj się na zewnątrz: 90 ← moc ← silnik. Potem zapisz to od końca. Nawiasy wpisuj parami: najpierw `print()`, potem środek.",
 'auto = {"silnik": {"dane": {"moc": 90}}}\nprint(auto["silnik"]["dane"]["moc"])',
 "Dopisz jedną linię, która wypisze miasto klienta.",
 'faktura = {"nr": "F1", "klient": {"adres": {"miasto": "Tychy"}}}',
 'faktura = {"nr": "F1", "klient": {"adres": {"miasto": "Tychy"}}}\nprint(faktura["klient"]["adres"]["miasto"])',
 ["Tychy ← miasto ← adres ← klient.", "Potrzebujesz trzech par nawiasów kwadratowych i zamykającego `)` na końcu."],
 "Ile klamer `{` po drodze, tyle szuflad do otwarcia.", [{"faktura": {"nr": "F2", "klient": {"adres": {"miasto": "Bytom"}}}}], sciagawka=SZ)

program("p0-24", "Napisz sam: element z listy",
 "Lista `[ ]` nie ma nazw, tylko numery od 0. Gdy w liście są słowniki, najpierw wybierasz numer, potem nazwę.",
 'auta = [{"marka": "Fiat"}, {"marka": "Opel"}]\nprint(auta[0]["marka"])   # Fiat',
 "Dopisz jedną linię, która wypisze numer (nr) DRUGIEGO lokalu.",
 LOKALE, LOKALE + '\nprint(lokale[1]["nr"])',
 ["Drugi element ma numer 1.", '`print(lokale[1]["nr"])`'],
 '`lokale["nr"]` dałoby TypeError, bo lista chce numeru, a nie nazwy.', [INNE], sciagawka=SZ)

program("p0-25", "Napisz sam: pętla po słownikach",
 "Pętla sama podaje kolejne słowniki z listy. Lista nazywa się `auta`, a pojedynczy element `auto`.",
 'auta = [{"marka": "Fiat", "rok": 2019}, {"marka": "Opel", "rok": 2021}]\nfor auto in auta:\n    print(auto["marka"], auto["rok"])',
 "Dopisz pętlę, która dla każdego lokalu wypisze w jednej linii numer i stan, np. M1 120.",
 LOKALE, LOKALE + '\nfor lokal in lokale:\n    print(lokal["nr"], lokal["stan"])',
 ["Pierwsza linia: `for lokal in lokale:`.", 'W środku używaj `lokal`, bez „e”: `print(lokal["nr"], lokal["stan"])`.'],
 "Lista słowników i pętla to najczęstszy układ w danych z API i arkuszy.", [INNE], sciagawka=SZ)

DLUGI = 'lokale = [\n    {"nr": "M1", "najemca": {"dlug": 100}},\n    {"nr": "M2", "najemca": {"dlug": 250}},\n]'
program("p0-26", "Napisz sam: suma długów",
 "Łączysz trzy rzeczy: sumę od zera, pętlę i dwie szuflady.",
 'auta = [{"silnik": {"moc": 90}}, {"silnik": {"moc": 110}}]\nmoc = 0\nfor auto in auta:\n    moc = moc + auto["silnik"]["moc"]\nprint(moc)',
 "Dopisz kod, który zsumuje długi wszystkich najemców i wypisze jedną liczbę.",
 DLUGI, DLUGI + '\nsuma = 0\nfor lokal in lokale:\n    suma = suma + lokal["najemca"]["dlug"]\nprint(suma)',
 ["Cztery linie: `suma = 0`, `for ...:`, wcięte dodawanie, `print(suma)` przy brzegu.", 'Dodawanie: `suma = suma + lokal["najemca"]["dlug"]`.'],
 "Jeśli to napisałeś, umiesz już wyciągać dane z odpowiedzi API.",
 [{"lokale": [{"nr": "A", "najemca": {"dlug": 5}}, {"nr": "B", "najemca": {"dlug": 0}}, {"nr": "C", "najemca": {"dlug": 20}}]}], sciagawka=SZ)

program("p0-27", "Zmień: 5 + 3 = 53?",
 "Plus na tekstach skleja je, zamiast dodawać. `int()` zamienia tekst na liczbę.",
 'wiek = "30"\nprint(int(wiek) + 1)   # 31',
 "Dane przyszły jako tekst i nie wolno ich zmieniać. Popraw ostatnią linię tak, żeby program dodał liczby.",
 'a = "5"\nb = "3"\nprint(a + b)', 'a = "5"\nb = "3"\nprint(int(a) + int(b))',
 ["Każdą zmienną trzeba zamienić osobno.", "`print(int(a) + int(b))`"],
 '`int(a + b)` też by nie pomogło: najpierw sklei "53", a potem zamieni na liczbę 53.', [{"a": "10", "b": "20"}], sciagawka=PU)

NAJ = 'najemca = {"imie": "Anna"}'
program("p0-28", "Napisz sam: szuflada, której może nie być",
 'Gdy szuflady może brakować, użyj `get`: `d.get("nazwa", "zapas")`. Zamiast błędu dostaniesz zapas.',
 'auto = {"marka": "Fiat"}\nprint(auto.get("kolor", "nieznany"))   # nieznany',
 "Dopisz jedną linię, która wypisze telefon (tel) najemcy, a gdy go nie ma, tekst: brak",
 NAJ, NAJ + '\nprint(najemca.get("tel", "brak"))',
 ["Po `get` są nawiasy okrągłe, a w nich dwie rzeczy po przecinku.", '`print(najemca.get("tel", "brak"))`'],
 "Aplikacja sprawdziła też najemcę z telefonem. `get` działa w obu przypadkach.", [{"najemca": {"imie": "Jan", "tel": "600"}}], sciagawka=SZ)

# ---------------- Tydzień 1: Python ----------------
zadanie("p1-01", "Pierwsza funkcja: zużycie", 1,
 "Funkcja to przepis z nazwą. `def` ją zaczyna, w nawiasie są dane wejściowe, a `return` oddaje wynik. Wnętrze musi być wcięte o 4 spacje.",
 "def podwoj(liczba):\n    return liczba * 2\n\nprint(podwoj(5))   # 10",
 "Napisz funkcję zuzycie(stary, nowy), która zwraca różnicę między nowym a starym odczytem licznika.",
 "def zuzycie(stary, nowy):\n    # tu wpisz swój kod\n    pass",
 "def zuzycie(stary, nowy):\n    return nowy - stary",
 ["Usuń `pass` i komentarz. W ich miejsce wpisz linię zaczynającą się od `return`.", "Od nowego odczytu odejmij stary: `nowy - stary`."],
 "`return` oddaje wynik temu, kto wywołał funkcję. `print` tylko pokazuje go na ekranie, więc dalej nie da się go użyć.",
 ["zuzycie(120, 135)", "zuzycie(0, 48)", "zuzycie(310.5, 322)"])

zadanie("p1-02", "Ocena zużycia: if / elif / else", 1,
 "Python sprawdza warunki od góry i wchodzi tylko w pierwszy prawdziwy. Dlatego kolejność ma znaczenie.",
 'def ocena(punkty):\n    if punkty < 50:\n        return "za mało"\n    elif punkty < 80:\n        return "dobrze"\n    else:\n        return "super"',
 'Napisz funkcję ocen_zuzycie(zuzycie, limit). Ma zwrócić: "błąd odczytu" dla liczby ujemnej, "brak" dla zera, "wysokie" gdy zużycie jest większe od limitu, a w pozostałych przypadkach "norma".',
 "def ocen_zuzycie(zuzycie, limit):\n    # tu wpisz swój kod\n    pass",
 'def ocen_zuzycie(zuzycie, limit):\n    if zuzycie < 0:\n        return "błąd odczytu"\n    elif zuzycie == 0:\n        return "brak"\n    elif zuzycie > limit:\n        return "wysokie"\n    else:\n        return "norma"',
 ["Potrzebujesz jednego `if`, dwóch `elif` i jednego `else`. Porównanie „równe” to `==`.", "Zacznij od `if zuzycie < 0:`, potem `elif zuzycie == 0:`, potem `elif zuzycie > limit:`."],
 "Zużycie równe limitowi to nadal „norma”, bo warunek brzmi `>`, a nie `>=`. Takie granice warto zawsze sprawdzić.",
 ["ocen_zuzycie(12, 20)", "ocen_zuzycie(35, 20)", "ocen_zuzycie(0, 20)", "ocen_zuzycie(-4, 20)", "ocen_zuzycie(20, 20)"])

zadanie("p1-03", "Pętla: ile powyżej limitu", 1,
 "Typowy wzór: licznik zaczyna od 0, pętla przechodzi po liście, a warunek decyduje, kiedy dodać 1.",
 'def ile_parzystych(liczby):\n    ile = 0\n    for x in liczby:\n        if x % 2 == 0:\n            ile += 1\n    return ile',
 "Napisz funkcję ile_powyzej(zuzycia, limit), która zwraca, ile wartości na liście jest większych od limitu.",
 "def ile_powyzej(zuzycia, limit):\n    ile = 0\n    # tu wpisz pętlę\n    return ile",
 "def ile_powyzej(zuzycia, limit):\n    ile = 0\n    for z in zuzycia:\n        if z > limit:\n            ile += 1\n    return ile",
 ["Pętla: `for z in zuzycia:`, a w niej `if z > limit:`.", "`return ile` musi stać na równi z `for`, a nie wewnątrz pętli."],
 "Gdyby `return` był wcięty do środka pętli, funkcja skończyłaby się już po pierwszym elemencie.",
 ["ile_powyzej([5, 12, 30, 8], 10)", "ile_powyzej([1, 2, 3], 10)", "ile_powyzej([], 10)", "ile_powyzej([10, 11], 10)"])

zadanie("p1-04", "Lista: zużycie miesiąc po miesiącu", 2,
 "Nową listę budujesz tak: zacznij od pustej `[]` i dodawaj `append`. `range(1, len(lista))` daje numery od drugiego elementu do końca.",
 'imiona = ["Ala", "Olek", "Iga"]\nfor i in range(1, len(imiona)):\n    print(imiona[i - 1], "→", imiona[i])',
 "Lista zawiera kolejne stany licznika. Napisz funkcję zuzycia(odczyty), która zwraca listę różnic między sąsiednimi stanami. Dla [100, 110, 125] ma to być [10, 15].",
 "def zuzycia(odczyty):\n    wynik = []\n    # tu wpisz pętlę\n    return wynik",
 "def zuzycia(odczyty):\n    wynik = []\n    for i in range(1, len(odczyty)):\n        wynik.append(odczyty[i] - odczyty[i - 1])\n    return wynik",
 ["Zacznij pętlę od 1, bo pierwszy stan nie ma poprzednika: `for i in range(1, len(odczyty)):`", "W pętli dodaj różnicę: `wynik.append(odczyty[i] - odczyty[i - 1])`."],
 "Z n odczytów powstaje n − 1 różnic. Dla jednego odczytu pętla nie wykona się ani razu i wynik to pusta lista.",
 ["zuzycia([100, 110, 125])", "zuzycia([5, 5, 9, 20])", "zuzycia([300])", "zuzycia([])"])

zadanie("p1-05", "Słowniki: suma nieopłaconych faktur", 2,
 'Słownik trzyma pary klucz–wartość. Do wartości sięgasz przez klucz: `faktura["kwota"]`. Lista słowników to najczęstszy kształt danych z API.',
 'osoby = [{"imie": "Ala", "wiek": 30}, {"imie": "Olek", "wiek": 17}]\nfor o in osoby:\n    print(o["imie"], o["wiek"])',
 'Każda faktura to słownik z kluczami "nr", "kwota" i "oplacona" (True albo False). Napisz funkcję do_zaplaty(faktury), która zwraca sumę kwot faktur nieopłaconych.',
 "def do_zaplaty(faktury):\n    suma = 0\n    # tu wpisz swój kod\n    return suma",
 'def do_zaplaty(faktury):\n    suma = 0\n    for f in faktury:\n        if not f["oplacona"]:\n            suma += f["kwota"]\n    return suma',
 ['`f["oplacona"]` jest True albo False. Odwrócenie to `not f["oplacona"]`.', 'W warunku dodaj kwotę: `suma += f["kwota"]`.'],
 "`not` odwraca prawdę i fałsz. Nie trzeba pisać `== False`, bo wartość już jest typu bool.",
 [{"dane": 'faktury = [{"nr": "F1", "kwota": 200, "oplacona": True}, {"nr": "F2", "kwota": 150, "oplacona": False}, {"nr": "F3", "kwota": 50, "oplacona": False}]', "wywolanie": "do_zaplaty(faktury)"},
  {"dane": 'faktury = [{"nr": "F1", "kwota": 99.5, "oplacona": True}]', "wywolanie": "do_zaplaty(faktury)"},
  {"dane": 'faktury = [{"nr": "A", "kwota": 10.25, "oplacona": False}, {"nr": "B", "kwota": 5, "oplacona": False}]', "wywolanie": "do_zaplaty(faktury)"}])

zadanie("p1-06", "try / except: tekst na liczbę", 2,
 "`try` próbuje wykonać kod, a `except ValueError` przejmuje sterowanie, gdy zamiana się nie uda. Program się wtedy nie zatrzymuje.",
 'try:\n    wiek = int("abc")\nexcept ValueError:\n    wiek = None\nprint(wiek)   # None',
 'Odczyty przychodzą jako tekst, czasem z przecinkiem („12,5”), a czasem to śmieci („brak”). Napisz funkcję na_liczbe(tekst), która zwraca liczbę (float), a gdy się nie da, zwraca None.',
 "def na_liczbe(tekst):\n    # tu wpisz swój kod\n    pass",
 'def na_liczbe(tekst):\n    try:\n        return float(tekst.replace(",", "."))\n    except ValueError:\n        return None',
 ['Python nie zna przecinka w liczbach. Zamień go: `tekst.replace(",", ".")`.', "W `try:` zwróć `float(...)`, a w `except ValueError:` zwróć `None`."],
 "Łapiemy tylko `ValueError`, bo tego błędu się spodziewamy. Samo `except:` ukryłoby także prawdziwe pomyłki w kodzie.",
 ['na_liczbe("120")', 'na_liczbe("12,5")', 'na_liczbe("brak")', 'na_liczbe("")', 'na_liczbe("7.25")'])

zadanie("p1-07", "CSV: tekst na słownik", 3,
 '`splitlines()` tnie tekst na linie, a `split(";")` tnie linię na kawałki. `[1:]` pomija pierwszy element, czyli nagłówek.',
 'tekst = "imie;wiek\\nAla;30\\nOlek;17"\nfor linia in tekst.splitlines()[1:]:\n    imie, wiek = linia.split(";")\n    print(imie, int(wiek))',
 "Tekst ma nagłówek lokal;stan, a pod nim po jednym lokalu w linii. Napisz funkcję wczytaj_odczyty(tekst), która zwraca słownik {lokal: stan}. Stan ma być liczbą całkowitą.",
 "def wczytaj_odczyty(tekst):\n    odczyty = {}\n    # tu wpisz swój kod\n    return odczyty",
 'def wczytaj_odczyty(tekst):\n    odczyty = {}\n    for linia in tekst.splitlines()[1:]:\n        lokal, stan = linia.split(";")\n        odczyty[lokal] = int(stan)\n    return odczyty',
 ['Pętla: `for linia in tekst.splitlines()[1:]:`, a w niej `lokal, stan = linia.split(";")`.', "Zapis do słownika: `odczyty[lokal] = int(stan)`."],
 "Po `split` wszystko jest tekstem, nawet „120”. Bez `int()` późniejsze odejmowanie zakończyłoby się błędem TypeError.",
 [{"dane": 'tekst = "lokal;stan\\nM1;120\\nM2;98"', "wywolanie": "wczytaj_odczyty(tekst)"},
  {"dane": 'tekst = "lokal;stan\\nA7;5"', "wywolanie": "wczytaj_odczyty(tekst)"},
  {"dane": 'tekst = "lokal;stan"', "wywolanie": "wczytaj_odczyty(tekst)", "opis": "sam nagłówek, bez danych"}])

zadanie("p1-08", "Test tygodnia: średnie zużycie", 3,
 "To test: bez AI, najlepiej w 30 minut. Łączy pętlę, warunek i listę. Podpowiedzi są, ale spróbuj bez nich.",
 'def bezpieczne_dzielenie(a, b):\n    if b == 0:\n        return None\n    return a / b',
 "Lista zużyć zawiera błędne wartości: None (brak odczytu) i liczby ujemne. Napisz funkcję srednie_zuzycie(wartosci), która liczy średnią tylko z poprawnych. Gdy nie ma żadnej poprawnej, zwróć None. Zero jest poprawne.",
 "def srednie_zuzycie(wartosci):\n    # tu wpisz swój kod\n    pass",
 "def srednie_zuzycie(wartosci):\n    dobre = []\n    for w in wartosci:\n        if w is not None and w >= 0:\n            dobre.append(w)\n    if len(dobre) == 0:\n        return None\n    return sum(dobre) / len(dobre)",
 ["Najpierw zbierz poprawne wartości do osobnej listy. Warunek: `w is not None and w >= 0`.", "Przed dzieleniem sprawdź, czy lista nie jest pusta. Średnia to `sum(dobre) / len(dobre)`."],
 "Kolejność w warunku jest ważna: `w is not None` musi być pierwsze. Porównanie `None >= 0` rzuciłoby TypeError.",
 ["srednie_zuzycie([10, 20, 30])", "srednie_zuzycie([10, None, -5, 20])", "srednie_zuzycie([0, 8])", "srednie_zuzycie([None, -1])", "srednie_zuzycie([])"])

# ---------------- Tydzień 2: NumPy i Pandas ----------------
NP, PD = ("numpy",), ("pandas",)

zadanie("p2-01", "NumPy: działanie na całej tablicy", 1,
 "Tablica NumPy liczy wszystko naraz, bez pętli: `tablica * 2` mnoży każdy element. Zwykła lista razy 2 tylko by się powtórzyła.",
 "import numpy as np\n\nceny = np.array([10, 20, 30])\nprint(ceny + 5)            # [15 25 35]\nprint(np.round(ceny / 3, 2))",
 "Napisz funkcję koszty(zuzycia, stawka). Dostaje zwykłą listę, a zwraca tablicę NumPy z kosztami (zużycie razy stawka) zaokrąglonymi do 2 miejsc.",
 "import numpy as np\n\ndef koszty(zuzycia, stawka):\n    # tu wpisz swój kod\n    pass",
 "import numpy as np\n\ndef koszty(zuzycia, stawka):\n    tablica = np.array(zuzycia)\n    return np.round(tablica * stawka, 2)",
 ["Najpierw zamień listę: `tablica = np.array(zuzycia)`.", "Pomnóż całą tablicę i zaokrąglij: `np.round(tablica * stawka, 2)`."],
 "Bez `np.array` mnożenie listy przez ułamek dałoby TypeError. Tablica rozumie mnożenie jako działanie na każdym elemencie.",
 ["koszty([10, 20, 5], 1.5)", "koszty([3, 7], 0.333)", "koszty([0], 9.99)"], NP)

zadanie("p2-02", "NumPy: maska, czyli filtr", 2,
 "Porównanie tablicy daje tablicę True/False, zwaną maską. Maska w nawiasie kwadratowym zostawia tylko elementy z True.",
 "import numpy as np\n\nwiek = np.array([15, 30, 17, 42])\nmaska = wiek >= 18\nprint(maska)         # [False  True False  True]\nprint(wiek[maska])   # [30 42]",
 "Napisz funkcję powyzej_sredniej(zuzycia). Dostaje listę, a zwraca tablicę NumPy z wartościami większymi od średniej.",
 "import numpy as np\n\ndef powyzej_sredniej(zuzycia):\n    # tu wpisz swój kod\n    pass",
 "import numpy as np\n\ndef powyzej_sredniej(zuzycia):\n    tablica = np.array(zuzycia)\n    return tablica[tablica > tablica.mean()]",
 ["Średnia tablicy to `tablica.mean()`.", "Maskę wstaw w nawias: `tablica[tablica > tablica.mean()]`."],
 "Ten sam pomysł z maską działa w Pandas, więc filtrowanie tabel będzie już znajome.",
 ["powyzej_sredniej([10, 20, 60])", "powyzej_sredniej([1, 2, 3, 4])", "powyzej_sredniej([5, 5])"], NP)

DF = 'df = pd.DataFrame({"lokal": ["M1", "M2", "M3", "M4"], "miesiac": ["01", "01", "01", "01"], "zuzycie": [12, 45, 8, 30]})'
DF2 = 'df = pd.DataFrame({"lokal": ["A", "B", "C"], "miesiac": ["02", "02", "02"], "zuzycie": [7.5, 3, 19]})'
DFM = 'df = pd.DataFrame({"lokal": ["M1", "M2", "M1", "M2", "M3"], "miesiac": ["01", "01", "02", "02", "02"], "zuzycie": [10, 20, 14, 25, 9]})'

zadanie("p2-03", "Pandas: wybór kolumn i wierszy", 1,
 'Tabela Pandas to DataFrame. Jedna kolumna: `df["wiek"]`. Kilka kolumn: `df[["imie", "wiek"]]`, czyli lista w nawiasie. Pierwsze wiersze: `head(n)`.',
 'import pandas as pd\n\ndf = pd.DataFrame({\n    "imie": ["Ala", "Olek", "Iga"],\n    "wiek": [30, 17, 25],\n    "miasto": ["Tychy", "Bytom", "Zabrze"],\n})\nprint(df[["imie", "miasto"]].head(2))',
 'Tabela ma kolumny lokal, miesiac i zuzycie. Napisz funkcję podglad(df, n), która zwraca pierwsze n wierszy, ale tylko z kolumnami lokal i zuzycie (w tej kolejności).',
 "import pandas as pd\n\ndef podglad(df, n):\n    # tu wpisz swój kod\n    pass",
 'import pandas as pd\n\ndef podglad(df, n):\n    return df[["lokal", "zuzycie"]].head(n)',
 ["Kilka kolumn wymaga podwójnych nawiasów kwadratowych.", 'Najpierw kolumny, potem wiersze: `df[["lokal", "zuzycie"]].head(n)`.'],
 "Zewnętrzny nawias to „wybierz z tabeli”, a wewnętrzny to zwykła lista nazw kolumn.",
 [{"dane": DF, "wywolanie": "podglad(df, 2)"}, {"dane": DF, "wywolanie": "podglad(df, 3)"}, {"dane": DF2, "wywolanie": "podglad(df, 1)"}], PD)

zadanie("p2-04", "Pandas: filtr i sortowanie", 2,
 "Filtr działa jak maska w NumPy: `df[warunek]`. Sortowanie to `sort_values`, a `ascending=False` oznacza malejąco.",
 'import pandas as pd\n\ndf = pd.DataFrame({"imie": ["Ala", "Olek", "Iga"], "wiek": [30, 17, 25]})\ndorosli = df[df["wiek"] >= 18]\nprint(dorosli.sort_values("wiek"))',
 "Napisz funkcję wysokie(df, limit), która zwraca tylko wiersze ze zużyciem większym od limitu, posortowane od największego zużycia.",
 "import pandas as pd\n\ndef wysokie(df, limit):\n    # tu wpisz swój kod\n    pass",
 'import pandas as pd\n\ndef wysokie(df, limit):\n    wynik = df[df["zuzycie"] > limit]\n    return wynik.sort_values("zuzycie", ascending=False)',
 ['Filtr: `df[df["zuzycie"] > limit]`. Zapisz go w zmiennej.', 'Sortowanie: `.sort_values("zuzycie", ascending=False)`.'],
 "`sort_values` nie zmienia tabeli, tylko zwraca nową. Dlatego wynik trzeba zwrócić albo zapisać w zmiennej.",
 [{"dane": DF, "wywolanie": "wysokie(df, 10)"}, {"dane": DF, "wywolanie": "wysokie(df, 40)"}, {"dane": DF2, "wywolanie": "wysokie(df, 5)"}], PD)

zadanie("p2-05", "Pandas: nowa kolumna", 2,
 'Nową kolumnę tworzysz przez przypisanie: `df["nowa"] = ...`. Działa na wszystkich wierszach naraz. `df.copy()` robi kopię, żeby nie zmienić oryginału.',
 'import pandas as pd\n\ndf = pd.DataFrame({"towar": ["kawa", "sok"], "netto": [10, 4]})\nkopia = df.copy()\nkopia["brutto"] = kopia["netto"] * 1.23\nprint(kopia)',
 "Napisz funkcję dodaj_koszt(df, stawka), która zwraca kopię tabeli z nową kolumną koszt (zużycie razy stawka, zaokrąglone do 2 miejsc). Oryginalna tabela ma zostać bez zmian.",
 "import pandas as pd\n\ndef dodaj_koszt(df, stawka):\n    # tu wpisz swój kod\n    pass",
 'import pandas as pd\n\ndef dodaj_koszt(df, stawka):\n    wynik = df.copy()\n    wynik["koszt"] = (wynik["zuzycie"] * stawka).round(2)\n    return wynik',
 ["Zacznij od `wynik = df.copy()` i dalej pracuj na `wynik`.", 'Zaokrąglenie całej kolumny: `(wynik["zuzycie"] * stawka).round(2)`.'],
 "Bez `copy()` funkcja po cichu zmieniłaby tabelę, z której korzysta reszta programu. Takie błędy trudno znaleźć.",
 [{"dane": DF, "wywolanie": "dodaj_koszt(df, 1.5)"}, {"dane": DF2, "wywolanie": "dodaj_koszt(df, 0.777)"},
  {"dane": DF, "wywolanie": "(dodaj_koszt(df, 2), list(df.columns))[1]", "opis": "kolumny oryginalnej tabeli po wywołaniu"}], PD)

zadanie("p2-06", "Pandas: groupby, czyli suma na lokal", 2,
 'To odpowiednik tabeli przestawnej w Excelu: `df.groupby("kolumna")["liczby"].sum()` dzieli wiersze na grupy i sumuje każdą osobno.',
 'import pandas as pd\n\ndf = pd.DataFrame({\n    "dzial": ["IT", "HR", "IT"],\n    "godziny": [5, 3, 4],\n})\nprint(df.groupby("dzial")["godziny"].sum())',
 "Tabela ma wiele miesięcy dla każdego lokalu. Napisz funkcję suma_na_lokal(df), która zwraca łączne zużycie każdego lokalu.",
 "import pandas as pd\n\ndef suma_na_lokal(df):\n    # tu wpisz swój kod\n    pass",
 'import pandas as pd\n\ndef suma_na_lokal(df):\n    return df.groupby("lokal")["zuzycie"].sum()',
 ['Grupujesz po kolumnie `"lokal"`.', 'Po groupby wybierz kolumnę z liczbami i zsumuj: `["zuzycie"].sum()`.'],
 "Wynik to Series: po lewej nazwy lokali, po prawej sumy. Zamiast `sum()` można użyć też `mean()`, `max()` albo `count()`.",
 [{"dane": DFM, "wywolanie": "suma_na_lokal(df)"}, {"dane": DF2, "wywolanie": "suma_na_lokal(df)"}], PD)

LOK = 'lokale = pd.DataFrame({"lokal": ["M1", "M2"], "najemca": ["Nowak", "Kowalska"]})'
zadanie("p2-07", "Pandas: łączenie tabel (merge)", 2,
 '`merge` łączy dwie tabele po wspólnej kolumnie, jak WYSZUKAJ.PIONOWO w Excelu. `how="left"` zostawia wszystkie wiersze z lewej tabeli, nawet bez pary.',
 'import pandas as pd\n\nzam = pd.DataFrame({"kod": ["A", "B"], "szt": [2, 5]})\nceny = pd.DataFrame({"kod": ["A"], "cena": [10]})\nprint(zam.merge(ceny, on="kod", how="left"))',
 "Napisz funkcję dodaj_najemce(df, lokale), która do tabeli zużycia dołącza kolumnę najemca z tabeli lokale. Mają zostać wszystkie odczyty, także z lokali bez najemcy.",
 "import pandas as pd\n\ndef dodaj_najemce(df, lokale):\n    # tu wpisz swój kod\n    pass",
 'import pandas as pd\n\ndef dodaj_najemce(df, lokale):\n    return df.merge(lokale, on="lokal", how="left")',
 ['Wspólna kolumna to `"lokal"`, czyli `on="lokal"`.', '`df.merge(lokale, on="lokal", how="left")`'],
 'Domyślnie merge działa jak `how="inner"` i po cichu wyrzuca wiersze bez pary. Zniknęłyby odczyty M3. Brak pary to NaN.',
 [{"dane": DFM + "\n" + LOK, "wywolanie": "dodaj_najemce(df, lokale)"}, {"dane": DF + "\n" + LOK, "wywolanie": "dodaj_najemce(df, lokale)"}], PD)

zadanie("p2-08", "Test tygodnia: raport z CSV", 3,
 "To test: bez AI, najlepiej w 45 minut. `pd.read_csv` czyta plik, a `io.StringIO(tekst)` pozwala mu czytać zwykły tekst. `.agg` liczy kilka rzeczy naraz.",
 'import io\nimport pandas as pd\n\ntekst = "dzial;godziny\\nIT;5\\nHR;3\\nIT;4"\ndf = pd.read_csv(io.StringIO(tekst), sep=";")\nrap = df.groupby("dzial")["godziny"].agg(["min", "max"])\nprint(rap.reset_index())',
 "Tekst CSV ma kolumny lokal;miesiac;zuzycie, a część wartości zużycia jest pusta. Napisz funkcję raport(tekst): wczytaj tabelę, usuń wiersze bez zużycia i zwróć tabelę z kolumnami lokal, sum i mean, posortowaną malejąco po sum.",
 "import io\nimport pandas as pd\n\ndef raport(tekst):\n    # tu wpisz swój kod\n    pass",
 'import io\nimport pandas as pd\n\ndef raport(tekst):\n    df = pd.read_csv(io.StringIO(tekst), sep=";")\n    df = df.dropna(subset=["zuzycie"])\n    wynik = df.groupby("lokal")["zuzycie"].agg(["sum", "mean"])\n    return wynik.reset_index().sort_values("sum", ascending=False)',
 ['Puste wiersze usuwa `df.dropna(subset=["zuzycie"])`.', 'Dwie statystyki: `.agg(["sum", "mean"])`. Potem `.reset_index()`, żeby lokal znów był zwykłą kolumną, i `sort_values`.'],
 "`reset_index()` zamienia nazwy grup z powrotem w kolumnę. Bez tego w wyniku brakowałoby kolumny lokal.",
 [{"dane": 'tekst = "lokal;miesiac;zuzycie\\nM1;01;10\\nM2;01;30\\nM1;02;14\\nM2;02;"', "wywolanie": "raport(tekst)"},
  {"dane": 'tekst = "lokal;miesiac;zuzycie\\nA;01;5.5\\nB;01;\\nC;01;7\\nC;02;9"', "wywolanie": "raport(tekst)"}], PD)


# ---------------- Plan 8 tygodni ----------------
def dzien(nazwa, tekst, *zadania):
    return {"dzien": nazwa, "tekst": tekst, "zadania": list(zadania)}


TYGODNIE = [
 dict(tytul="Pierwsze kroki", gdzie="telefon albo Mac", dni=[
  dzien("Dzień 1.", "Wypisywanie tekstu i liczb.", "p0-01", "p0-02", "p0-03", "p0-04"),
  dzien("Dzień 2.", "Zmienne, czyli pudełka z nazwą.", "p0-05", "p0-06", "p0-07", "p0-08"),
  dzien("Dzień 3.", "Warunek if i wcięcia.", "p0-09", "p0-10", "p0-11", "p0-12"),
  dzien("Dzień 4.", "Lista i pętla for.", "p0-13", "p0-14", "p0-15", "p0-16"),
  dzien("Dzień 5.", "Pierwsza funkcja.", "p0-17", "p0-18", "p0-19", "p0-20"),
  dzien("Dzień 6.", "Podchwytliwe: słowniki w słownikach i inne pułapki.", *[f"p0-{n}" for n in range(21, 29)])],
  test="Czyszczę zadania „Napisz sam” (↺ Od nowa) i piszę je jeszcze raz bez podpowiedzi."),
 dict(tytul="Python: pisanie od zera", gdzie="aplikacja + Mac", dni=[
  dzien("pon.", "Zainstaluj na Macu Pythona, VS Code i Jupyter. Napisz pierwszą funkcję.", "p1-01"),
  dzien("wt.", "Zmienne, warunki i pętle.", "p1-02", "p1-03"),
  dzien("śr.", "Listy i słowniki.", "p1-04", "p1-05"),
  dzien("czw.", "Funkcje i obsługa błędów (try/except).", "p1-06"),
  dzien("sob.", "Dane z CSV. Potem to samo na Macu, na prawdziwym pliku.", "p1-07"),
  dzien("niedz.", "Git na Macu: init, add, commit. Potem test tygodnia.", "p1-08")],
  test="Zadanie „Średnie zużycie” zaliczone bez AI, w 30 minut."),
 dict(tytul="NumPy i Pandas", gdzie="aplikacja + Mac", dni=[
  dzien("pon.", "NumPy: działania na całych tablicach i maski.", "p2-01", "p2-02"),
  dzien("wt.", "Pandas: wczytanie tabeli, wybór kolumn i wierszy.", "p2-03"),
  dzien("śr.", "Filtrowanie, sortowanie i nowe kolumny.", "p2-04", "p2-05"),
  dzien("czw.", "Grupowanie i łączenie tabel.", "p2-06", "p2-07"),
  dzien("sob.", "Na Macu: zużycie na lokal i miesiąc z własnego pliku, wartości odstające."),
  dzien("niedz.", "Na Macu: 3 wykresy w matplotlib. Potem test tygodnia.", "p2-08")],
  test="Zadanie „Raport z CSV” zaliczone bez AI, w 45 minut."),
 dict(tytul="Dane z baterii", gdzie="Mac", wkrotce="4 zadania na małej próbce danych", dni=[
  dzien("pon.", "Teoria: cykl, pojemność, napięcie, SoH (stan zdrowia baterii)."),
  dzien("wt.", "Pobierz dane NASA o starzeniu baterii i wczytaj plik .mat (scipy.io.loadmat)."),
  dzien("śr.", "Struktura danych: ładowanie, rozładowanie, impedancja."),
  dzien("czw.", "Jedna bateria zamieniona w tabelę Pandas."),
  dzien("sob.", "Funkcja, która wczytuje 4 baterie do jednej tabeli."),
  dzien("niedz.", "Wykres: pojemność a numer cyklu.")],
  test="Wyjaśniam własnymi słowami, co pokazuje wykres i czemu pojemność czasem chwilowo rośnie."),
 dict(tytul="Czyszczenie danych pomiarowych", gdzie="aplikacja + Mac", wkrotce="8 zadań z szeregów czasowych", dni=[
  dzien("pon.", "Znaczniki czasu, sortowanie, duplikaty."),
  dzien("wt.", "Braki danych: usunąć czy uzupełnić."),
  dzien("śr.", "Resampling i interpolacja, czyli wspólna siatka czasu."),
  dzien("czw.", "Szum, wartości odstające, średnia krocząca."),
  dzien("sob.", "Cechy każdego cyklu: czas rozładowania, średnie napięcie, maks. temperatura."),
  dzien("niedz.", "Zapis czystej tabeli i opis kroków w README.")],
  test="Jeden notatnik przechodzi od surowych plików do czystej tabeli bez ręcznych poprawek."),
 dict(tytul="scikit-learn: pierwszy model", gdzie="aplikacja + Mac", wkrotce="6 zadań ze scikit-learn", dni=[
  dzien("pon.", "Czym jest model, cecha i wynik. Zbiór treningowy i testowy."),
  dzien("wt.", "Regresja liniowa."),
  dzien("śr.", "Metryki: MAE i RMSE, czyli o ile model się myli."),
  dzien("czw.", "Przeuczenie, czyli nauka na pamięć."),
  dzien("sob.", "Model przewidujący pojemność i prosty punkt odniesienia do porównania."),
  dzien("niedz.", "Wykres: prognoza a prawda.")],
  test="Mówię, o ile Ah myli się model i czy jest lepszy od punktu odniesienia."),
 dict(tytul="Uczciwe sprawdzanie modelu", gdzie="aplikacja + Mac", wkrotce="6 zadań z walidacji", dni=[
  dzien("pon.", "Wyciek danych: czemu nie wolno mieszać cykli tej samej baterii."),
  dzien("wt.", "Walidacja: jedna bateria do testu (LeaveOneGroupOut)."),
  dzien("śr.", "Las losowy (Random Forest)."),
  dzien("czw.", "Skalowanie i Pipeline."),
  dzien("sob.", "Porównanie 3 modeli w jednej tabeli."),
  dzien("niedz.", "Wnioski: ważne cechy i miejsca, w których model się myli.")],
  test="Wyjaśniam w minutę, czym jest wyciek danych."),
 dict(tytul="PyTorch: mała sieć", gdzie="Mac", wkrotce="kod do przepisania z objaśnieniami", dni=[
  dzien("pon.", "Tensory, czyli tablice jak w NumPy."),
  dzien("wt.", "Dataset i DataLoader."),
  dzien("śr.", "Mała sieć: nn.Module, Linear, ReLU."),
  dzien("czw.", "Pętla treningowa: prognoza → błąd → backward → krok."),
  dzien("sob.", "Sieć na tabeli z tygodnia 4."),
  dzien("niedz.", "Wykres błędu treningowego i walidacyjnego.")],
  test="Piszę pętlę treningową z pamięci i objaśniam każdą linię."),
 dict(tytul="Domknięcie projektu", gdzie="Mac", dni=[
  dzien("pon.", "Ta sama walidacja co w tygodniu 6: sieć kontra las losowy."),
  dzien("wt.", "Zapis i wczytanie modelu. Opcjonalnie eksport do ONNX."),
  dzien("śr.", "Poprawki. Opcjonalnie sieć LSTM."),
  dzien("czw.", "README: problem, dane, metoda, wyniki, ograniczenia."),
  dzien("sob.", "Uruchom wszystko od zera i opublikuj projekt na GitHubie."),
  dzien("niedz.", "Opowiedz o projekcie na głos w 5 minut.")],
  test="Inna osoba uruchamia projekt według README."),
]

if __name__ == "__main__":
    for nr, t in enumerate(TYGODNIE):
        t["nr"] = nr
        for i, d in enumerate(t["dni"], 1):
            d["id"] = f"t{nr}-d{i}"
    plan = {"start": "2027-01-04", "tygodnie": TYGODNIE}
    (DATA / "plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (DATA / "pisanie.json").write_text(json.dumps(Z, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(len(Z), "zadań,", len(TYGODNIE), "tygodni")
