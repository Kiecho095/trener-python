"""Tematy „Szuflada po szufladzie" (zagnieżdżone dane) i „Podchwytliwe" (2026-12-30).

Uruchomienie:  python3 narzedzia/tresc_pulapki.py
Można puszczać wielokrotnie: istniejące id są zastępowane, nowe dopisywane.
"""
import json
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"
E = []


def cw(id, typ, temat, poziom, tytul, kod, linie, podp, wyj, pola, *wartosci, pulapka=None, **dod):
    """pola = "a b c", wartosci = 5 krotek z wartościami tych pól."""
    kod = kod.strip("\n")
    assert len(linie) == len(kod.split("\n")) and len(podp) == 2 and len(wartosci) == 5, id
    nazwy = pola.split()
    assert all(len(w) == len(nazwy) for w in wartosci), id
    E.append({"id": id, "typ": typ, "temat": temat, "poziom": poziom, "tytul": tytul, "kod": kod, "podpowiedzi": podp,
              "linie": {str(i + 1): t for i, t in enumerate(linie)}, "wyjasnienie": wyj, "pulapka": pulapka, **dod,
              "warianty": [dict(zip(nazwy, w)) for w in wartosci]})


SCIAGAWKI = [
 ("slowniki", {
  "id": "zagniezdzone", "nazwa": "Szuflada po szufladzie",
  "punkty": [
   "[[slownik|Słownik]] to szafa z szufladami. W szufladzie może leżeć zwykła wartość albo kolejna szafa.",
   "Każdy nawias [ ] otwiera JEDNĄ szufladę. Czytaj od lewej, krok po kroku.",
   "print pokazuje tylko to, co zostało na końcu drogi.",
   "Python szuka tylko na poziomie, na którym stoisz. Nie ma tam nazwy → KeyError.",
   "{ } to słownik: sięgasz po nazwie. [ ] to [[lista]]: sięgasz po numerze (od 0) albo pętlą for.",
   "Sposób: znajdź wartość i cofaj się na zewnątrz (Tychy ← miasto ← adres), a potem zapisz to od końca.",
  ],
  "kroki": {"naglowki": ["Kod", "Co masz w ręku"], "wiersze": [
   ["odp", "{'dane': {'termin': 14}}"], ["odp[\"dane\"]", "{'termin': 14}"], ["odp[\"dane\"][\"termin\"]", "14"]]},
  "przyklad": "odp = {\"dane\": {\"termin\": 14}}\nprint(odp[\"dane\"])\nprint(odp[\"dane\"][\"termin\"])",
  "wynik": "{'termin': 14}\n14"}),
 ("wyjatki", {
  "id": "pulapki", "nazwa": "Podchwytliwe",
  "punkty": [
   "\"5\" to tekst, 5 to liczba. Plus na tekstach skleja, na liczbach dodaje.",
   "Numeracja zaczyna się od 0, a [[range]](1, 4) kończy się na 3.",
   "= zapamiętuje, == porównuje.",
   "Zmienna pamięta wynik z chwili obliczenia. Późniejsza zmiana składnika jej nie poprawi.",
   "print pokazuje, [[return]] oddaje. Funkcja bez return oddaje None.",
   "lista.sort() zmienia listę i oddaje None. [[sorted]](lista) oddaje nową listę.",
   "Każdy niepusty tekst jest „prawdziwy” w if, nawet \"0\" i \"False\".",
  ],
  "kroki": {"naglowki": ["Kod", "Wynik"], "wiersze": [
   ["\"5\" + \"3\"", "'53'"], ["5 + 3", "8"], ["int(\"5\") + int(\"3\")", "8"], ["[10, 20, 30][1]", "20"], ["bool(\"False\")", "True"]]},
  "przyklad": "cena = 10\nkoszt = cena * 3\ncena = 20\nprint(koszt)",
  "wynik": "30"}),
]

Z, U = "zagniezdzone", "pulapki"

cw("zag-01", "przewidz", Z, 1, "Dwie szuflady", '''
lokal = {"nr": "{{nr}}", "najemca": {"imie": "{{im}}"}}
print(lokal["najemca"]["imie"])
print(lokal["nr"])''',
 ["Szafa z dwiema szufladami: „nr” (tekst) i „najemca” (kolejny [[slownik|słownik]]).", "Otwiera szufladę „najemca”, a w niej „imie”.", "Otwiera jedną szufladę: „nr”."],
 ["Ile nawiasów [ ], tyle otwartych szuflad.", "W linii 2 na końcu drogi zostaje {{im}}."],
 "Linia 2: najpierw `najemca`, potem `imie` → {{im}}. Linia 3: `nr` leży od razu w głównym słowniku → {{nr}}.",
 "nr im", ("M4", "Anna"), ("M7", "Jan"), ("A2", "Ola"), ("B1", "Ewa"), ("C9", "Adam"))

cw("zag-02", "przewidz", Z, 1, "Stop w połowie drogi", '''
licznik = {"stan": {"dzien": {{d}}, "noc": {{n}}}}
print(licznik["stan"])
print(licznik["stan"]["noc"])''',
 ["W szufladzie „stan” leży kolejny [[slownik|słownik]] z dwiema wartościami.", "Otwiera tylko szufladę „stan” i pokazuje całą jej zawartość.", "Idzie krok dalej i wyjmuje „noc”."],
 ["W linii 2 zatrzymujesz się po pierwszej szufladzie. Co w niej leży?", "Linia 2 wypisze cały wewnętrzny słownik, z klamrami. Nazwy pokaże w pojedynczych cudzysłowach."],
 "Po `licznik[\"stan\"]` masz w ręku słownik {{= {'dzien': d, 'noc': n} }}. Dopiero drugi nawias wyjmuje z niego {{n}}.",
 "d n", ("120", "85"), ("300", "150"), ("47", "12"), ("9", "4"), ("610", "433"),
 pulapka="print pokazuje to, co zostało na końcu drogi. Gdy zatrzymasz się wcześniej, zobaczysz całą zawartość szuflady.")

cw("sl-zag-01", "sledz", Z, 1, "Droga krok po kroku", '''
odp = {"dane": {"termin": {{t}}}}
srodek = odp["dane"]
termin = srodek["termin"]''',
 ["[[slownik|Słownik]] w słowniku.", "Wyjmuje zawartość szuflady „dane” i nazywa ją srodek.", "Z tego, co wyjęto, bierze „termin”."],
 ["Co leży w szufladzie „dane”? Wpisz to z klamrami.", "srodek to słownik, a termin to już zwykła liczba."],
 "`srodek` to {{= {'termin': t} }}, a `termin` to {{t}}. Zapis `odp[\"dane\"][\"termin\"]` robi te same dwa kroki w jednej linii.",
 "t", ("14",), ("30",), ("7",), ("21",), ("60",), sledz=["srodek", "termin"])

cw("zag-03", "przewidz", Z, 2, "Nie ten poziom", '''
lokal = {"nr": "{{nr}}", "najemca": {"imie": "{{im}}"}}
print(lokal["nr"])
print(lokal["imie"])''',
 ["Szafa z szufladami „nr” i „najemca”.", "Otwiera szufladę „nr”.", "Szuka szuflady „imie” w głównym słowniku."],
 ["Jakie nazwy są bezpośrednio w `lokal`? Wypisz je.", "`imie` leży dopiero w środku `najemca`. Co robi Python, gdy nie znajdzie [[klucz|klucza]]?"],
 "Linia 2 wypisuje {{nr}}. W linii 3 Python szuka tylko wśród `nr` i `najemca`, więc rzuca KeyError. Dobra droga: `lokal[\"najemca\"][\"imie\"]`.",
 "nr im", ("M4", "Anna"), ("M7", "Jan"), ("A2", "Ola"), ("B1", "Ewa"), ("C9", "Adam"),
 pulapka="Python nie przeszukuje wewnętrznych słowników za Ciebie.")

cw("zag-04", "przewidz", Z, 2, "Który lokal, która szuflada", '''
lokale = [
    {"nr": "{{a}}", "stan": {{sa}}},
    {"nr": "{{b}}", "stan": {{sb}}},
]
print(lokale[1]["nr"])
print(lokale[0]["stan"])''',
 ["Początek [[lista|listy]].", "Element numer 0: słownik.", "Element numer 1: słownik.", "Koniec listy.", "Bierze element numer 1, a z niego „nr”.", "Bierze element numer 0, a z niego „stan”."],
 ["Lista liczy od 0, więc [1] to drugi lokal.", "Najpierw numer wybiera lokal, potem nazwa wybiera szufladę."],
 "`lokale[1]` to drugi lokal, więc linia 5 daje {{b}}. `lokale[0]` to pierwszy, więc linia 6 daje {{sa}}.",
 "a sa b sb", ("M1", "120", "M2", "98"), ("A1", "55", "A2", "70"), ("B4", "300", "B5", "210"), ("C1", "8", "C2", "15"), ("D3", "41", "D4", "39"))

cw("blad-zag-01", "znajdz_blad", Z, 2, "Pominięta szuflada", '''
klient = {"adres": {"miasto": "{{m}}"}}
faktura = {"nr": "{{nr}}", "klient": klient}
print(faktura["nr"])
print(faktura["klient"]["miasto"])''',
 ["Słownik klienta: w „adres” leży kolejny słownik.", "Faktura: „nr” i „klient”.", "Wypisuje numer faktury.", "Otwiera „klient” i szuka w nim „miasto”."],
 ["Uruchom kod i przeczytaj błąd. Której nazwy Python nie znalazł?", "Cofaj się od miasta: miasto ← ? ← klient."],
 "W `klient` jest tylko `adres`, a `miasto` leży dopiero w nim. Trzeba otworzyć trzy szuflady: klient, adres, miasto.",
 "nr m", ("F1", "Tychy"), ("F2", "Bytom"), ("F7", "Zabrze"), ("F9", "Gliwice"), ("F12", "Katowice"),
 cel="Wypisać numer faktury i miasto klienta.", linia_bledu=4, poprawka='print(faktura["klient"]["adres"]["miasto"])', rodzaj="klucz")

cw("blad-zag-02", "znajdz_blad", Z, 3, "Cała lista czy jeden lokal", '''
lokale = [
    {"nr": "M1", "stan": {{a}}},
    {"nr": "M2", "stan": {{b}}},
]
suma = 0
for lokal in lokale:
    suma = suma + lokale["stan"]
print(suma)''',
 ["Początek [[lista|listy]].", "Pierwszy lokal.", "Drugi lokal.", "Koniec listy.", "Suma zaczyna od zera.", "Pętla: w każdym obrocie `lokal` to jeden słownik.", "Dodaje „stan” do sumy.", "Wypisuje sumę."],
 ["Błąd mówi, że lista chce numeru, a dostała tekst. Gdzie sięgasz do listy jak do słownika?", "Porównaj dwie podobne nazwy: `lokale` i `lokal`."],
 "`lokale` to cała lista, więc nie ma szuflady „stan”. Pojedynczy słownik to `lokal`. Po poprawce suma to {{= a + b}}.",
 "a b", ("120", "98"), ("50", "70"), ("310", "205"), ("8", "15"), ("44", "61"),
 cel="Zsumować stany wszystkich lokali.", linia_bledu=7, poprawka='    suma = suma + lokal["stan"]', rodzaj="zmienna")

cw("wyj-zag-01", "wyjasnij", Z, 3, "Kto zalega", '''
lokale = [
    {"nr": "{{a}}", "najemca": {"dlug": 0}},
    {"nr": "{{b}}", "najemca": {"dlug": {{d}}}},
]
for lokal in lokale:
    if lokal["najemca"]["dlug"] > 0:
        print(lokal["nr"])''',
 ["Początek [[lista|listy]] lokali.", "Lokal bez długu.", "Lokal z długiem {{d}}.", "Koniec listy.", "Przechodzi po lokalach.", "Otwiera „najemca”, potem „dlug” i sprawdza, czy jest większy od zera.", "Wypisuje numer lokalu."],
 ["Co sprawdza warunek w linii 6?", "Wypisywany jest numer lokalu, a nie kwota."],
 "Przechodzi po wszystkich lokalach i wypisuje numery tych, których najemca ma dług większy od zera. Tutaj: {{b}}.",
 "a b d", ("M1", "M2", "250"), ("A3", "A4", "90"), ("B1", "B2", "1200"), ("C5", "C6", "15"), ("D7", "D8", "430"),
 punkty=["przechodzi po wszystkich lokalach", "sprawdza, czy najemca ma dług większy od zera", "wypisuje numery lokali z długiem"])

cw("pul-01", "przewidz", U, 1, "Plus na tekstach", '''
a = "{{a}}"
b = "{{b}}"
print(a + b)
print(int(a) + int(b))''',
 ["Tekst, bo jest w cudzysłowie.", "Też tekst.", "Plus na dwóch tekstach skleja je.", "Najpierw zamienia teksty na liczby, potem dodaje."],
 ["Cudzysłów w linii 1 i 2 decyduje o wszystkim.", "Linia 3 skleja: {{a}} i {{b}} obok siebie."],
 "Linia 3 skleja teksty: {{a}}{{b}}. Linia 4 dodaje liczby: {{= a + b}}.",
 "a b", ("5", "3"), ("10", "20"), ("7", "7"), ("12", "4"), ("100", "1"),
 pulapka="Dane z plików, formularzy i arkuszy często są tekstem, nawet gdy wyglądają jak liczby.")

cw("pul-02", "przewidz", U, 1, "Drugi czy pierwszy", '''
odczyty = [{{a}}, {{b}}, {{c}}]
print(odczyty[1])
print(len(odczyty))''',
 ["[[lista|Lista]] trzech liczb.", "Element o numerze 1.", "[[len]] liczy, ile jest elementów."],
 ["Numeracja zaczyna się od 0.", "Numer 0 to {{a}}, numer 1 to {{b}}."],
 "Numery to 0, 1, 2, więc `[1]` to drugi element: {{b}}. Elementów jest 3, ale ostatni ma numer 2.",
 "a b c", ("10", "20", "30"), ("5", "8", "13"), ("120", "98", "77"), ("4", "2", "9"), ("61", "60", "59"))

cw("sl-pul-01", "sledz", U, 1, "Nieudana zamiana", '''
a = {{a}}
b = {{b}}
a = b
b = a''',
 ["a pamięta {{a}}.", "b pamięta {{b}}.", "a dostaje wartość b. Stara wartość a przepada.", "b dostaje wartość a, czyli to, co już miało."],
 ["Po linii 3 obie zmienne mają to samo.", "Linia 4 niczego już nie zmienia, więc nie ma dla niej kroku."],
 "Po linii 3 a = {{b}} i liczby {{a}} już nigdzie nie ma. Zamiana wymaga trzeciej zmiennej albo zapisu `a, b = b, a`.",
 "a b", ("1", "2"), ("10", "50"), ("7", "3"), ("120", "98"), ("4", "9"), sledz=["a", "b"])

cw("pul-03", "przewidz", U, 2, "Gdzie kończy się range", '''
for i in range(1, {{n}}):
    print(i)
print("koniec")''',
 ["[[range]](1, {{n}}) daje liczby od 1, ale BEZ {{n}}.", "Wypisuje bieżącą liczbę.", "Bez wcięcia, więc wykona się raz, po pętli."],
 ["Ostatnia liczba w range nie jest brana.", "Ostatnią liczbą będzie {{= n - 1}}."],
 "range kończy się przed {{n}}, więc ostatnia liczba to {{= n - 1}}. Potem raz pojawia się „koniec”.",
 "n", ("4",), ("3",), ("5",), ("6",), ("2",))

cw("pul-04", "przewidz", U, 2, "Zmienna nie patrzy wstecz", '''
cena = {{a}}
koszt = cena * {{s}}
cena = {{b}}
print(koszt)''',
 ["cena to {{a}}.", "Liczy koszt TERAZ i zapamiętuje sam wynik.", "Zmienia cenę, ale koszt jest już policzony.", "Wypisuje koszt."],
 ["Kiedy dokładnie Python liczy koszt?", "W chwili liczenia cena wynosiła {{a}}."],
 "Koszt policzono, gdy cena wynosiła {{a}}: {{a}} × {{s}} = {{= a * s}}. Python to nie Excel, wynik nie przelicza się sam.",
 "a s b", ("10", "3", "20"), ("5", "4", "50"), ("7", "2", "1"), ("12", "5", "15"), ("100", "2", "80"),
 pulapka="W Excelu komórka przeliczyłaby się sama. W Pythonie trzeba policzyć ją jeszcze raz.")

cw("blad-pul-01", "znajdz_blad", U, 2, "Zniknięta lista", '''
kwoty = [{{a}}, {{b}}, {{c}}]
kwoty = kwoty.sort()
print(kwoty)''',
 ["[[lista|Lista]] kwot.", "sort układa listę rosnąco, a wynik działania trafia do kwoty.", "Wypisuje kwoty."],
 ["Uruchom kod. Co się stało z listą?", "`sort()` zmienia listę na miejscu i oddaje None."],
 "`kwoty.sort()` układa listę, ale oddaje None, a `kwoty = ...` nadpisuje nim listę. Wystarczy samo `kwoty.sort()`. Wynik: {{= sorted([a, b, c])}}.",
 "a b c", ("30", "10", "20"), ("5", "9", "1"), ("250", "80", "120"), ("7", "3", "4"), ("99", "11", "55"),
 cel="Wypisać kwoty od najmniejszej.", linia_bledu=2, poprawka="kwoty.sort()", rodzaj="zmienna")

cw("pul-05", "przewidz", U, 3, "Pokazać to nie oddać", '''
def podwoj(x):
    print(x * 2)

wynik = podwoj({{x}})
print(wynik)''',
 ["Funkcja z jedną daną.", "Tylko pokazuje wynik na ekranie.", "Pusta linia.", "Uruchamia funkcję i zapamiętuje to, co ODDAŁA.", "Wypisuje zapamiętaną wartość."],
 ["Czy w funkcji jest [[return]]?", "Funkcja bez return oddaje None."],
 "Linia 4 uruchamia funkcję, więc na ekranie pojawia się {{= x * 2}}. Funkcja niczego nie oddała, więc `wynik` to None i to wypisuje linia 5.",
 "x", ("5",), ("8",), ("12",), ("3",), ("50",), pulapka="None na ekranie to zwykle znak, że zabrakło return.")

cw("pul-06", "przewidz", U, 3, "Czy to prawda?", '''
odpowiedz = "{{t}}"
if odpowiedz:
    print("tak")
else:
    print("nie")''',
 ["Tekst w cudzysłowie.", "Sprawdza, czy tekst jest niepusty. Nie patrzy na jego znaczenie.", "Gdy warunek prawdziwy.", "W przeciwnym razie.", "Gdy tekst jest pusty."],
 ["Python nie czyta treści, sprawdza tylko, czy tekst jest pusty.", "Fałszywy jest tylko pusty tekst: \"\"."],
 "„{{t}}” to niepusty tekst, więc warunek jest prawdziwy i pojawia się „tak”. Porównuj wprost, np. `odpowiedz == \"tak\"`.",
 "t", ("False",), ("0",), ("None",), ("nie",), ("brak",),
 pulapka="Liczba 0 jest fałszywa, ale tekst \"0\" jest prawdziwy.")

cw("blad-pul-02", "znajdz_blad", U, 3, "Warunek zawsze prawdziwy", '''
typ = "{{t}}"
if typ == "{{a}}" or "{{b}}":
    print("licznik")
else:
    print("ryczałt")''',
 ["Rodzaj medium.", "Sprawdza rodzaj medium.", "Dla mediów z licznikiem.", "W przeciwnym razie.", "Dla pozostałych."],
 ["Uruchom kod. Czy {{t}} powinno mieć licznik?", "Po `or` stoi sam tekst. Niepusty tekst jest zawsze prawdziwy."],
 "Python czyta to jako: (typ == \"{{a}}\") albo (\"{{b}}\"). Drugi kawałek jest zawsze prawdziwy. Porównanie trzeba powtórzyć po obu stronach `or`.",
 "t a b", ("smieci", "gaz", "prad"), ("internet", "woda", "gaz"), ("winda", "prad", "woda"), ("smieci", "co", "gaz"), ("ochrona", "gaz", "woda"),
 cel="Napisać „licznik” tylko dla: {{a}} i {{b}}. Dla reszty „ryczałt”.", linia_bledu=2, poprawka='if typ == "{{a}}" or typ == "{{b}}":', rodzaj="warunek")

lekcje = json.loads((DATA / "lessons.json").read_text(encoding="utf-8"))
for po_czym, s in SCIAGAWKI:
    tematy = [t for t in lekcje["tematy"] if t["id"] != s["id"]]
    tematy.insert([t["id"] for t in tematy].index(po_czym) + 1, s)
    lekcje["tematy"] = tematy
(DATA / "lessons.json").write_text(json.dumps(lekcje, ensure_ascii=False, indent=2), encoding="utf-8")

stare = json.loads((DATA / "exercises.json").read_text(encoding="utf-8"))
nowe = {e["id"]: e for e in E}
wynik = [nowe.pop(c["id"], c) for c in stare] + list(nowe.values())
(DATA / "exercises.json").write_text(json.dumps(wynik, ensure_ascii=False, indent=2), encoding="utf-8")
print(len(E), "w skrypcie, razem", len(wynik), "ćwiczeń,", sum(len(c["warianty"]) for c in wynik), "wariantów")
