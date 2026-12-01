"""Cała treść ćwiczeń z wariantami (szablony {{x}} i {{= wyrażenie}})."""
import json, sys

E = []

def _baza(id, typ, temat, poziom, tytul, kod, linie, podpowiedzi, wyjasnienie, pulapka, warianty, **dod):
    kod = kod.strip("\n")
    n = len(kod.split("\n"))
    assert len(linie) == n, (id, len(linie), n)
    assert len(podpowiedzi) == 2, id
    assert len(warianty) >= 2, id
    klucze = set(warianty[0])
    for w in warianty:
        assert set(w) == klucze, (id, w)
    E.append({"id": id, "typ": typ, "temat": temat, "poziom": poziom, "tytul": tytul, "kod": kod,
              "podpowiedzi": podpowiedzi, "linie": {str(i + 1): t for i, t in enumerate(linie)},
              "wyjasnienie": wyjasnienie, "pulapka": pulapka, **dod, "warianty": warianty})

def P(id, temat, poziom, tytul, kod, linie, podp, wyj, pulapka, warianty):
    _baza(id, "przewidz", temat, poziom, tytul, kod, linie, podp, wyj, pulapka, warianty)

def B(id, temat, poziom, tytul, cel, kod, linia_bledu, poprawka, rodzaj, linie, podp, wyj, warianty):
    _baza(id, "znajdz_blad", temat, poziom, tytul, kod, linie, podp, wyj, None, warianty,
          cel=cel, linia_bledu=linia_bledu, poprawka=poprawka, rodzaj=rodzaj)

def W(id, temat, poziom, tytul, kod, linie, podp, wzorzec, punkty, warianty):
    _baza(id, "wyjasnij", temat, poziom, tytul, kod, linie, podp, wzorzec, None, warianty, punkty=punkty)

def S(id, temat, poziom, tytul, kod, sledz, linie, podp, wyj, warianty):
    _baza(id, "sledz", temat, poziom, tytul, kod, linie, podp, wyj, None, warianty, sledz=sledz)

LISTA = "{{= ', '.join(str(x) for x in lista)}}"  # lista liczb słownie: 10, 20, 30

# =====================================================================
# PRZEWIDŹ WYNIK
# =====================================================================
P("start-01", "start", 1, "Pierwszy print", '''
print("{{a}}")
print("{{b}}")
''', ["[[print]] wypisuje na ekran tekst z nawiasu. Cudzysłowy oznaczają [[string|tekst]] i nie są wypisywane.",
      "Drugi print wypisuje kolejną linię — każdy print zaczyna nową linię."],
 ["Każdy print to jedna linia wyniku.", "Wypisz dwa teksty, każdy w osobnej linii, bez cudzysłowów."],
 "Linia 1 wypisuje „{{a}}”, linia 2 „{{b}}”. Cudzysłowy tylko mówią Pythonowi, że to tekst — nie trafiają na ekran.", None,
 [{"a": "Dzień dobry", "b": "Odczyt licznika"}, {"a": "Rachunek za wodę", "b": "Termin: 10 dni"}, {"a": "Lokal nr 12", "b": "Saldo: 0 zł"}])

P("start-02", "start", 1, "Zmienna", '''
{{n}} = {{w}}
print({{n}})
''', ["Tworzymy [[zmienna|zmienną]] o nazwie {{n}} i wkładamy do niej liczbę {{w}}.",
      "print wypisuje WARTOŚĆ zmiennej (bez cudzysłowów, więc to nazwa, a nie tekst)."],
 ["{{n}} w linii 2 nie ma cudzysłowów — to nazwa zmiennej, nie tekst.", "Wypisze się to, co włożono do zmiennej w linii 1."],
 "Linia 1 zapisuje {{w}} w zmiennej {{n}}. Linia 2 wypisuje jej zawartość: {{w}}. Gdyby było print(\"{{n}}\") — z cudzysłowami — wypisałoby się słowo {{n}}.", None,
 [{"n": "licznik", "w": "120"}, {"n": "stawka", "w": "35"}, {"n": "lokal", "w": "14"}])

P("start-03", "start", 1, "Zmiana wartości", '''
zuzycie = {{a}}
zuzycie = {{b}}
print("Zużycie:", zuzycie)
''', ["Zmienna zuzycie dostaje wartość {{a}}.",
      "Ta sama zmienna dostaje nową wartość {{b}} — stara ({{a}}) jest zastąpiona.",
      "print z kilkoma elementami po przecinku wypisuje je w jednej linii, oddzielone spacją."],
 ["Zmienna pamięta tylko ostatnio przypisaną wartość.", "Przecinek w print daje jedną spację między elementami."],
 "Linia 2 nadpisuje wartość z linii 1, więc zuzycie = {{b}}. Linia 3 łączy tekst i liczbę spacją: „Zużycie: {{b}}”.", None,
 [{"a": "35", "b": "40"}, {"a": "12", "b": "9"}, {"a": "100", "b": "85"}])

P("typy-01", "typy", 1, "Liczby i typ", '''
cena = {{c}}
ilosc = {{i}}
print(cena * ilosc)
print(type(cena))
''', ["Zmienna cena = {{c}} ({{opis}}).", "Zmienna ilosc = {{i}}.", "* to mnożenie. Wypisze wynik działania.",
      "type() mówi, jakiego [[typ|typu]] jest wartość."],
 ["Linia 3 to zwykłe mnożenie.", "type(cena) wypisuje się jako <class 'nazwa_typu'> — czy cena ma kropkę?"],
 "Linia 3: {{c}} * {{i}} = {{= c * i}}. Linia 4: cena to {{opis}}, więc Python wypisuje <class '{{typ}}'>.", None,
 [{"c": "10", "i": "3", "typ": "int", "opis": "liczba całkowita, [[int]]"},
  {"c": "12.5", "i": "2", "typ": "float", "opis": "liczba z kropką, [[float]]"},
  {"c": "7", "i": "6", "typ": "int", "opis": "liczba całkowita, [[int]]"}])

P("typy-02", "typy", 2, "Liczba czy tekst?", '''
mieszkania = {{a}}
budynki = {{b}}
print(mieszkania + budynki)
print("{{a}}" + "{{b}}")
''', ["Liczba {{a}} (bez cudzysłowów).", "Liczba {{b}}.", "+ na dwóch liczbach to dodawanie.",
      "+ na dwóch [[string|tekstach]] (w cudzysłowach) to SKLEJANIE, a nie dodawanie."],
 ["Porównaj linie 3 i 4: czym różnią się wartości po obu stronach +?", "Tekst + tekst = teksty połączone jeden za drugim."],
 "Linia 3 dodaje liczby: {{= a + b}}. Linia 4 ma teksty (cudzysłowy), więc + je skleja: „{{a}}{{b}}”.",
 "+ działa inaczej dla liczb (dodaje) i tekstów (skleja).",
 [{"a": "72", "b": "14"}, {"a": "30", "b": "5"}, {"a": "8", "b": "120"}])

P("typy-03", "typy", 3, "Trzy rodzaje dzielenia", '''
faktury = {{f}}
osoby = {{o}}
print(faktury / osoby)
print(faktury // osoby)
print(faktury % osoby)
''', ["{{f}} faktur.", "{{o}} osoby do podziału.", "/ to zwykłe dzielenie — wynik zawsze z kropką ([[float]]).",
      "// to dzielenie całkowite — ile CAŁYCH razy {{o}} mieści się w {{f}}.", "% to reszta z dzielenia — co zostaje po podziale."],
 ["/ daje ułamek, // ucina część po kropce, % daje resztę.", "{{f}} = {{= f // o}} × {{o}} + {{= f % o}}."],
 "Linia 3: {{f}} / {{o}} = {{= f / o}}. Linia 4: {{f}} // {{o}} = {{= f // o}} (każdy dostaje {{= f // o}} całe). Linia 5: {{f}} % {{o}} = {{= f % o}} (tyle zostaje).",
 "/ i // dają różne wyniki; Python pisze ułamki z kropką, nie przecinkiem.",
 [{"f": "7", "o": "2"}, {"f": "10", "o": "4"}, {"f": "9", "o": "4"}])

P("if-01", "if", 1, "Prosty warunek", '''
odczyt = {{o}}
if odczyt > {{p}}:
    print("Wysokie zużycie")
print("Koniec")
''', ["Zmienna odczyt = {{o}}.", "[[if]] sprawdza warunek: czy {{o}} > {{p}}? Dwukropek kończy warunek.",
      "Ta linia jest [[wciecie|wcięta]] — wykona się tylko, gdy warunek jest prawdziwy.",
      "Ta linia NIE jest wcięta — wykona się zawsze, niezależnie od warunku."],
 ["Czy {{o}} jest większe od {{p}}?", "Linia 4 nie należy do if — wykona się zawsze."],
 "{{o}} > {{p}} to {{= 'prawda, więc wykona się linia 3 („Wysokie zużycie”)' if o > p else 'fałsz, więc linia 3 zostaje pominięta'}}. Linia 4 jest poza if i wypisuje „Koniec” zawsze.", None,
 [{"o": "250", "p": "200"}, {"o": "150", "p": "200"}, {"o": "300", "p": "250"}])

P("if-02", "if", 2, "Tekst a liczba", '''
numer = "{{n}}"
if numer == {{n}}:
    print("Mieszkanie {{n}}")
else:
    print("Nie znaleziono")
''', ["numer to TEKST \"{{n}}\" (w cudzysłowach), nie liczba.", "== porównuje, czy dwie wartości są równe. Tu: tekst \"{{n}}\" z liczbą {{n}}.",
      "Wykona się, gdy porównanie da prawdę.", "[[else]] — „w przeciwnym razie”.", "Wykona się, gdy porównanie da fałsz."],
 ["Spójrz na cudzysłowy w linii 1 i ich brak w linii 2.", "Dla Pythona tekst \"{{n}}\" i liczba {{n}} to dwie różne rzeczy."],
 "W linii 1 numer to tekst \"{{n}}\". W linii 2 porównujemy go z liczbą {{n}} — różne [[typ|typy]], więc wynik to fałsz i wykonuje się else (linia 5): „Nie znaleziono”.",
 "Tekst \"{{n}}\" ≠ liczba {{n}}. Częsty błąd przy danych z formularzy i arkuszy, gdzie liczby przychodzą jako tekst.",
 [{"n": "5"}, {"n": "12"}, {"n": "3"}])

P("if-03", "if", 3, "Kolejność elif", '''
zuzycie = {{z}}
if zuzycie > {{lo}}:
    print("średnie")
elif zuzycie > {{hi}}:
    print("wysokie")
else:
    print("niskie")
''', ["zuzycie = {{z}}.", "Pierwszy warunek: czy {{z}} > {{lo}}?", "Wykona się, jeśli pierwszy warunek jest prawdziwy.",
      "[[elif]] sprawdzany jest TYLKO wtedy, gdy poprzedni warunek był fałszywy.", "Wykona się, gdy pierwszy był fałszywy, a ten prawdziwy.",
      "else — gdy żaden wcześniejszy warunek nie był prawdziwy.", "Wykona się, gdy wszystkie warunki były fałszywe."],
 ["Python sprawdza warunki od góry i zatrzymuje się na PIERWSZYM prawdziwym.", "{{z}} > {{lo}} to prawda — reszta jest pomijana."],
 "Linia 2: {{z}} > {{lo}} to prawda, więc wypisuje się „średnie” (linia 3) i Python pomija elif i else — choć {{z}} > {{hi}} też jest prawdą. Żeby działało sensownie, najpierw trzeba sprawdzać > {{hi}}.",
 "if/elif/else wykonuje tylko pierwszą pasującą gałąź — kolejność warunków ma znaczenie.",
 [{"z": "120", "lo": "50", "hi": "100"}, {"z": "80", "lo": "30", "hi": "60"}, {"z": "250", "lo": "100", "hi": "200"}])

P("petle-01", "petle", 1, "Pętla po liście", '''
for najemca in [{{lista}}]:
    print("Rachunek dla", najemca)
''', ["[[for]] bierze po kolei każdy element [[lista|listy]] i wkłada go do zmiennej najemca.",
      "Wcięta linia wykonuje się raz dla każdego elementu."],
 ["Lista ma {{= len(lista)}} elementy, więc linia 2 wykona się {{= len(lista)}} razy.", "Za pierwszym razem najemca = \"{{= lista[0]}}\", potem kolejne imiona."],
 "Pętla wykonuje linię 2 dla każdego imienia po kolei: {{= ', '.join('„Rachunek dla ' + x + '”' for x in lista)}}.", None,
 [{"lista": "\"Anna\", \"Jan\""}, {"lista": "\"Ewa\", \"Piotr\", \"Ola\""}, {"lista": "\"Marek\", \"Zofia\""}])

P("petle-02", "petle", 2, "range", '''
for i in range({{a}}, {{b}}):
    print("Piętro", i)
''', ["[[range]]({{a}}, {{b}}) daje liczby od {{a}} do {{= b - 1}} — górna granica ({{b}}) NIE jest wliczana.",
      "Wypisuje numer piętra w każdym obrocie pętli."],
 ["range({{a}}, {{b}}) zaczyna od {{a}}.", "Ostatnia liczba z range({{a}}, {{b}}) to {{= b - 1}}, nie {{b}}."],
 "range({{a}}, {{b}}) to {{= ', '.join(str(i) for i in range(a, b))}} — bez {{b}}. Każda liczba daje linię „Piętro …”.",
 "range nie zawiera górnej granicy.",
 [{"a": "1", "b": "4"}, {"a": "2", "b": "5"}, {"a": "0", "b": "3"}])

P("petle-03", "petle", 3, "Sumowanie i wcięcie", '''
odczyty = [{{x}}, {{y}}, {{z}}]
suma = 0
for o in odczyty:
    suma = suma + o
    print(suma)
''', ["Lista trzech odczytów.", "Zaczynamy sumę od zera.", "Pętla po kolejnych odczytach.", "Dodajemy bieżący odczyt do sumy.",
      "print jest WCIĘTY — należy do pętli, więc wykona się w każdym obrocie."],
 ["Ile razy wykona się linia 5? Spójrz na jej wcięcie.", "Po każdym obrocie: {{x}}, potem {{x}}+{{y}}, potem {{= x + y}}+{{z}}."],
 "print w linii 5 jest wcięty, więc wypisuje sumę po każdym kroku: {{x}}, {{= x + y}}, {{= x + y + z}}. Gdyby nie był wcięty, wypisałby tylko {{= x + y + z}}.",
 "Wcięcie decyduje, czy linia jest w pętli.",
 [{"x": "10", "y": "20", "z": "30"}, {"x": "5", "y": "15", "z": "25"}, {"x": "100", "y": "50", "z": "25"}])

P("listy-01", "listy", 1, "Pierwszy element", '''
liczniki = [{{lista}}]
print(liczniki[0])
print(len(liczniki))
''', ["[[lista|Lista]] tekstów w nawiasach kwadratowych.", "[0] pobiera element o [[indeks|indeksie]] 0 — czyli PIERWSZY (liczymy od zera).",
      "[[len]] zwraca liczbę elementów listy."],
 ["W Pythonie numeracja elementów zaczyna się od 0.", "Policz elementy listy w linii 1."],
 "Linia 2: indeks 0 to pierwszy element — „{{= lista[0]}}”. Linia 3: lista ma {{= len(lista)}} elementy, więc {{= len(lista)}}.", None,
 [{"lista": "\"woda\", \"prąd\", \"gaz\""}, {"lista": "\"A\", \"B\", \"C\", \"D\""}, {"lista": "\"gaz\", \"woda\""}])

P("listy-02", "listy", 2, "Ostatni i za daleko", '''
odczyty = [{{lista}}]
print(odczyty[-1])
print(odczyty[{{= len(lista)}}])
''', ["Lista {{= len(lista)}} odczytów: indeksy od 0 do {{= len(lista) - 1}}.", "Indeks -1 oznacza OSTATNI element.",
      "Indeks {{= len(lista)}} nie istnieje (ostatni to {{= len(lista) - 1}}) — Python zgłosi [[wyjatek|wyjątek]]."],
 ["Ile indeksów ma lista z {{= len(lista)}} elementami? (od 0)", "Odczyt spoza listy kończy się IndexError — wpisz go jako ostatnią linię."],
 "Linia 2 wypisuje {{= lista[-1]}} (ostatni element). Linia 3 sięga po indeks {{= len(lista)}}, a lista ma tylko 0–{{= len(lista) - 1}} → IndexError i program się zatrzymuje.",
 "Lista z {{= len(lista)}} elementami nie ma indeksu {{= len(lista)}}.",
 [{"lista": "105, 110, 118"}, {"lista": "7, 9"}, {"lista": "40, 41, 42, 43"}])

P("listy-03", "listy", 3, "Kopia czy ta sama lista?", '''
stare = [{{lista}}]
nowe = stare
nowe.append({{x}})
print(stare)
''', ["Tworzymy listę.", "To NIE kopiuje listy — nowe i stare to dwie nazwy TEJ SAMEJ listy.",
      "[[append]] dodaje {{x}} na koniec listy (tej jednej, wspólnej).", "Wypisujemy listę przez nazwę stare."],
 ["Czy linia 2 tworzy nową listę?", "Zmiana przez jedną nazwę jest widoczna przez drugą."],
 "Linia 2 nie robi kopii — obie nazwy wskazują tę samą listę. Linia 3 dopisuje {{x}}, więc stare też ma {{= list(lista) + [x]}}. Kopię robi się np. stare.copy().",
 "Przypisanie listy do nowej zmiennej nie tworzy kopii.",
 [{"lista": "1, 2, 3", "x": "4"}, {"lista": "10, 20", "x": "30"}, {"lista": "7, 8", "x": "9"}])

P("slowniki-01", "slowniki", 1, "Dane najemcy", '''
najemca = {"imie": "{{imie}}", "lokal": {{lokal}}}
print(najemca["imie"])
print(najemca["lokal"])
''', ["[[slownik|Słownik]]: pary [[klucz]] → wartość, w nawiasach klamrowych.", "Pobieramy wartość spod klucza \"imie\".",
      "Pobieramy wartość spod klucza \"lokal\"."],
 ["Słownik działa jak tabelka: nazwa pola → wartość.", "Pod \"imie\" jest {{imie}}, pod \"lokal\" {{lokal}}."],
 "Linia 2 wypisuje „{{imie}}”, linia 3 wypisuje {{lokal}}. Do wartości w słowniku sięga się po nazwie klucza, nie po numerze.", None,
 [{"imie": "Anna", "lokal": "12"}, {"imie": "Jan", "lokal": "7"}, {"imie": "Ola", "lokal": "21"}])

P("slowniki-02", "slowniki", 2, "Odpowiedź z API", '''
odp = {"status": "ok", "dane": {"{{k}}": {{w}}}}
print(odp["dane"]["{{k}}"])
print(odp.get("{{brak}}", "brak"))
''', ["Słownik w słowniku — tak wygląda typowa odpowiedź [[json|JSON]] z API.",
      "Najpierw bierzemy odp[\"dane\"] (wewnętrzny słownik), potem z niego [\"{{k}}\"].",
      "[[get]] pobiera klucz, a gdy go nie ma — zwraca wartość zapasową (tu \"brak\") zamiast błędu."],
 ["Czytaj linię 2 od lewej: najpierw \"dane\", potem \"{{k}}\".", "Klucza \"{{brak}}\" nie ma w słowniku — get zwróci drugą wartość."],
 "Linia 2: odp[\"dane\"] to wewnętrzny słownik, a z niego [\"{{k}}\"] to {{w}}. Linia 3: klucza \"{{brak}}\" nie ma, więc get zwraca zapasowe „brak” — bez błędu.",
 "get() nie rzuca błędu przy braku klucza, a [\"klucz\"] rzuca KeyError.",
 [{"k": "kurs", "w": "4.31", "brak": "blad"}, {"k": "saldo", "w": "-50", "brak": "uwagi"}, {"k": "stawka", "w": "12.5", "brak": "error"}])

P("slowniki-03", "slowniki", 3, "Wielkość liter w kluczu", '''
stawki = {"{{k1}}": {{a}}, "{{k2}}": {{b}}}
stawki["{{k3}}"] = {{c}}
print(len(stawki))
print(stawki["{{zly}}"])
''', ["Słownik z dwiema stawkami.", "Przypisanie do nowego klucza DODAJE go do słownika.", "len słownika = liczba kluczy.",
      "Szukamy klucza \"{{zly}}\"."],
 ["Ile kluczy jest po linii 2?", "Czy \"{{zly}}\" i \"{{k1}}\" to ten sam klucz?"],
 "Linia 2 dodaje trzeci klucz, więc linia 3 wypisuje 3. Linia 4 szuka \"{{zly}}\", a w słowniku jest \"{{k1}}\" — wielkość liter ma znaczenie → KeyError.",
 "Klucze rozróżniają wielkie i małe litery.",
 [{"k1": "woda", "k2": "gaz", "k3": "prad", "zly": "Woda", "a": "12.5", "b": "3.2", "c": "0.9"},
  {"k1": "gaz", "k2": "woda", "k3": "cieplo", "zly": "GAZ", "a": "3.2", "b": "12.5", "c": "45"},
  {"k1": "prad", "k2": "gaz", "k3": "woda", "zly": "Prad", "a": "0.9", "b": "3.2", "c": "12.5"}])

P("funkcje-01", "funkcje", 1, "Funkcja liczy koszt", '''
def koszt(zuzycie, stawka):
    return zuzycie * stawka

print(koszt({{a}}, {{b}}))
''', ["[[def]] definiuje [[funkcja|funkcję]] koszt z dwoma [[argument|argumentami]]. Sama definicja nic nie wypisuje.",
      "[[return]] oddaje wynik mnożenia temu, kto wywołał funkcję.", "Pusta linia — tylko dla czytelności.",
      "Wywołujemy funkcję z {{a}} i {{b}}, a jej wynik wypisujemy."],
 ["Linie 1–2 to tylko przepis — działają dopiero przy wywołaniu w linii 4.", "zuzycie = {{a}}, stawka = {{b}}."],
 "Linia 4 wywołuje koszt({{a}}, {{b}}): zuzycie = {{a}}, stawka = {{b}}, return oddaje {{= a * b}}, a print je wypisuje.", None,
 [{"a": "10", "b": "3"}, {"a": "4", "b": "25"}, {"a": "7", "b": "8"}])

P("funkcje-02", "funkcje", 2, "Zapomniany return", '''
def dodaj_vat(kwota):
    wynik = kwota * 1.23

brutto = dodaj_vat({{k}})
print(brutto)
''', ["Definicja funkcji z jednym argumentem.", "Liczy wynik, ale go NIE zwraca — brak return.", "Pusta linia.",
      "brutto dostaje to, co zwróci funkcja.", "Wypisujemy brutto."],
 ["Czy w funkcji jest słowo return?", "Funkcja bez return zwraca specjalną wartość „nic” — [[none|None]]."],
 "Funkcja liczy ok. {{= round(k * 1.23, 2)}}, ale wynik zostaje w środku (linia 2) — nie ma return. Funkcja bez return oddaje None, więc linia 5 wypisuje „None”.",
 "Brak return = funkcja zwraca None. Bardzo częsty błąd w kodzie od AI po poprawkach.",
 [{"k": "100"}, {"k": "250"}, {"k": "80"}])

P("funkcje-03", "funkcje", 3, "Zmienna w funkcji", '''
licznik = {{a}}

def zmien():
    licznik = {{b}}
    print("w funkcji:", licznik)

zmien()
print("poza:", licznik)
''', ["Zmienna licznik poza funkcją = {{a}}.", "Pusta linia.", "Definicja funkcji bez argumentów.",
      "To tworzy NOWĄ, lokalną zmienną licznik — tylko wewnątrz funkcji.", "Wypisuje lokalny licznik.", "Pusta linia.",
      "Wywołanie funkcji — wykonują się linie 4–5.", "Wypisuje licznik spoza funkcji — ten z linii 1."],
 ["Przypisanie wewnątrz funkcji nie zmienia zmiennej o tej samej nazwie na zewnątrz.", "W środku {{b}}, na zewnątrz dalej {{a}}."],
 "Linia 4 tworzy lokalną zmienną widoczną tylko w funkcji. Linia 5 wypisuje „w funkcji: {{b}}”. Zewnętrzny licznik z linii 1 się nie zmienia — linia 8 wypisuje „poza: {{a}}”.",
 "Zmienne w funkcji są lokalne ([[zasieg|zasięg]]).",
 [{"a": "0", "b": "5"}, {"a": "10", "b": "1"}, {"a": "3", "b": "99"}])

P("wyjatki-01", "wyjatki", 1, "Łapanie błędu", '''
try:
    print({{a}} / {{b}})
except ZeroDivisionError:
    print("{{msg}}")
''', ["[[try]] — „spróbuj wykonać”; jeśli coś pójdzie źle, Python przejdzie do except.",
      "Dzielenie {{a}} przez {{b}}. Dzielenie przez zero powoduje [[wyjatek|wyjątek]] ZeroDivisionError.",
      "[[except]] łapie ten konkretny rodzaj błędu.", "Wykona się tylko wtedy, gdy błąd wystąpił."],
 ["Czy w linii 2 jest dzielenie przez zero?", "Jest błąd → wykona się except. Nie ma błędu → except jest pomijany."],
 "{{= 'Linia 2 rzuca ZeroDivisionError, zanim print cokolwiek wypisze. except w linii 3 łapie ten błąd i wykonuje linię 4: „' + msg + '”.' if b == 0 else 'Linia 2 dzieli ' + str(a) + ' przez ' + str(b) + ' i wypisuje ' + str(a / b) + '. Błędu nie ma, więc except (linie 3–4) jest pomijany.'}}", None,
 [{"a": "10", "b": "0", "msg": "Nie dziel przez zero"}, {"a": "12", "b": "4", "msg": "Brak osób do podziału"}, {"a": "250", "b": "0", "msg": "Błąd: zero osób"}])

P("wyjatki-02", "wyjatki", 2, "Pomijanie złych odczytów", '''
odczyty = [{{lista}}]
for o in odczyty:
    try:
        print(int(o))
    except ValueError:
        print("pomijam:", o)
''', ["Lista odczytów jako teksty — jeden jest niepoprawny.", "Pętla po każdym odczycie.", "Próbujemy…",
      "[[int]]() zamienia tekst na liczbę; tekst bez samych cyfr się nie da → ValueError.", "Łapiemy błąd zamiany.",
      "Zamiast awarii wypisujemy komunikat i pętla idzie dalej."],
 ["int(\"{{= [x for x in lista if x.isdigit()][0]}}\") działa, int(\"{{= [x for x in lista if not x.isdigit()][0]}}\") nie.", "Po złapaniu błędu pętla przechodzi do następnego elementu."],
 "Teksty z samymi cyframi zamieniają się na liczby i są wypisywane. „{{= [x for x in lista if not x.isdigit()][0]}}” daje ValueError, który łapie except → „pomijam: {{= [x for x in lista if not x.isdigit()][0]}}”. Pętla idzie dalej.", None,
 [{"lista": "\"120\", \"brak\", \"130\""}, {"lista": "\"45\", \"50\", \"b/d\""}, {"lista": "\"x\", \"12\", \"13\""}])

P("wyjatki-03", "wyjatki", 3, "Nie ten wyjątek", '''
suma = 0
for kwota in [{{a}}, "{{b}}", {{c}}]:
    try:
        suma = suma + kwota
    except ValueError:
        print("zła kwota")
print(suma)
''', ["Suma startuje od zera.", "Lista kwot — jedna jest tekstem \"{{b}}\".", "Próbujemy dodać…",
      "Liczba + tekst to błąd TypeError (nie ValueError!).", "except łapie TYLKO ValueError.",
      "Nie wykona się, bo błąd jest innego rodzaju.", "Tu program nie dojdzie — zatrzyma się wcześniej na nieobsłużonym błędzie."],
 ["Jaki błąd daje dodanie liczby i tekstu: ValueError czy TypeError?", "Nieobsłużony błąd zatrzymuje program — nic się nie wypisze, odpowiedź to sam wyjątek."],
 "Pierwsza kwota dodaje się (suma = {{a}}), nic nie jest wypisywane. Druga to tekst \"{{b}}\" — {{a}} + \"{{b}}\" rzuca TypeError. except łapie tylko ValueError, więc błąd nie jest złapany i program staje w linii 4. Wynik: sam TypeError.",
 "except łapie tylko wskazany rodzaj błędu — inny przechodzi dalej.",
 [{"a": "100", "b": "50", "c": "25"}, {"a": "30", "b": "20", "c": "10"}, {"a": "7", "b": "3", "c": "1"}])

# =====================================================================
# ZNAJDŹ BŁĄD
# =====================================================================
B("blad-start-01", "start", 1, "Literówka w nazwie", "Wypisać {{co}}.", '''
{{n}} = "{{w}}"
print("{{etyk}}:", {{zle}})
''', 2, 'print("{{etyk}}:", {{n}})', "zmienna",
 ["Tworzy zmienną {{n}} z tekstem \"{{w}}\".", "Wypisuje tekst „{{etyk}}:” i wartość zmiennej {{zle}}."],
 ["Uruchom kod — jaki błąd się pojawia?", "Porównaj nazwę zmiennej w linii 1 i 2, litera po literze."],
 "W linii 2 jest {{zle}}, a zmienna nazywa się {{n}}. Dla Pythona to dwie różne nazwy → NameError. Poprawka: {{n}}.",
 [{"n": "imie", "w": "Anna", "etyk": "Najemca", "zle": "Imie", "co": "imię najemcy"},
  {"n": "miasto", "w": "Katowice", "etyk": "Miasto", "zle": "miastp", "co": "miasto"},
  {"n": "status", "w": "opłacone", "etyk": "Status", "zle": "Status", "co": "status płatności"}])

B("blad-start-02", "start", 1, "Nie ta zmienna", "Wypisać zużycie (nowy odczyt minus stary).", '''
stary = {{s}}
nowy = {{n}}
zuzycie = nowy - stary
print("Zużycie:", {{zla}})
''', 4, 'print("Zużycie:", zuzycie)', "zmienna",
 ["Zmienna stary = {{s}}.", "Zmienna nowy = {{n}}.", "Liczy różnicę {{n}} − {{s}} i zapisuje w zuzycie.", "Wypisuje tekst „Zużycie:” i wartość zmiennej {{zla}}."],
 ["Obliczenie w linii 3 jest dobre — sprawdź, co jest wypisywane.", "Linia 4 wypisuje inną zmienną niż ta z wynikiem."],
 "Linia 3 dobrze liczy zużycie ({{= n - s}}), ale linia 4 wypisuje zmienną {{zla}} ({{= s if zla == 'stary' else n}}). Poprawka: wypisać zuzycie.",
 [{"s": "80", "n": "120", "zla": "stary"}, {"s": "15", "n": "42", "zla": "nowy"}, {"s": "300", "n": "310", "zla": "stary"}])

B("blad-typy-01", "typy", 2, "Liczba jako tekst", "Wypisać sumę dwóch faktur.", '''
faktura_1 = {{a}}
faktura_2 = "{{b}}"
print(faktura_1 + faktura_2)
''', 2, "faktura_2 = {{b}}", "typ",
 ["Zmienna faktura_1 = {{a}} (liczba).", "Zmienna faktura_2 = \"{{b}}\" (w cudzysłowach).", "Wypisuje faktura_1 + faktura_2."],
 ["Uruchom — Python nie potrafi czegoś dodać. Czego?", "Cudzysłowy zamieniają liczbę w tekst."],
 "W linii 2 kwota jest w cudzysłowach, więc to tekst. Liczba + tekst → TypeError w linii 3, ale przyczyna jest w linii 2. Poprawka: faktura_2 = {{b}}.",
 [{"a": "100", "b": "50"}, {"a": "250", "b": "30"}, {"a": "80", "b": "19"}])

B("blad-typy-02", "typy", 2, "Ucięta średnia", "Policzyć średnią z {{ile}} odczytów (suma {{suma}}).", '''
suma = {{suma}}
ile = {{ile}}
srednia = suma // ile
print(srednia)
''', 3, "srednia = suma / ile", "operator",
 ["Suma odczytów = {{suma}}.", "Liczba odczytów = {{ile}}.", "Dzieli sumę przez liczbę odczytów operatorem //.", "Wypisuje średnią."],
 ["Porównaj wynik z oczekiwanym — czego brakuje?", "// obcina część po kropce."],
 "// to dzielenie całkowite: {{suma}} // {{ile}} = {{= suma // ile}}. Średnia ma być {{= suma / ile}}, więc potrzebne jest zwykłe dzielenie /.",
 [{"suma": "50", "ile": "4"}, {"suma": "25", "ile": "2"}, {"suma": "30", "ile": "4"}])

B("blad-if-01", "if", 2, "Granica progu", "Zużycie {{p}} i więcej oznaczyć jako „Wysokie”.", '''
zuzycie = {{p}}
if zuzycie > {{p}}:
    print("Wysokie")
else:
    print("Normalne")
''', 2, "if zuzycie >= {{p}}:", "warunek",
 ["zuzycie = {{p}}.", "Sprawdza, czy zuzycie jest większe od {{p}}.", "Wypisuje „Wysokie”, gdy warunek prawdziwy.", "W przeciwnym razie…", "…wypisuje „Normalne”."],
 ["Czy {{p}} > {{p}}?", "Cel mówi „{{p}} i więcej” — jaki znak porównania to oznacza?"],
 "{{p}} > {{p}} to fałsz, więc wypisuje się „Normalne”. Cel to „{{p}} i więcej”, czyli >=. Poprawka: if zuzycie >= {{p}}:",
 [{"p": "200"}, {"p": "150"}, {"p": "80"}])

B("blad-if-02", "if", 3, "Dane z formularza", "Wybrano mieszkanie {{n}} (formularz przysyła tekst) — wypisać „Mieszkanie {{n}}”.", '''
wybor = "{{n}}"
if wybor == {{n}}:
    print("Mieszkanie {{n}}")
else:
    print("Nie znaleziono")
''', 2, "if int(wybor) == {{n}}:", "typ",
 ["wybor to tekst \"{{n}}\" — tak przychodzi z formularza.", "Porównuje wybor z liczbą {{n}}.", "Wypisuje, gdy równe.", "W przeciwnym razie…", "…wypisuje „Nie znaleziono”."],
 ["Linia 1 jest poprawna — tak przychodzą dane. Gdzie trzeba je przerobić?", "Tekst trzeba zamienić na liczbę: int(…)."],
 "Tekst \"{{n}}\" nigdy nie jest równy liczbie {{n}}. Danych z linii 1 nie zmieniamy (tak przychodzą), więc w linii 2 zamieniamy tekst na liczbę: int(wybor) == {{n}}.",
 [{"n": "5"}, {"n": "12"}, {"n": "3"}])

B("blad-petle-01", "petle", 2, "Brakujące piętro", "Wypisać piętra od 1 do {{k}}.", '''
for pietro in range(1, {{k}}):
    print("Piętro", pietro)
''', 1, "for pietro in range(1, {{= k + 1}}):", "zakres",
 ["Pętla po liczbach z range(1, {{k}}).", "Wypisuje numer piętra."],
 ["Uruchom — którego piętra brakuje?", "range nie wlicza górnej granicy."],
 "range(1, {{k}}) kończy się na {{= k - 1}}. Żeby było {{k}}, górna granica musi być {{= k + 1}}: range(1, {{= k + 1}}).",
 [{"k": "3"}, {"k": "4"}, {"k": "2"}])

B("blad-petle-02", "petle", 3, "Za dużo wyników", "Zsumować odczyty i wypisać TYLKO końcową sumę.", '''
odczyty = [{{x}}, {{y}}, {{z}}]
suma = 0
for o in odczyty:
    suma = suma + o
    print(suma)
''', 5, "print(suma)", "wciecie",
 ["Lista odczytów.", "Suma startuje od 0.", "Pętla po odczytach.", "Dodaje odczyt do sumy.", "Wypisuje sumę — linia jest wcięta."],
 ["Ile razy wykonuje się linia 5?", "Co jest wcięte, wykonuje się w każdym obrocie pętli."],
 "print jest wcięty, więc wypisuje sumę po każdym odczycie ({{x}}, {{= x + y}}, {{= x + y + z}}). Bez wcięcia wykona się raz, po pętli: {{= x + y + z}}.",
 [{"x": "10", "y": "20", "z": "30"}, {"x": "3", "y": "4", "z": "5"}, {"x": "50", "y": "25", "z": "25"}])

B("blad-listy-01", "listy", 2, "Pierwszy odczyt", "Wypisać pierwszy odczyt z listy.", '''
odczyty = [{{lista}}]
print(odczyty[1])
''', 2, "print(odczyty[0])", "zakres",
 ["Lista odczytów.", "Wypisuje element o indeksie 1."],
 ["Od jakiego numeru liczy się indeksy?", "Pierwszy element ma indeks 0."],
 "Indeksy zaczynają się od 0, więc odczyty[1] to DRUGI element ({{= lista[1]}}). Pierwszy to odczyty[0] ({{= lista[0]}}).",
 [{"lista": "105, 110, 118"}, {"lista": "7, 9, 12"}, {"lista": "300, 200"}])

B("blad-listy-02", "listy", 3, "Zepsuty oryginał", "Dopisać {{x}} do KOPII listy, a oryginał zostawić bez zmian.", '''
stare = [{{lista}}]
nowe = stare
nowe.append({{x}})
print(stare)
''', 2, "nowe = stare.copy()", "kopia",
 ["Oryginalna lista.", "Przypisuje listę stare do nazwy nowe.", "Dopisuje {{x}} do listy nowe.", "Wypisuje oryginał."],
 ["Uruchom — czy oryginał został bez zmian?", "= przy liście nie robi kopii."],
 "nowe = stare to dwie nazwy jednej listy, więc append zmienia też oryginał. Kopię robi stare.copy().",
 [{"lista": "1, 2, 3", "x": "4"}, {"lista": "10, 20", "x": "30"}, {"lista": "5, 6", "x": "7"}])

B("blad-slowniki-01", "slowniki", 2, "Wielka litera", "Wypisać stawkę za {{nazwa}}.", '''
stawki = {"{{k}}": {{a}}, "{{k2}}": {{b}}}
print(stawki["{{zly}}"])
''', 2, 'print(stawki["{{k}}"])', "klucz",
 ["Słownik stawek.", "Pobiera wartość spod klucza \"{{zly}}\"."],
 ["Uruchom — jaki błąd?", "Porównaj zapis klucza w linii 1 i 2."],
 "W słowniku jest klucz \"{{k}}\", a kod szuka \"{{zly}}\". Wielkość liter ma znaczenie → KeyError.",
 [{"k": "woda", "k2": "gaz", "zly": "Woda", "a": "12.5", "b": "3.2", "nazwa": "wodę"},
  {"k": "gaz", "k2": "prad", "zly": "GAZ", "a": "3.2", "b": "0.9", "nazwa": "gaz"},
  {"k": "prad", "k2": "woda", "zly": "Prad", "a": "0.9", "b": "12.5", "nazwa": "prąd"}])

B("blad-slowniki-02", "slowniki", 3, "Zagnieżdżona wartość", "Z odpowiedzi API wypisać {{k}}.", '''
odp = {"status": "ok", "dane": {"{{k}}": {{w}}}}
print(odp["{{k}}"])
''', 2, 'print(odp["dane"]["{{k}}"])', "klucz",
 ["Odpowiedź API: słownik, w którym pod \"dane\" jest kolejny słownik.", "Pobiera klucz \"{{k}}\" bezpośrednio z odp."],
 ["Na jakim poziomie leży \"{{k}}\"?", "Najpierw trzeba wejść w \"dane\"."],
 "\"{{k}}\" jest wewnątrz \"dane\", nie na wierzchu odp → KeyError. Poprawnie: odp[\"dane\"][\"{{k}}\"].",
 [{"k": "kurs", "w": "4.31"}, {"k": "saldo", "w": "-50"}, {"k": "stawka", "w": "12.5"}])

B("blad-funkcje-01", "funkcje", 2, "Funkcja nic nie oddaje", "Funkcja ma zwrócić kwotę brutto (netto × 1.23).", '''
def brutto(netto):
    wynik = netto * 1.23

print(brutto({{n}}))
''', 2, "    return netto * 1.23", "return",
 ["Definicja funkcji brutto z argumentem netto.", "Liczy netto × 1.23 i zapisuje w zmiennej wynik.", "Pusta linia.", "Wywołuje funkcję i wypisuje to, co zwróci."],
 ["Uruchom — co wypisuje? Skąd się bierze None?", "Czego brakuje w funkcji, żeby oddała wynik?"],
 "Funkcja liczy wynik, ale go nie zwraca — bez return oddaje None. Poprawka: return netto * 1.23.",
 [{"n": "100"}, {"n": "200"}, {"n": "50"}])

B("blad-funkcje-02", "funkcje", 3, "Zły argument", "Policzyć koszt: zużycie × stawka.", '''
def koszt(zuzycie, stawka):
    return zuzycie * zuzycie

print(koszt({{a}}, {{b}}))
''', 2, "    return zuzycie * stawka", "zmienna",
 ["Funkcja z argumentami zuzycie i stawka.", "Zwraca zuzycie pomnożone przez zuzycie.", "Pusta linia.", "Wywołuje koszt({{a}}, {{b}}) i wypisuje wynik."],
 ["Którego argumentu funkcja w ogóle nie używa?", "Wynik {{= a * a}} = {{a}} × {{a}}."],
 "Linia 2 mnoży zuzycie przez zuzycie ({{a}} × {{a}} = {{= a * a}}), a stawka jest pominięta. Poprawka: zuzycie * stawka = {{= a * b}}.",
 [{"a": "10", "b": "3"}, {"a": "6", "b": "4"}, {"a": "9", "b": "2"}])

B("blad-wyjatki-01", "wyjatki", 2, "Dzielenie przez zero", "Policzyć średnią z {{n}} odczytów o sumie {{s}}.", '''
suma = {{s}}
ile = 0
try:
    print(suma / ile)
except ZeroDivisionError:
    print("Brak odczytów")
''', 2, "ile = {{n}}", "zmienna",
 ["Suma odczytów = {{s}}.", "Liczba odczytów = 0.", "Spróbuj…", "…podzielić sumę przez liczbę odczytów.", "Gdy dzielenie przez zero…", "…wypisz „Brak odczytów”."],
 ["Obsługa błędu działa dobrze — ale dlaczego w ogóle jest błąd?", "Ile jest odczytów według celu?"],
 "try/except działa poprawnie, ale ile = 0 jest złą wartością — odczytów jest {{n}}. Wtedy {{s}} / {{n}} = {{= s / n}}.",
 [{"s": "250", "n": "2"}, {"s": "90", "n": "3"}, {"s": "100", "n": "4"}])

B("blad-wyjatki-02", "wyjatki", 3, "Łapie nie ten błąd", "Pominąć niepoprawny odczyt i wypisać resztę.", '''
odczyty = [{{lista}}]
for o in odczyty:
    try:
        print(int(o))
    except TypeError:
        print("pomijam:", o)
''', 5, "    except ValueError:", "wyjatek",
 ["Lista odczytów jako teksty.", "Pętla po odczytach.", "Spróbuj…", "…zamienić tekst na liczbę i wypisać.", "Łapie błąd TypeError.", "Wypisuje, który odczyt pominięto."],
 ["Uruchom — jaki błąd naprawdę rzuca int(\"{{= [x for x in lista if not x.isdigit()][0]}}\")?", "except musi łapać dokładnie ten rodzaj błędu."],
 "int(\"{{= [x for x in lista if not x.isdigit()][0]}}\") rzuca ValueError, a except łapie tylko TypeError — błąd przelatuje i program staje. Poprawka: except ValueError.",
 [{"lista": "\"120\", \"brak\", \"130\""}, {"lista": "\"45\", \"50\", \"b/d\""}, {"lista": "\"7\", \"?\", \"9\""}])

B("blad-zycie-01", "zycie", 2, "Suma faktur", "Zsumować wszystkie faktury.", '''
faktury = [{{lista}}]
suma = 0
for i in range(len(faktury) - 1):
    suma = suma + faktury[i]
print("Suma faktur:", suma)
''', 3, "for i in range(len(faktury)):", "zakres",
 ["Lista faktur.", "Suma startuje od 0.", "Pętla po indeksach od 0 do len(faktury) − 1, bez górnej granicy.", "Dodaje fakturę o indeksie i.", "Wypisuje sumę."],
 ["Ile faktur zostało zsumowanych? Której brakuje?", "len(faktury) = {{= len(lista)}}; range({{= len(lista)}} − 1) kończy się na {{= len(lista) - 2}}."],
 "range(len(faktury) - 1) pomija ostatni indeks, więc ostatnia faktura ({{= lista[-1]}}) nie jest dodana. range(len(faktury)) obejmuje wszystkie.",
 [{"lista": "100, 250, 80"}, {"lista": "40, 60, 20, 30"}, {"lista": "500, 120"}])

B("blad-zycie-02", "zycie", 3, "Zaległości z API", "Wypisać lokale z zaległością (saldo poniżej zera).", '''
odp = {
    "lokale": [
        {"nr": {{n1}}, "saldo": {{s1}}},
        {"nr": {{n2}}, "saldo": {{s2}}},
        {"nr": {{n3}}, "saldo": {{s3}}},
    ]
}
for lokal in odp["lokale"]:
    if lokal["saldo"] > 0:
        print("Zaległość:", lokal["nr"])
''', 9, '    if lokal["saldo"] < 0:', "warunek",
 ["Początek odpowiedzi API (słownik).", "Pod kluczem \"lokale\" jest lista…", "…słowników: lokal {{n1}}, saldo {{s1}},", "lokal {{n2}}, saldo {{s2}},",
  "lokal {{n3}}, saldo {{s3}}.", "Koniec listy.", "Koniec słownika.", "Pętla po każdym lokalu z listy.", "Sprawdza, czy saldo jest większe od zera.", "Wypisuje numer lokalu."],
 ["Uruchom i porównaj z oczekiwanym — które lokale są wypisywane?", "Zaległość = saldo UJEMNE."],
 "Warunek > 0 szuka dodatnich sald (nadpłat), a zaległość to saldo poniżej zera. Poprawka: < 0.",
 [{"n1": "12", "s1": "-50", "n2": "14", "s2": "0", "n3": "15", "s3": "-20"},
  {"n1": "3", "s1": "40", "n2": "4", "s2": "-15", "n3": "5", "s3": "0"},
  {"n1": "21", "s1": "-5", "n2": "22", "s2": "10", "n3": "23", "s3": "-80"}])

B("blad-zycie-03", "zycie", 3, "Zużycie między odczytami", "Policzyć zużycie między kolejnymi odczytami licznika.", '''
def zuzycia(odczyty):
    wynik = []
    for i in range(1, len(odczyty)):
        wynik.append(odczyty[i] - odczyty[i - 1])
        return wynik

print(zuzycia([{{lista}}]))
''', 5, "    return wynik", "wciecie",
 ["Funkcja przyjmuje listę odczytów.", "Pusta lista na wyniki.", "Pętla po indeksach od 1 do końca listy.", "Dopisuje różnicę: bieżący odczyt minus poprzedni.",
  "Zwraca listę wyników — linia jest wcięta w pętli.", "Pusta linia.", "Wywołuje funkcję i wypisuje wynik."],
 ["Uruchom — ile wyników jest na liście?", "return kończy funkcję natychmiast. Gdzie powinien stać?"],
 "return jest wcięty w pętli, więc funkcja kończy się po pierwszym obrocie i zwraca tylko pierwszą różnicę. Po przesunięciu return poza pętlę: {{= [lista[i] - lista[i - 1] for i in range(1, len(lista))]}}.",
 [{"lista": "100, 110, 125, 131"}, {"lista": "50, 58, 70"}, {"lista": "200, 230, 240, 275"}])

B("blad-zycie-04", "zycie", 3, "Kwoty z arkusza", "Zsumować kwoty z arkusza (przychodzą jako tekst).", '''
wiersze = [
    {"lokal": "A", "kwota": "{{a}}"},
    {"lokal": "B", "kwota": "{{b}}"},
]
razem = 0
for w in wiersze:
    razem = razem + w["kwota"]
print("Razem:", razem)
''', 7, '    razem = razem + float(w["kwota"])', "typ",
 ["Lista wierszy z arkusza…", "…lokal A, kwota \"{{a}}\" (tekst),", "lokal B, kwota \"{{b}}\" (tekst).", "Koniec listy.", "Suma startuje od 0.",
  "Pętla po wierszach.", "Dodaje kwotę z wiersza do sumy.", "Wypisuje sumę."],
 ["Uruchom — jaki błąd? Jakiego typu jest kwota?", "Tekst z kropką zamienia się na liczbę przez float(…)."],
 "Kwoty są tekstem, a 0 + \"{{a}}\" → TypeError. Dane z arkusza zostawiamy, a w linii 7 zamieniamy tekst na liczbę: float(w[\"kwota\"]). Wynik: {{= float(a) + float(b)}}.",
 [{"a": "120.50", "b": "80.00"}, {"a": "45.20", "b": "10.30"}, {"a": "99.90", "b": "0.10"}])

# =====================================================================
# WYJAŚNIJ
# =====================================================================
W("wyj-typy-01", "typy", 1, "Kwota brutto", '''
netto = {{n}}
vat = netto * {{v}}
brutto = netto + vat
print(brutto)
''', ["Kwota netto = {{n}}.", "Liczy {{= round(v * 100)}}% z kwoty netto.", "Dodaje tę wartość do netto.", "Wypisuje wynik."],
 ["Co oznacza {{v}} w kontekście faktur?", "Netto + {{= round(v * 100)}}% = …"],
 "Liczy kwotę brutto z netto {{n}} zł: dolicza {{= round(v * 100)}}% VAT i wypisuje wynik ({{= n + n * v}}).",
 ["liczy VAT (procent) od kwoty netto", "dodaje VAT do netto, czyli liczy brutto", "wypisuje kwotę brutto"],
 [{"n": "200", "v": "0.23"}, {"n": "50", "v": "0.08"}, {"n": "1000", "v": "0.23"}])

W("wyj-typy-02", "typy", 2, "Podział kosztu", '''
koszt = {{k}}
osoby = {{o}}
na_osobe = koszt // osoby
reszta = koszt % osoby
print(na_osobe, reszta)
''', ["Koszt do podziału = {{k}}.", "Liczba osób = {{o}}.", "Dzielenie całkowite: ile pełnych złotych na osobę.", "Reszta z dzielenia: ile zostaje.", "Wypisuje oba wyniki."],
 ["Co robi // a co %?", "Wynik to {{= k // o}} i {{= k % o}}."],
 "Dzieli koszt {{k}} zł między {{o}} osoby w pełnych złotych (po {{= k // o}}) i liczy, ile zostaje nierozdzielone ({{= k % o}}). Wypisuje obie liczby.",
 ["dzieli koszt między osoby w całych złotych", "liczy resztę, która zostaje po podziale", "wypisuje kwotę na osobę i resztę"],
 [{"k": "1000", "o": "3"}, {"k": "500", "o": "3"}, {"k": "250", "o": "4"}])

W("wyj-if-01", "if", 1, "Zaległość", '''
saldo = {{s}}
if saldo < 0:
    print("Zaległość:", -saldo)
else:
    print("Rozliczone")
''', ["Saldo lokalu = {{s}}.", "Sprawdza, czy saldo jest ujemne.", "Wypisuje kwotę zaległości jako liczbę dodatnią (minus przed liczbą ujemną daje plus).", "W przeciwnym razie…", "…wypisuje „Rozliczone”."],
 ["Co oznacza ujemne saldo?", "-saldo zamienia liczbę ujemną na dodatnią."],
 "Sprawdza saldo lokalu: jeśli jest ujemne, wypisuje kwotę zaległości jako liczbę dodatnią, a jeśli nie — „Rozliczone”. Tu: {{= 'Zaległość: ' + str(-s) if s < 0 else 'Rozliczone'}}.",
 ["sprawdza, czy saldo jest ujemne", "przy ujemnym saldzie wypisuje kwotę zaległości", "w przeciwnym razie wypisuje, że jest rozliczone"],
 [{"s": "-50"}, {"s": "20"}, {"s": "-125"}])

W("wyj-if-02", "if", 2, "Podejrzany odczyt", '''
zuzycie = {{z}}
srednia = {{s}}
if zuzycie > srednia * 1.2:
    print("Sprawdź odczyt")
else:
    print("OK")
''', ["Bieżące zużycie = {{z}}.", "Średnie zużycie = {{s}}.", "Sprawdza, czy zużycie przekracza średnią × 1.2 (czyli o ponad 20%).", "Gdy tak — ostrzeżenie.", "W przeciwnym razie…", "…„OK”."],
 ["Co oznacza mnożenie przez 1.2?", "{{z}} > {{= s * 1.2}}?"],
 "Porównuje zużycie ze średnią: jeśli jest wyższe o ponad 20%, wypisuje ostrzeżenie „Sprawdź odczyt”, inaczej „OK”. Tu {{z}} {{= '>' if z > s * 1.2 else '≤'}} {{= s * 1.2}}, więc {{= '„Sprawdź odczyt”' if z > s * 1.2 else '„OK”'}}.",
 ["porównuje zużycie ze średnią", "ostrzega, gdy zużycie jest o ponad 20% wyższe", "w innym przypadku wypisuje OK"],
 [{"z": "130", "s": "100"}, {"z": "110", "s": "100"}, {"z": "70", "s": "50"}])

W("wyj-petle-01", "petle", 1, "Rachunki dla lokali", '''
for lokal in [{{lista}}]:
    print("Wyślij rachunek do lokalu", lokal)
''', ["Pętla po numerach lokali.", "Dla każdego wypisuje komunikat z numerem."],
 ["Ile razy wykona się linia 2?", "Każdy lokal dostaje swój komunikat."],
 "Przechodzi po liście lokali ({{= ', '.join(str(x) for x in lista)}}) i dla każdego wypisuje komunikat o wysłaniu rachunku.",
 ["przechodzi po kolei po liście lokali", "dla każdego lokalu wypisuje komunikat o rachunku"],
 [{"lista": "12, 14, 15"}, {"lista": "3, 7"}, {"lista": "21, 22, 23, 24"}])

W("wyj-petle-02", "petle", 2, "Brakujące odczyty", '''
odczyty = [{{lista}}]
braki = 0
for o in odczyty:
    if o == 0:
        braki = braki + 1
print("Braki:", braki)
''', ["Lista odczytów; 0 oznacza brak odczytu.", "Licznik braków startuje od 0.", "Pętla po odczytach.", "Sprawdza, czy odczyt to 0.", "Jeśli tak — zwiększa licznik o 1.", "Po pętli wypisuje liczbę braków."],
 ["Co jest zliczane w zmiennej braki?", "Kiedy braki rośnie o 1?"],
 "Liczy, ile odczytów na liście ma wartość 0 (czyli ile brakuje), i wypisuje tę liczbę (Braki: {{= list(lista).count(0)}}).",
 ["przechodzi po wszystkich odczytach", "liczy odczyty równe 0 (brakujące)", "wypisuje liczbę braków"],
 [{"lista": "120, 0, 135, 0, 150"}, {"lista": "0, 40, 42"}, {"lista": "7, 8, 0, 0, 0"}])

W("wyj-listy-01", "listy", 2, "Nowa faktura", '''
faktury = [{{lista}}]
faktury.append({{x}})
print(len(faktury), faktury[-1])
''', ["Lista kwot faktur.", "Dodaje fakturę {{x}} na koniec listy.", "Wypisuje liczbę faktur i ostatnią fakturę."],
 ["Co robi append?", "[-1] to ostatni element."],
 "Dopisuje nową fakturę ({{x}}) na koniec listy, a potem wypisuje, ile jest faktur ({{= len(lista) + 1}}) i jaka jest ostatnia ({{x}}).",
 ["dodaje nową fakturę na koniec listy", "wypisuje liczbę faktur", "wypisuje ostatnią (dodaną) fakturę"],
 [{"lista": "300, 120, 450", "x": "80"}, {"lista": "50, 60", "x": "999"}, {"lista": "10, 20, 30, 40", "x": "5"}])

W("wyj-listy-02", "listy", 3, "Duże kwoty", '''
kwoty = [{{lista}}]
duze = []
for k in kwoty:
    if k >= {{p}}:
        duze.append(k)
print(duze)
''', ["Lista kwot.", "Pusta lista na wyniki.", "Pętla po kwotach.", "Sprawdza, czy kwota to co najmniej {{p}}.", "Jeśli tak — dodaje ją do listy duze.", "Wypisuje listę duze."],
 ["Które kwoty trafiają do listy duze?", "To tzw. filtrowanie listy."],
 "Wybiera z listy kwoty równe lub większe od {{p}} i zbiera je w nowej liście, którą wypisuje ({{= [k for k in lista if k >= p]}}).",
 ["przechodzi po wszystkich kwotach", "wybiera kwoty od progu w górę do nowej listy", "wypisuje listę wybranych kwot"],
 [{"lista": "120, 80, 300, 45", "p": "100"}, {"lista": "5, 50, 500", "p": "50"}, {"lista": "20, 35, 10, 40", "p": "30"}])

W("wyj-slowniki-01", "slowniki", 2, "Telefon najemcy", '''
najemca = {"imie": "{{imie}}", "lokal": {{l}}}
najemca["telefon"] = "{{t}}"
print(najemca["imie"], najemca["telefon"])
''', ["Dane najemcy w słowniku.", "Dodaje nowy klucz „telefon” z numerem.", "Wypisuje imię i telefon."],
 ["Czy klucz „telefon” istniał wcześniej?", "Przypisanie do nowego klucza go dodaje."],
 "Dopisuje do danych najemcy numer telefonu (nowy klucz w słowniku), a potem wypisuje imię i telefon ({{imie}} {{t}}).",
 ["dodaje numer telefonu do danych najemcy", "wypisuje imię i telefon najemcy"],
 [{"imie": "Anna", "l": "12", "t": "600100200"}, {"imie": "Jan", "l": "3", "t": "511222333"}, {"imie": "Ola", "l": "8", "t": "700800900"}])

W("wyj-slowniki-02", "slowniki", 3, "Koszt mediów", '''
stawki = {"woda": {{sw}}, "gaz": {{sg}}}
zuzycie = {"woda": {{zw}}, "gaz": {{zg}}}
suma = 0
for medium in stawki:
    suma = suma + stawki[medium] * zuzycie[medium]
print(suma)
''', ["Stawki za jednostkę dla każdego medium.", "Zużycie każdego medium.", "Suma kosztów startuje od 0.", "Pętla po nazwach mediów (kluczach słownika).", "Dodaje stawkę × zużycie danego medium.", "Wypisuje łączny koszt."],
 ["Pętla po słowniku daje jego klucze: \"woda\", \"gaz\".", "{{sw}} × {{zw}} + {{sg}} × {{zg}}."],
 "Dla każdego medium mnoży stawkę przez zużycie i sumuje koszty, a na końcu wypisuje łączny koszt mediów ({{= sw * zw + sg * zg}}).",
 ["dla każdego medium mnoży stawkę przez zużycie", "sumuje koszty wszystkich mediów", "wypisuje łączny koszt"],
 [{"sw": "12.5", "sg": "3.2", "zw": "4", "zg": "30"}, {"sw": "10", "sg": "2", "zw": "6", "zg": "50"}, {"sw": "15", "sg": "4", "zw": "2", "zg": "10"}])

W("wyj-funkcje-01", "funkcje", 2, "Brutto z różnym VAT", '''
def brutto(netto, vat=0.23):
    return netto * (1 + vat)

print(brutto({{n}}))
print(brutto({{n}}, {{v2}}))
''', ["Funkcja z argumentami netto i vat; vat ma wartość domyślną 0.23, używaną, gdy go nie podamy.", "Zwraca netto powiększone o VAT.", "Pusta linia.",
      "Wywołanie bez podania VAT — użyje 23%.", "Wywołanie z VAT {{= round(v2 * 100)}}%."],
 ["Co się dzieje, gdy nie podamy drugiego argumentu?", "Pierwsze wywołanie używa 23%, drugie {{= round(v2 * 100)}}%."],
 "Definiuje funkcję liczącą brutto z netto i stawki VAT (domyślnie 23%). Wypisuje brutto dla {{n}} zł przy 23% i przy {{= round(v2 * 100)}}%.",
 ["funkcja liczy kwotę brutto z netto i stawki VAT", "domyślna stawka to 23%", "wypisuje wyniki dla dwóch stawek"],
 [{"n": "100", "v2": "0.08"}, {"n": "200", "v2": "0.05"}, {"n": "50", "v2": "0.08"}])

W("wyj-funkcje-02", "funkcje", 3, "Lista zaległości", '''
def zaleglosci(salda):
    wynik = []
    for nr in salda:
        if salda[nr] < 0:
            wynik.append(nr)
    return wynik

print(zaleglosci({"{{n1}}": {{s1}}, "{{n2}}": {{s2}}}))
''', ["Funkcja przyjmuje słownik: numer lokalu → saldo.", "Pusta lista na wyniki.", "Pętla po numerach lokali.", "Sprawdza, czy saldo lokalu jest ujemne.",
      "Jeśli tak — dopisuje numer lokalu.", "Zwraca listę numerów.", "Pusta linia.", "Wywołuje funkcję dla dwóch lokali i wypisuje wynik."],
 ["Co jest w słowniku salda: klucz i wartość?", "Funkcja zwraca numery lokali, nie kwoty."],
 "Funkcja przyjmuje salda lokali i zwraca listę numerów lokali z ujemnym saldem (zaległością). Tu wypisuje {{= [n for n, s in ((str(n1), s1), (str(n2), s2)) if s < 0]}}.",
 ["przyjmuje salda lokali (numer → saldo)", "wybiera lokale z ujemnym saldem", "zwraca listę numerów tych lokali"],
 [{"n1": "12", "s1": "-50", "n2": "14", "s2": "0"}, {"n1": "3", "s1": "10", "n2": "4", "s2": "-5"}, {"n1": "7", "s1": "-1", "n2": "8", "s2": "-2"}])

W("wyj-wyjatki-01", "wyjatki", 2, "Przecinek zamiast kropki", '''
tekst = "{{txt}}"
try:
    wartosc = float(tekst)
except ValueError:
    wartosc = float(tekst.replace(",", "."))
print(wartosc)
''', ["Liczba zapisana jako tekst.", "Spróbuj…", "…zamienić tekst na liczbę.", "Gdy się nie uda (zły format)…", "…zamień przecinek na kropkę (replace) i spróbuj jeszcze raz.", "Wypisuje liczbę."],
 ["Czy float(\"{{txt}}\") się uda? Czy jest tam przecinek?", "replace(\",\", \".\") zamienia przecinek na kropkę."],
 "Zamienia tekst na liczbę. Jeśli się nie da, bo jest przecinek zamiast kropki (polski zapis), podmienia przecinek na kropkę i próbuje jeszcze raz. Tu „{{txt}}” → {{= float(txt.replace(',', '.'))}}.",
 ["zamienia tekst na liczbę", "obsługuje polski zapis z przecinkiem (zamienia go na kropkę)", "wypisuje liczbę"],
 [{"txt": "12,5"}, {"txt": "7.25"}, {"txt": "100,10"}])

W("wyj-wyjatki-02", "wyjatki", 3, "Brak danych", '''
dane = {"woda": {{w}}, "gaz": {{g}}}
for klucz in ["woda", "{{brak}}", "gaz"]:
    try:
        print(klucz, dane[klucz])
    except KeyError:
        print(klucz, "brak danych")
''', ["Odczyty dla dwóch mediów.", "Pętla po trzech nazwach mediów.", "Spróbuj…", "…wypisać nazwę i odczyt.", "Gdy brak klucza w słowniku…", "…wypisz „brak danych” zamiast przerywać program."],
 ["Którego medium nie ma w słowniku?", "except KeyError chroni przed przerwaniem pętli."],
 "Wypisuje odczyty kolejnych mediów. Gdy dla któregoś ({{brak}}) nie ma danych, zamiast błędu wypisuje „brak danych” i działa dalej.",
 ["wypisuje odczyt dla każdego medium z listy", "gdy brakuje danych, wypisuje „brak danych”", "program nie przerywa się przy brakującym kluczu"],
 [{"w": "120", "g": "80", "brak": "prad"}, {"w": "15", "g": "300", "brak": "cieplo"}, {"w": "42", "g": "7", "brak": "smieci"}])

W("wyj-zycie-01", "zycie", 3, "Zużycie między odczytami", '''
def zuzycia(odczyty):
    wynik = []
    for i in range(1, len(odczyty)):
        wynik.append(odczyty[i] - odczyty[i - 1])
    return wynik

print(zuzycia([{{lista}}]))
''', ["Funkcja przyjmuje listę kolejnych odczytów licznika.", "Pusta lista na wyniki.", "Pętla po indeksach od 1 do końca.", "Dopisuje różnicę: bieżący odczyt minus poprzedni.",
      "Po pętli zwraca listę różnic.", "Pusta linia.", "Wywołuje funkcję dla odczytów i wypisuje wynik."],
 ["Co oznacza różnica dwóch kolejnych odczytów licznika?", "Dlaczego pętla startuje od 1?"],
 "Funkcja liczy zużycie w kolejnych okresach jako różnice między kolejnymi odczytami licznika i zwraca je jako listę. Tu wypisuje {{= [lista[i] - lista[i - 1] for i in range(1, len(lista))]}}.",
 ["liczy różnice między kolejnymi odczytami licznika", "czyli zużycie w każdym okresie", "zwraca listę tych zużyć"],
 [{"lista": "100, 110, 125, 131"}, {"lista": "50, 58, 70"}, {"lista": "200, 230, 240, 275"}])

W("wyj-zycie-02", "zycie", 3, "Do odzyskania", '''
odp = {"lokale": [
    {"nr": {{n1}}, "saldo": {{s1}}},
    {"nr": {{n2}}, "saldo": {{s2}}},
]}
razem = 0
for l in odp["lokale"]:
    if l["saldo"] < 0:
        razem = razem - l["saldo"]
print("Do odzyskania:", razem)
''', ["Początek odpowiedzi API: lista lokali…", "…lokal {{n1}} z saldem {{s1}},", "…lokal {{n2}} z saldem {{s2}}.", "Koniec danych.", "Suma startuje od 0.",
      "Pętla po lokalach z odpowiedzi.", "Sprawdza, czy saldo jest ujemne.", "Odejmuje ujemne saldo, czyli dodaje kwotę zaległości.", "Wypisuje łączną kwotę."],
 ["Dlaczego razem - saldo, a nie razem + saldo?", "Minus razy minus daje plus."],
 "Przechodzi po lokalach z odpowiedzi API i sumuje zaległości (ujemne salda) jako kwotę dodatnią. Wypisuje łączną kwotę do odzyskania ({{= -sum(s for s in (s1, s2) if s < 0)}}).",
 ["przechodzi po lokalach z odpowiedzi API", "sumuje tylko ujemne salda (zaległości)", "wypisuje łączną kwotę do odzyskania"],
 [{"n1": "12", "s1": "-50", "n2": "14", "s2": "0"}, {"n1": "3", "s1": "-20", "n2": "4", "s2": "-30"}, {"n1": "8", "s1": "15", "n2": "9", "s2": "-60"}])

# =====================================================================
# ŚLEDŹ ZMIENNE
# =====================================================================
S("sl-typy-01", "typy", 2, "Zamiana wartości", '''
a = {{a}}
b = {{b}}
a = a + b
b = a - b
''', ["a", "b"],
 ["a = {{a}}.", "b = {{b}}.", "Nowe a = stare a + b.", "Nowe b = (już nowe!) a − b."],
 ["W linii 4 a ma już wartość z linii 3.", "Każda linia korzysta z aktualnych wartości."],
 "Linia 3: a = {{a}} + {{b}} = {{= a + b}}. Linia 4 używa NOWEGO a: b = {{= a + b}} − {{b}} = {{a}}. Kolejność linii ma znaczenie.",
 [{"a": "5", "b": "3"}, {"a": "10", "b": "4"}, {"a": "2", "b": "7"}])

S("sl-if-01", "if", 2, "Status salda", '''
saldo = {{s}}
status = "ok"
if saldo < 0:
    status = "zaległość"
    saldo = 0
''', ["saldo", "status"],
 ["Saldo lokalu.", "Domyślny status.", "Czy saldo jest ujemne?", "Jeśli tak — zmiana statusu…", "…i wyzerowanie salda."],
 ["Czy linie 4–5 w ogóle się wykonają?", "Wcięte linie działają tylko przy prawdziwym warunku."],
 "{{= 'Saldo ' + str(s) + ' jest ujemne, więc wykonują się linie 4–5: status = \"zaległość\", saldo = 0.' if s < 0 else 'Saldo ' + str(s) + ' nie jest ujemne — linie 4–5 są pomijane, zmienne zostają bez zmian.'}}",
 [{"s": "-50"}, {"s": "30"}, {"s": "-5"}])

S("sl-petle-01", "petle", 1, "Suma w pętli", '''
odczyty = [{{lista}}]
suma = 0
for o in odczyty:
    suma = suma + o
print(suma)
''', ["o", "suma"],
 ["Lista odczytów.", "Suma startuje od 0.", "W każdym obrocie o dostaje kolejny odczyt.", "Dodaje o do sumy.", "Wypisuje wynik po pętli."],
 ["Najpierw zmienia się o (linia 3), potem suma (linia 4).", "Suma po każdym obrocie: poprzednia suma + o."],
 "o przyjmuje kolejno {{= ', '.join(str(x) for x in lista)}}, a suma rośnie: {{= ', '.join(str(sum(lista[:i + 1])) for i in range(len(lista)))}}.",
 [{"lista": "10, 20, 30"}, {"lista": "5, 7, 9"}, {"lista": "100, 1, 10"}])

S("sl-petle-02", "petle", 2, "Licznik z range", '''
licznik = 0
for i in range(1, {{n}}):
    licznik = licznik + i
''', ["i", "licznik"],
 ["Licznik startuje od 0.", "i przyjmuje liczby od 1 do {{= n - 1}}.", "Dodaje i do licznika."],
 ["range(1, {{n}}) kończy się na {{= n - 1}}.", "licznik po każdym obrocie = poprzedni + i."],
 "i = {{= ', '.join(str(i) for i in range(1, n))}}; licznik rośnie: {{= ', '.join(str(sum(range(1, i + 1))) for i in range(1, n))}}.",
 [{"n": "4"}, {"n": "3"}, {"n": "5"}])

S("sl-listy-01", "listy", 2, "Filtrowanie", '''
lista = []
for x in [{{lista}}]:
    if x > {{p}}:
        lista.append(x)
''', ["x", "lista"],
 ["Pusta lista.", "x przyjmuje kolejne wartości.", "Czy x jest większe od {{p}}?", "Jeśli tak — dopisuje x do listy."],
 ["Lista zmienia się tylko, gdy warunek jest prawdziwy.", "Wartość listy wpisz w nawiasach kwadratowych, np. [5, 8]."],
 "Do listy trafiają tylko wartości większe od {{p}}: {{= [x for x in lista if x > p]}}.",
 [{"lista": "3, 8, 1, 9", "p": "5"}, {"lista": "10, 20, 30", "p": "15"}, {"lista": "7, 2, 6", "p": "4"}])

S("sl-listy-02", "listy", 3, "Dwie nazwy, jedna lista", '''
a = [{{lista}}]
b = a
b.append({{x}})
''', ["a", "b"],
 ["Lista a.", "b to druga nazwa TEJ SAMEJ listy.", "Dopisuje {{x}} — przez b, ale lista jest jedna."],
 ["Czy po linii 3 zmienia się tylko b?", "a i b wskazują tę samą listę."],
 "Po linii 3 obie nazwy pokazują {{= list(lista) + [x]}} — bo to jedna lista.",
 [{"lista": "1, 2", "x": "3"}, {"lista": "10, 11", "x": "20"}, {"lista": "5, 6, 7", "x": "8"}])

S("sl-slowniki-01", "slowniki", 2, "Stan liczników", '''
stan = {"woda": {{w}}}
stan["gaz"] = {{g}}
stan["woda"] = stan["woda"] + {{d}}
''', ["stan"],
 ["Słownik z jednym kluczem.", "Dodaje klucz \"gaz\".", "Zwiększa wartość pod \"woda\" o {{d}}."],
 ["Słownik wpisz w nawiasach klamrowych, np. {'woda': 1}.", "Kolejność kluczy: w kolejności dodania."],
 "Po linii 2: {{= {'woda': w, 'gaz': g} }}. Po linii 3: {{= {'woda': w + d, 'gaz': g} }}.",
 [{"w": "100", "g": "40", "d": "5"}, {"w": "7", "g": "3", "d": "10"}, {"w": "50", "g": "50", "d": "1"}])

S("sl-slowniki-02", "slowniki", 3, "Zliczanie", '''
ile = {}
for m in [{{lista}}]:
    ile[m] = ile.get(m, 0) + 1
''', ["m", "ile"],
 ["Pusty słownik na liczniki.", "m przyjmuje kolejne nazwy.", "Zwiększa licznik dla m (get daje 0, gdy klucza jeszcze nie ma)."],
 ["get(m, 0) zwraca 0 przy pierwszym wystąpieniu.", "Teksty w słowniku pisz w cudzysłowach, np. {'woda': 2}."],
 "Słownik zlicza, ile razy wystąpiło każde medium. Na końcu: {{= {m: list(lista).count(m) for m in dict.fromkeys(lista)} }}.",
 [{"lista": "\"woda\", \"gaz\", \"woda\""}, {"lista": "\"prad\", \"prad\", \"gaz\""}, {"lista": "\"gaz\", \"woda\", \"gaz\""}])

S("sl-funkcje-01", "funkcje", 2, "Funkcja dwa razy", '''
def podwoj(x):
    wynik = x * 2
    return wynik

a = podwoj({{n}})
b = podwoj(a)
''', ["x", "wynik", "a", "b"],
 ["Wywołanie funkcji: x dostaje wartość argumentu.", "Liczy wynik.", "Oddaje wynik.", "Pusta linia.", "a = wynik pierwszego wywołania.", "b = wynik drugiego wywołania (z a)."],
 ["Krok „linia 1” to moment wywołania — x dostaje argument.", "Drugie wywołanie dostaje a jako x."],
 "Pierwsze wywołanie: x = {{n}}, wynik = {{= n * 2}}, a = {{= n * 2}}. Drugie: x = {{= n * 2}}, wynik = {{= n * 4}}, b = {{= n * 4}}.",
 [{"n": "3"}, {"n": "5"}, {"n": "10"}])

S("sl-wyjatki-01", "wyjatki", 3, "Zamiana z zabezpieczeniem", '''
wyniki = []
for t in [{{lista}}]:
    try:
        wyniki.append(int(t))
    except ValueError:
        wyniki.append(0)
''', ["t", "wyniki"],
 ["Pusta lista wyników.", "t przyjmuje kolejne teksty.", "Spróbuj…", "…zamienić na liczbę i dopisać.", "Gdy się nie da…", "…dopisz 0."],
 ["int(\"abc\") rzuca ValueError.", "Teksty pisz w cudzysłowach, np. '12'."],
 "Liczby zamieniają się normalnie, a tekst bez cyfr daje 0. Na końcu: {{= [int(t) if t.isdigit() else 0 for t in lista]}}.",
 [{"lista": "\"12\", \"x\", \"7\""}, {"lista": "\"5\", \"6\", \"brak\""}, {"lista": "\"?\", \"40\", \"2\""}])

S("sl-zycie-01", "zycie", 3, "Zużycia", '''
odczyty = [{{lista}}]
zuzycia = []
for i in range(1, len(odczyty)):
    zuzycia.append(odczyty[i] - odczyty[i - 1])
''', ["i", "zuzycia"],
 ["Kolejne odczyty licznika.", "Pusta lista zużyć.", "i od 1 do ostatniego indeksu.", "Dopisuje różnicę: bieżący − poprzedni."],
 ["i zaczyna od 1, bo odejmujemy poprzedni odczyt (i − 1).", "Pierwsza różnica: {{= lista[1]}} − {{= lista[0]}}."],
 "Kolejne różnice: {{= [lista[i] - lista[i - 1] for i in range(1, len(lista))]}}.",
 [{"lista": "100, 110, 125, 131"}, {"lista": "50, 58, 70"}, {"lista": "200, 230, 240"}])

S("sl-zycie-02", "zycie", 3, "Dług lokali", '''
salda = {"{{n1}}": {{s1}}, "{{n2}}": {{s2}}}
dlug = 0
for nr in salda:
    if salda[nr] < 0:
        dlug = dlug - salda[nr]
''', ["nr", "dlug"],
 ["Salda lokali (numer → saldo).", "Dług startuje od 0.", "nr przyjmuje kolejne numery lokali (klucze).", "Czy saldo ujemne?", "Odejmuje ujemne saldo = dodaje dług."],
 ["Pętla po słowniku daje klucze — numery jako tekst, np. '12'.", "dlug zmienia się tylko przy ujemnym saldzie."],
 "Dług to suma ujemnych sald jako kwota dodatnia: {{= -sum(s for s in (s1, s2) if s < 0)}}.",
 [{"n1": "12", "s1": "-50", "n2": "14", "s2": "-20"}, {"n1": "3", "s1": "10", "n2": "4", "s2": "-30"}, {"n1": "7", "s1": "-5", "n2": "8", "s2": "0"}])

json.dump(E, open(sys.argv[1], "w", encoding="utf-8"), ensure_ascii=False, indent=2)
from collections import Counter
print(len(E), "ćwiczeń", dict(Counter(e["typ"] for e in E)))
