"""Poziomy (2026-12): ćwiczenia uzupełniające, tak by każdy temat miał min. 2 ćwiczenia na każdym poziomie.

Uruchomienie:  python3 narzedzia/tresc_poziomy.py data/exercises.json data/lessons.json
Skrypt można puszczać wielokrotnie: ćwiczenie o istniejącym id zostaje ZASTĄPIONE, nowe — dopisane.
Każde nowe ćwiczenie ma od razu 5 wariantów.
"""
import json
import sys

PLIK, PLIK_LEKCJI = sys.argv[1], sys.argv[2]
istniejace = json.load(open(PLIK, encoding="utf-8"))
E = []


def _baza(id, typ, temat, poziom, tytul, kod, linie, podpowiedzi, wyjasnienie, pulapka, warianty, **dod):
    kod = kod.strip("\n")
    n = len(kod.split("\n"))
    assert len(linie) == n, (id, len(linie), n)
    assert len(podpowiedzi) == 2, id
    assert len(warianty) == 5, id
    for w in warianty:
        assert set(w) == set(warianty[0]), (id, w)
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


def warianty(klucze, *wiersze):
    """Krótszy zapis wariantów: klucze raz, potem same wartości."""
    return [dict(zip(klucze.split(), w)) for w in wiersze]


# =====================================================================
# PARTIA 1: start, typy, listy, słowniki, funkcje, wyjątki, życie
# =====================================================================

# ---------- START ----------
P("start-04", "start", 2, "Dwie wartości w print", '''
lokal = "{{lok}}"
metraz = {{m}}
print("Lokal", lokal)
print(lokal, metraz, "m2")
''', ["Zmienna lokal z tekstem \"{{lok}}\".",
      "Zmienna metraz z liczbą {{m}}.",
      "[[print]] dostaje DWIE wartości oddzielone przecinkiem: tekst „Lokal” i zmienną lokal.",
      "Tu trzy wartości: zmienna lokal, zmienna metraz i tekst „m2”."],
 ["Co pojawia się w wyniku w miejscu przecinka między wartościami w print?",
  "Każdy przecinek w print = jedna spacja w wyniku. Linia 3 da „Lokal {{lok}}”."],
 "Przecinki w print oddzielają wartości i same wstawiają między nie spację. Linia 3 wypisuje „Lokal {{lok}}”, "
 "a linia 4 trzy wartości po spacji: „{{lok}} {{m}} m2”.",
 "Przecinek w print wstawia spację — nie trzeba jej dopisywać ręcznie.",
 warianty("lok m", ("A3", "45"), ("B12", "62"), ("C7", "38"), ("D1", "120"), ("M4", "55")))

B("blad-start-03", "start", 2, "Tekst + liczba",
  "Wypisać lokal i jego zużycie prądu w jednej linii.", '''
lokal = "{{lok}}"
zuzycie = {{z}}
opis = lokal + ": " + zuzycie + " kWh"
print(opis)
''', 3, 'opis = lokal + ": " + str(zuzycie) + " kWh"', "typ",
  ["Zmienna lokal — tekst \"{{lok}}\".",
   "Zmienna zuzycie — liczba {{z}} (bez cudzysłowów).",
   "Skleja teksty znakiem + w jeden opis.",
   "Wypisuje gotowy opis."],
  ["Uruchom kod — jaki błąd się pojawia i w której linii?",
   "Znakiem + można skleić tylko tekst z tekstem. Liczbę trzeba najpierw zamienić na tekst: str(…)."],
  "Linia 3 próbuje skleić tekst z liczbą {{z}} → TypeError (Python nie zgaduje, czy to ma być dodawanie, czy sklejanie). "
  "Poprawka: str(zuzycie) zamienia liczbę na tekst „{{z}}”, wynik: „{{lok}}: {{z}} kWh”.",
  warianty("lok z", ("A3", "120"), ("B12", "87"), ("C7", "240"), ("D1", "56"), ("M4", "310")))

P("start-05", "start", 3, "sep i end", '''
a = "{{a}}"
b = {{b}}
print(a, b, sep="{{sep}}")
print(a, end="{{end}}")
print(b)
''', ["Zmienna a z tekstem \"{{a}}\".",
      "Zmienna b z liczbą {{b}}.",
      "sep= mówi, czym oddzielić wartości (zamiast zwykłej spacji).",
      "end= mówi, czym zakończyć wypisywanie (zamiast przejścia do nowej linii).",
      "Wypisuje b — tam, gdzie skończyła linia 4."],
  ["Domyślnie print oddziela wartości spacją i kończy przejściem do nowej linii. sep i end to zmieniają.",
   "Po linii 4 NIE ma nowej linii — linia 5 pisze dalej w tym samym wierszu."],
  "Linia 3: sep=\"{{sep}}\" zastępuje spację między wartościami → „{{a}}{{sep}}{{b}}”. "
  "Linia 4: end=\"{{end}}\" zastępuje przejście do nowej linii, więc linia 5 dopisuje {{b}} w tym samym wierszu → „{{a}}{{end}}{{b}}”.",
  "end zastępuje przejście do nowej linii — następny print pisze dalej w tym samym wierszu.",
  warianty("a b sep end", ("A3", "45", " | ", ": "), ("B12", "62", ";", " = "), ("C7", "38", " - ", ""),
           ("D1", "120", ", ", " -> "), ("M4", "55", "/", "|")))

B("blad-start-04", "start", 3, "Wszystko w jednej linii",
  "Wypisać nagłówek raportu w osobnej linii, a pod nim zużycie i kwotę w jednej linii.", '''
lok = "{{lok}}"
print("Raport lokalu", lok, end=" ")
print("Zużycie:", {{z}}, end=" | ")
print("Do zapłaty:", {{k}})
''', 2, 'print("Raport lokalu", lok)', "argumenty",
  ["Zmienna lok z numerem lokalu.",
   "Wypisuje nagłówek; end=\" \" kończy spacją zamiast nowej linii.",
   "Wypisuje zużycie; end=\" | \" kończy kreską — następny print pisze dalej w tej linii.",
   "Wypisuje kwotę i (domyślnie) przechodzi do nowej linii."],
  ["Uruchom kod i porównaj z oczekiwanym wynikiem — gdzie powinna być nowa linia?",
   "Który print NIE powinien mieć end=…? Ten, po którym ma się zacząć nowa linia."],
  "Nagłówek ma być w osobnej linii, ale linia 2 ma end=\" \", więc linia 3 dopisuje się w tym samym wierszu. "
  "Linia 3 ma end=\" | \" celowo — zużycie i kwota mają być razem. Poprawka: usunąć end z linii 2.",
  warianty("lok z k", ("A3", "120", "85.5"), ("B12", "87", "61.2"), ("C7", "240", "168"),
           ("D1", "56", "39.9"), ("M4", "310", "217")))

# ---------- TYPY ----------
B("blad-typy-03", "typy", 3, "Porównanie tekstów",
  "Sprawdzić, czy odczyt przekracza limit.", '''
limit = "{{lim}}"
odczyt = "{{o}}"
if odczyt > limit:
    print("Przekroczono limit")
else:
    print("W normie")
''', 3, "if int(odczyt) > int(limit):", "typ",
  ["Limit zapisany jako tekst (w cudzysłowach) — tak przychodzi np. z arkusza albo CSV.",
   "Odczyt — też tekst.",
   "Porównuje odczyt z limitem.",
   "Wypisuje ostrzeżenie, gdy odczyt jest większy.",
   "W przeciwnym razie…",
   "…wypisuje, że jest w normie."],
  ["Jakiego [[typ|typu]] są limit i odczyt? Zwróć uwagę na cudzysłowy.",
   "Teksty porównuje się znak po znaku, jak słowa w słowniku: liczy się PIERWSZY znak, nie wielkość liczby."],
  "Obie wartości to teksty, więc linia 3 porównuje je znak po znaku: pierwszy znak \"{{o}}\" to {{= str(o)[0]}}, "
  "a \"{{lim}}\" to {{= str(lim)[0]}}. Porównanie tekstów daje {{= str(o) > str(lim)}}, a liczb {{= o > lim}}. "
  "Poprawka: int(odczyt) > int(limit).",
  warianty("o lim", ("120", "95"), ("85", "700"), ("30", "4"), ("9", "10"), ("1000", "250")))

# ---------- LISTY ----------
S("sl-listy-03", "listy", 1, "append krok po kroku", '''
odczyty = []
odczyty.append({{a}})
odczyty.append({{b}})
odczyty.append({{c}})
print(len(odczyty))
''', ["odczyty"],
  ["Tworzy pustą [[lista|listę]].",
   "[[append]] dokłada {{a}} na koniec listy.",
   "Dokłada {{b}} na koniec.",
   "Dokłada {{c}} na koniec.",
   "[[len]] — ile elementów ma lista."],
  ["Lista zaczyna się pusta: [].", "append zawsze dokłada na KONIEC — kolejność to kolejność linii."],
  "Lista rośnie po jednym elemencie: [] → [{{a}}] → [{{a}}, {{b}}] → [{{a}}, {{b}}, {{c}}]. Na końcu ma 3 elementy.",
  warianty("a b c", ("120", "135", "150"), ("8", "3", "5"), ("40", "40", "41"), ("1500", "1620", "1700"), ("7", "12", "2")))

# ---------- SŁOWNIKI ----------
P("slowniki-04", "slowniki", 1, "Zmiana wartości w słowniku", '''
lokal = {"numer": "{{lok}}", "czynsz": {{c}}}
lokal["czynsz"] = {{n}}
print(lokal["numer"], lokal["czynsz"])
''', ["[[slownik|Słownik]] z dwoma [[klucz|kluczami]]: numer i czynsz.",
      "Pod klucz \"czynsz\" wkłada nową wartość {{n}} — stara znika.",
      "Wypisuje wartość pod kluczem numer i pod kluczem czynsz."],
  ["Co się dzieje ze starą wartością, gdy przypiszesz coś pod ten sam klucz?",
   "Klucz zostaje ten sam, zmienia się tylko wartość: czynsz to teraz {{n}}."],
  "Linia 2 nadpisuje wartość pod kluczem \"czynsz\": {{c}} znika, zostaje {{n}}. Linia 3 wypisuje „{{lok}} {{n}}”.",
  None,
  warianty("lok c n", ("A3", "1200", "1350"), ("B12", "900", "950"), ("C7", "2100", "1900"),
           ("D1", "750", "800"), ("M4", "1500", "1620")))

# ---------- FUNKCJE ----------
B("blad-funkcje-03", "funkcje", 1, "Funkcja bez wywołania",
  "Wypisać saldo lokalu {{lok}}.", '''
def pokaz_saldo():
    print("Saldo lokalu {{lok}}:", {{s}})
pokaz_saldo
''', 3, "pokaz_saldo()", "wywolanie",
  ["Definiuje [[funkcja|funkcję]] pokaz_saldo — na razie tylko ją zapisuje, nic nie wykonuje.",
   "Ciało funkcji: wypisuje saldo (wykona się dopiero przy wywołaniu).",
   "Nazwa funkcji — bez nawiasów."],
  ["Uruchom kod. Czy coś się wypisuje?",
   "def tylko zapisuje funkcję. Żeby ją uruchomić, trzeba dopisać nawiasy: nazwa()."],
  "Linie 1–2 tylko definiują funkcję. Linia 3 podaje samą nazwę, bez nawiasów — funkcja się nie uruchamia i nic się nie wypisuje. "
  "Poprawka: pokaz_saldo() → wypisze „Saldo lokalu {{lok}}: {{s}}”.",
  warianty("lok s", ("A3", "-120"), ("B12", "0"), ("C7", "45.5"), ("D1", "-300"), ("M4", "80")))

# ---------- WYJĄTKI ----------
P("wyjatki-04", "wyjatki", 1, "Błąd zatrzymuje program", '''
print("Start")
kwota = {{k}} / {{d}}
print("Kwota:", kwota)
print("Koniec")
''', ["Wypisuje „Start”.",
      "Dzieli {{k}} przez {{d}}.",
      "Wypisuje wynik dzielenia.",
      "Wypisuje „Koniec”."],
  ["Przez co dzieli linia 2? Czy da się tak podzielić?",
   "Dzielenie przez 0 to [[wyjatek|wyjątek]] ZeroDivisionError. Po wyjątku program się zatrzymuje."],
  "Linia 1 wypisuje „Start”. Linia 2 dzieli {{k}} przez 0 → ZeroDivisionError. Program zatrzymuje się w tym miejscu, "
  "więc linie 3 i 4 już się nie wykonują.",
  "Po nieobsłużonym błędzie program staje — dalsze linie się nie wykonują.",
  warianty("k d", ("1200", "0"), ("450", "0"), ("99", "0"), ("3000", "0"), ("75", "0")))

# ---------- ŻYCIE ----------
P("zycie-01", "zycie", 1, "Suma dwóch faktur", '''
faktura_1 = {{a}}
faktura_2 = {{b}}
razem = faktura_1 + faktura_2
print("Razem:", razem)
''', ["Kwota pierwszej faktury.",
      "Kwota drugiej faktury.",
      "Dodaje obie kwoty.",
      "Wypisuje tekst i sumę."],
  ["Obie kwoty to liczby — znak + je dodaje.", "Wynik: {{a}} + {{b}}."],
  "Linia 3 dodaje {{a}} i {{b}}, więc razem = {{= a + b}}. Linia 4 wypisuje „Razem: {{= a + b}}”.",
  None,
  warianty("a b", ("450", "120"), ("1200", "350"), ("75.5", "24"), ("310", "90"), ("88", "12.5")))

S("sl-zycie-03", "zycie", 1, "Odczyt minus odczyt", '''
stary = {{s}}
nowy = {{n}}
zuzycie = nowy - stary
koszt = zuzycie * {{c}}
print(zuzycie, koszt)
''', ["stary", "nowy", "zuzycie", "koszt"],
  ["Poprzedni odczyt licznika wody (m³).",
   "Obecny odczyt.",
   "Zużycie = nowy odczyt minus stary.",
   "Koszt = zużycie razy stawka {{c}} zł za m³.",
   "Wypisuje zużycie i koszt."],
  ["Każda linia tworzy jedną nową zmienną — po kolei.",
   "zuzycie = {{n}} − {{s}}. Koszt to zużycie razy {{c}}."],
  "stary = {{s}}, nowy = {{n}}, zuzycie = {{n}} − {{s}} = {{= n - s}}, koszt = {{= n - s}} × {{c}} = {{= (n - s) * c}}.",
  warianty("s n c", ("120", "135", "12"), ("458", "470", "15"), ("1003", "1021", "11"),
           ("77", "80", "14"), ("250", "262", "13")))

P("zycie-02", "zycie", 2, "Najemcy z zaległością", '''
saldo = {"{{a}}": {{sa}}, "{{b}}": {{sb}}, "{{c}}": {{sc}}}
for lokal, kwota in saldo.items():
    if kwota < 0:
        print(lokal, kwota)
''', ["Saldo każdego lokalu: ujemne = najemca jest winien pieniądze.",
      "[[for|Pętla]] po parach klucz–wartość ([[items]]): lokal i jego kwota.",
      "Warunek: tylko kwoty mniejsze od zera.",
      "Wypisuje lokal i kwotę."],
  ["Które salda są mniejsze od zera? Uwaga na 0.",
   "0 < 0 to fałsz — saldo zero nie jest zaległością. Kolejność wypisywania = kolejność w słowniku."],
  "Pętla przechodzi po lokalach w kolejności ze słownika, a if przepuszcza tylko ujemne salda. "
  "Wypisze: {{= '; '.join(str(l) + ' ' + str(k) for l, k in [(a, sa), (b, sb), (c, sc)] if k < 0)}}. "
  "Salda 0 i dodatnie nie przechodzą przez warunek.",
  "Saldo 0 nie spełnia warunku kwota < 0.",
  warianty("a sa b sb c sc", ("A3", "-120", "B12", "0", "C7", "-45"), ("D1", "0", "M4", "-300", "A1", "-10"),
           ("B2", "-80", "C3", "20", "D4", "0"), ("M1", "0", "M2", "-15", "M3", "-15"),
           ("A5", "-200", "A6", "-1", "A7", "0")))

# =====================================================================
# PARTIA 2: f-stringi, składane, klasy, json, daty, csv, api, skrypty
# =====================================================================

# ---------- F-STRINGI ----------
P("fstr-03", "fstringi", 3, "Wyrównanie kolumn", '''
for lok, kwota in [("{{a}}", {{x}}), ("{{b}}", {{y}})]:
    print(f"{lok:<5}|{kwota:>8.2f}")
''', ["Pętla po dwóch parach: numer lokalu i kwota.",
      "<5 — tekst do lewej, uzupełniony spacjami do 5 znaków; >8.2f — liczba do prawej na 8 znakach, 2 miejsca po przecinku."],
  ["Policz znaki: lewa kolumna zawsze ma 5 znaków, prawa zawsze 8.",
   "Najpierw zrób z kwoty tekst z 2 miejscami po przecinku, a potem dopisz z PRZODU tyle spacji, żeby miał 8 znaków."],
  "Format :<5 dopisuje spacje ZA numerem lokalu do 5 znaków, a :>8.2f robi z kwoty tekst z 2 miejscami po przecinku "
  "i dopisuje spacje PRZED nim do 8 znaków. Dzięki temu kreski | są w jednej kolumnie: "
  "„{{= str(a).ljust(5)}}|{{= '%8.2f' % x}}” i „{{= str(b).ljust(5)}}|{{= '%8.2f' % y}}”.",
  "Spacje dopisane przez wyrównanie są częścią wyniku — liczą się jak zwykłe znaki.",
  warianty("a x b y", ("A3", "120", "B12", "87.5"), ("C7", "1500.4", "D1", "9"), ("M4", "45.25", "A10", "310"),
           ("B2", "7", "C15", "2048.1"), ("D3", "66.6", "M1", "1000")))

B("blad-fstr-03", "fstringi", 3, "Separator tysięcy",
  "Wypisać sumę z przecinkami co trzy cyfry i 2 miejscami po przecinku.", '''
kwoty = [{{a}}, {{b}}]
suma = sum(kwoty)
print(f"Suma: {suma:.2f,} zł")
''', 3, 'print(f"Suma: {suma:,.2f} zł")', "fstring",
  ["Lista dwóch kwot.",
   "Suma kwot.",
   "Wypisuje sumę w [[fstring|f-stringu]] z formatem po dwukropku."],
  ["Uruchom kod — jaki błąd wskazuje linia 3?",
   "W formacie przecinek (separator tysięcy) stoi PRZED .2f: {liczba:,.2f}."],
  "Format po dwukropku ma ustaloną kolejność: najpierw przecinek (separator tysięcy), potem .2f. "
  "Zapis .2f, Python odrzuca (ValueError). Po poprawce: „Suma: {{= '{:,.2f}'.format(a + b)}} zł”.",
  warianty("a b", ("12000", "345.6"), ("1500", "2750.5"), ("999", "1"), ("48200", "1310.25"), ("250000", "7400")))

# ---------- SKŁADANE ----------
P("skl-03", "skladane", 1, "Duże litery", '''
lokale = [{{lista}}]
duze = [l.upper() for l in lokale]
print(duze)
print(lokale)
''', ["Lista numerów lokali (teksty).",
      "[[skladana|Lista składana]]: dla każdego l z listy lokale weź l.upper() (wielkie litery) — powstaje NOWA lista.",
      "Wypisuje nową listę.",
      "Wypisuje starą listę."],
  ["Czytaj linię 2 od środka: „dla każdego l w lokale” → „weź l.upper()”.",
   "Lista składana tworzy NOWĄ listę — stara zostaje bez zmian."],
  "Linia 2 buduje nową listę: każdy element zamieniony na wielkie litery → {{= [x.upper() for x in lista]}}. "
  "Lista lokale się nie zmienia, więc linia 4 wypisuje {{= list(lista)}}.",
  "Lista składana nie zmienia oryginału — tworzy nową listę.",
  warianty("lista", ('"a1", "b2", "c3"',), ('"m4", "m5"',), ('"d1", "Lok", "x"',), ('"a10", "b"',), ('"c7", "c8", "c9"',)))

S("sl-skl-02", "skladane", 1, "Długości nazw", '''
nazwy = [{{lista}}]
dlugosci = [len(n) for n in nazwy]
najdluzsza = max(dlugosci)
print(najdluzsza)
''', ["dlugosci", "najdluzsza"],
  ["Lista imion najemców.",
   "Lista składana: [[len]] każdego imienia → lista liczb.",
   "[[minmax|max]] — największa liczba z listy.",
   "Wypisuje wynik."],
  ["len(\"Ola\") to 3 — liczba liter.", "dlugosci ma tyle elementów, ile imion, w tej samej kolejności."],
  "dlugosci = {{= [len(x) for x in lista]}} (liczba liter każdego imienia), najdluzsza = {{= max(len(x) for x in lista)}}.",
  warianty("lista", ('"Anna", "Jan", "Ola"',), ('"Ewa", "Marek"',), ('"Zofia", "Ida", "Tomasz"',),
           ('"Jan", "Ewa"',), ('"Barbara", "Adam", "Iwona"',)))

# ---------- KLASY ----------
P("kl-03", "klasy", 1, "Dwa obiekty, dwa stany", '''
class Licznik:
    def __init__(self, stan):
        self.stan = stan

woda = Licznik({{a}})
prad = Licznik({{b}})
print(woda.stan)
print(prad.stan)
''', ["[[klasa|Klasa]] Licznik — przepis na obiekt licznika.",
      "[[init|__init__]] uruchamia się przy tworzeniu obiektu i dostaje stan.",
      "[[self|self]].stan — zapisuje stan W TYM konkretnym obiekcie.",
      "Pusta linia.",
      "Tworzy [[obiekt]] woda ze stanem {{a}}.",
      "Tworzy drugi obiekt prad ze stanem {{b}}.",
      "Wypisuje stan licznika wody.",
      "Wypisuje stan licznika prądu."],
  ["Każde wywołanie Licznik(…) tworzy osobny obiekt z własnym stanem.",
   "woda.stan to wartość podana przy tworzeniu wody (linia 5)."],
  "Linie 5 i 6 tworzą dwa osobne obiekty z tej samej klasy. Każdy pamięta swój stan: woda.stan = {{a}}, prad.stan = {{b}}.",
  None,
  warianty("a b", ("120", "4500"), ("87", "1320"), ("15", "980"), ("301", "7720"), ("44", "2100")))

B("blad-kl-03", "klasy", 1, "Zapomniany self",
  "Wypisać opis lokalu, np. „Lokal 12”.", '''
class Lokal:
    def __init__(self, nr):
        self.nr = nr
    def opis(self):
        return "Lokal " + str(nr)
l = Lokal({{nr}})
print(l.opis())
''', 5, '        return "Lokal " + str(self.nr)', "obiekt",
  ["Klasa Lokal.",
   "__init__ dostaje numer lokalu.",
   "Zapisuje numer w obiekcie jako self.nr.",
   "[[metoda|Metoda]] opis.",
   "Zwraca tekst z numerem lokalu.",
   "Tworzy obiekt lokalu nr {{nr}}.",
   "Wypisuje wynik metody opis."],
  ["Uruchom kod — jaki błąd, w której linii?",
   "Numer został zapisany w linii 3 jako self.nr. W metodzie trzeba go odczytać tak samo: self.nr."],
  "W linii 5 jest samo nr, ale takiej zmiennej w metodzie opis nie ma → NameError. Numer siedzi w obiekcie jako self.nr. "
  "Po poprawce wypisze „Lokal {{nr}}”.",
  warianty("nr", ("12",), ("7",), ("21",), ("104",), ("3",)))

# ---------- JSON ----------
P("js-03", "json", 1, "Słownik na tekst", '''
import json
dane = {"lokal": "{{lok}}", "saldo": {{s}}}
tekst = json.dumps(dane)
print(tekst)
print(type(tekst))
''', ["[[import]] modułu [[json]].",
      "Słownik z danymi lokalu.",
      "[[dumps|json.dumps]] zamienia słownik na TEKST w formacie JSON.",
      "Wypisuje ten tekst.",
      "[[type]] — jakiego typu jest tekst."],
  ["JSON zawsze używa podwójnych cudzysłowów.", "dumps = „dump string”: wynik to tekst (str), nie słownik."],
  "json.dumps robi ze słownika tekst JSON: {\"lokal\": \"{{lok}}\", \"saldo\": {{s}}} — z podwójnymi cudzysłowami. "
  "To zwykły tekst, więc type pokazuje <class 'str'>.",
  "Wynik dumps to tekst (str) — nie da się z niego odczytać tekst[\"saldo\"].",
  warianty("lok s", ("A3", "-50"), ("B12", "0"), ("C7", "120"), ("D1", "-300"), ("M4", "15")))

S("sl-js-02", "json", 1, "Wyciągnij pole", '''
import json
tekst = '{"lokal": "{{lok}}", "saldo": {{s}}}'
dane = json.loads(tekst)
saldo = dane["saldo"]
nowe = saldo + {{w}}
''', ["dane", "saldo", "nowe"],
  ["Moduł json.",
   "Tekst w formacie JSON — tak przychodzi z API.",
   "[[loads|json.loads]] zamienia tekst na słownik.",
   "Odczytuje saldo ze słownika.",
   "Dolicza wpłatę {{w}}."],
  ["Po linii 3 dane to słownik — taki sam jak w tekście, tylko już „żywy”.",
   "saldo to liczba {{s}}; nowe = {{s}} + {{w}}."],
  "dane = słownik z tekstu, saldo = {{s}}, nowe = {{s}} + {{w}} = {{= s + w}}.",
  warianty("lok s w", ("A3", "-50", "50"), ("B12", "-120", "100"), ("C7", "0", "35"), ("D1", "-300", "150"), ("M4", "20", "80")))

# ---------- DATY ----------
P("dt-03", "daty", 1, "Dzień, miesiąc, rok", '''
from datetime import date
d = date({{r}}, {{m}}, {{dz}})
print(d.day, d.month)
print(d)
''', ["Import typu date z modułu [[datetime]].",
      "Tworzy datę: rok, miesiąc, dzień — w tej kolejności.",
      ".day i .month — dzień i miesiąc jako liczby.",
      "Cała data."],
  ["W date(…) kolejność to rok, miesiąc, dzień.",
   "print(data) pokazuje format rok-miesiąc-dzień, z zerami z przodu (np. 03)."],
  "date({{r}}, {{m}}, {{dz}}) to {{dz}}.{{m}}.{{r}}. Linia 3 wypisuje dzień i miesiąc: „{{dz}} {{m}}”. "
  "Linia 4 wypisuje całą datę w formacie rok-miesiąc-dzień: {{= date(r, m, dz)}}.",
  "print(data) daje format 2026-03-05 (rok-miesiąc-dzień z zerami), a nie 5.3.2026.",
  warianty("r m dz", ("2026", "3", "5"), ("2026", "11", "20"), ("2025", "1", "9"), ("2026", "7", "31"), ("2027", "12", "1")))

W("wyj-dt-02", "daty", 1, "Data faktury", '''
from datetime import date, timedelta
wystawiona = date({{r}}, {{m}}, {{d}})
termin = wystawiona + timedelta(days={{n}})
print("Zapłać do:", termin.strftime("%d.%m.%Y"))
''', ["Import typów date i [[timedelta]].",
      "Data wystawienia faktury.",
      "Termin = data wystawienia + {{n}} dni.",
      "strftime zamienia datę na tekst w podanym formacie: dzień.miesiąc.rok."],
  ["Co oznacza timedelta(days={{n}})?", "Co robi %d.%m.%Y?"],
  "Liczy termin płatności faktury: data wystawienia {{d}}.{{m}}.{{r}} + {{n}} dni i wypisuje go w polskim formacie "
  "({{= '%02d.%02d.%d' % (lambda t: (t.day, t.month, t.year))(date(r, m, d) + timedelta(days=n))}}).",
  ["bierze datę wystawienia faktury", "dolicza liczbę dni, czyli liczy termin płatności",
   "wypisuje termin w formacie dzień.miesiąc.rok"],
  warianty("r m d n", ("2026", "3", "10", "14"), ("2026", "1", "25", "7"), ("2026", "6", "20", "30"),
           ("2026", "12", "28", "14"), ("2027", "2", "15", "21")))

# ---------- CSV ----------
P("csv-03", "csv", 1, "Podział po średniku", '''
wiersz = "{{lok}};{{imie}};{{k}}"
pola = wiersz.split(";")
print(pola)
print(pola[2])
''', ["Jeden wiersz z pliku CSV: pola rozdzielone średnikiem.",
      "split(\";\") tnie tekst w miejscach średnika → lista kawałków.",
      "Wypisuje całą listę.",
      "Element o [[indeks|indeksie]] 2, czyli trzeci."],
  ["Ile kawałków powstanie z dwóch średników?", "Każdy kawałek to tekst — w liście będzie w cudzysłowach. Indeksy od 0."],
  "split tnie wiersz na 3 teksty: {{= [str(lok), str(imie), str(k)]}}. Linia 4 wypisuje trzeci element (indeks 2): {{k}}.",
  "Po split wszystkie pola są tekstami — także „liczby”.",
  warianty("lok imie k", ("A3", "Anna", "120"), ("B12", "Jan", "85.5"), ("C7", "Ola", "0"), ("D1", "Ewa", "-40"), ("M4", "Marek", "310")))

S("sl-csv-02", "csv", 1, "Wiersz na liczby", '''
wiersz = "{{lok}};{{w}};{{p}}"
pola = wiersz.split(";")
woda = int(pola[1])
prad = int(pola[2])
print(woda + prad)
''', ["pola", "woda", "prad"],
  ["Wiersz CSV: lokal;woda;prąd.",
   "Tnie po średniku na listę tekstów.",
   "Drugi element (indeks 1) zamieniony na liczbę [[int]].",
   "Trzeci element (indeks 2) jako liczba.",
   "Dodaje liczby."],
  ["pola to lista tekstów — z cudzysłowami.", "int(\"{{w}}\") daje liczbę {{w}} — już bez cudzysłowów."],
  "pola = {{= [str(lok), str(w), str(p)]}} (same teksty), woda = {{w}}, prad = {{p}} (już liczby), suma = {{= w + p}}.",
  warianty("lok w p", ("A3", "12", "140"), ("B12", "7", "95"), ("C7", "20", "310"), ("D1", "3", "45"), ("M4", "15", "220")))

# ---------- API ----------
P("api-03", "api", 1, "Status odpowiedzi", '''
import requests
odp = requests.get("https://api.test/{{sc}}")
print(odp.status_code)
print(odp.ok)
''', ["Biblioteka [[requests]] (tu symulowana, bez internetu).",
      "Zapytanie GET pod adres — wynik to obiekt odpowiedzi.",
      "[[status|Kod HTTP]]: 200 = OK, 404 = nie ma, 500 = błąd serwera.",
      "odp.ok — True, gdy kod jest mniejszy niż 400."],
  ["API zna: kurs/EUR, kurs/USD, kurs/CHF, kurs/GBP, najemcy/7, 12, 14, 21, 30. Adres „awaria” zwraca błąd serwera.",
   "Nieznany adres → 404. ok jest True tylko dla kodów poniżej 400."],
  "Adres {{sc}} daje kod {{= {'kurs/EUR': 200, 'awaria': 500, 'najemcy/99': 404, 'najemcy/12': 200, 'kurs/PLN': 404}[sc]}}, "
  "więc ok = {{= {'kurs/EUR': 200, 'awaria': 500, 'najemcy/99': 404, 'najemcy/12': 200, 'kurs/PLN': 404}[sc] < 400}}.",
  "Odpowiedź przychodzi także przy błędzie — trzeba sprawdzić kod, a nie tylko czy coś wróciło.",
  warianty("sc", ("kurs/EUR",), ("awaria",), ("najemcy/99",), ("najemcy/12",), ("kurs/PLN",)))

W("wyj-api-02", "api", 1, "Pobierz i wypisz", '''
import requests
odp = requests.get("https://api.test/najemcy/{{nr}}")
dane = odp.json()
print(dane["imie"], dane["saldo"])
''', ["Biblioteka requests (symulowana).",
      "Pobiera dane najemcy nr {{nr}} z API.",
      ".json() zamienia odpowiedź na słownik.",
      "Wypisuje imię i saldo ze słownika."],
  ["Jaki adres odpytuje linia 2?", "Co jest w słowniku dane?"],
  "Pobiera z API dane najemcy lokalu {{nr}}, zamienia odpowiedź na słownik i wypisuje imię oraz saldo najemcy.",
  ["pobiera z API dane jednego najemcy (lokal {{nr}})", "zamienia odpowiedź na słownik",
   "wypisuje imię i saldo najemcy"],
  warianty("nr", ("12",), ("14",), ("21",), ("7",), ("30",)))

# ---------- SKRYPTY ----------
P("skr-04", "skrypty", 1, "Krótki raport", '''
odczyty = {"{{a}}": {{x}}, "{{b}}": {{y}}}
stawka = {{s}}
suma = 0
for lokal, zuzycie in odczyty.items():
    koszt = zuzycie * stawka
    suma = suma + koszt
    print(lokal, koszt)
print("Razem:", suma)
''', ["Zużycie wody (m³) w dwóch lokalach.",
      "Stawka za m³.",
      "Suma startuje od 0.",
      "Pętla po parach lokal–zużycie.",
      "Koszt lokalu.",
      "Dolicza koszt do sumy.",
      "Wypisuje lokal i jego koszt (w pętli — dla każdego lokalu).",
      "Po pętli (brak wcięcia) — wypisuje sumę raz."],
  ["Linia 7 ma wcięcie (w pętli), linia 8 — nie.", "Dwa lokale → dwie linie z kosztami, potem jedna z sumą."],
  "Dla każdego lokalu liczy koszt = zużycie × {{s}} i wypisuje go: {{a}} {{= x * s}}, {{b}} {{= y * s}}. "
  "Po pętli wypisuje „Razem: {{= x * s + y * s}}”.",
  None,
  warianty("a x b y s", ("A3", "12", "B12", "7", "15"), ("C7", "20", "D1", "3", "12"), ("M4", "9", "M5", "11", "14"),
           ("A1", "5", "A2", "18", "13"), ("B3", "14", "C3", "6", "11")))

W("wyj-skr-03", "skrypty", 1, "Czynsz plus media", '''
czynsz = {{c}}
media = [{{lista}}]
razem = czynsz + sum(media)
if razem > {{lim}}:
    print("Wysoka kwota:", razem)
else:
    print("Do zapłaty:", razem)
''', ["Czynsz za lokal.",
      "Opłaty za media (np. woda, prąd, gaz).",
      "Suma: czynsz + wszystkie media ([[sum]]).",
      "Sprawdza, czy suma przekracza {{lim}}.",
      "Jeśli tak — ostrzeżenie z kwotą.",
      "W przeciwnym razie…",
      "…zwykła informacja o kwocie."],
  ["Co sumuje linia 3?", "Kiedy wypisze się „Wysoka kwota”?"],
  "Liczy, ile najemca ma zapłacić w miesiącu: czynsz {{c}} + media ({{= sum(lista)}}) = {{= c + sum(lista)}}. "
  "Jeśli suma przekracza {{lim}}, oznacza ją jako wysoką.",
  ["dodaje czynsz i sumę opłat za media", "porównuje wynik z progiem {{lim}}",
   "wypisuje kwotę — z ostrzeżeniem, gdy jest za wysoka"],
  warianty("c lista lim", ("1200", "80, 150, 60", "1400"), ("900", "45, 90", "1200"), ("1500", "120, 200, 90", "1800"),
           ("750", "30, 60, 25", "800"), ("2000", "100, 180", "2500")))

B("blad-skr-03", "skrypty", 2, "Zużycie odwrotnie",
  "Policzyć zużycie każdego lokalu (nowy odczyt minus stary) i oznaczyć te powyżej {{lim}}.", '''
odczyty = [
    ("{{a}}", {{a1}}, {{a2}}),
    ("{{b}}", {{b1}}, {{b2}}),
]
for lokal, stary, nowy in odczyty:
    zuzycie = stary - nowy
    if zuzycie > {{lim}}:
        print(lokal, "duże zużycie:", zuzycie)
    else:
        print(lokal, "OK:", zuzycie)
''', 6, "    zuzycie = nowy - stary", "operator",
  ["Lista odczytów: (lokal, stary odczyt, nowy odczyt).",
   "Lokal {{a}}.",
   "Lokal {{b}}.",
   "Koniec listy.",
   "Pętla: każdą krotkę rozpakowuje na lokal, stary i nowy.",
   "Liczy zużycie.",
   "Sprawdza, czy zużycie przekracza {{lim}}.",
   "Wypisuje ostrzeżenie.",
   "W przeciwnym razie…",
   "…wypisuje OK."],
  ["Uruchom kod. Czy zużycie może być ujemne?",
   "Licznik rośnie — nowy odczyt jest większy od starego."],
  "Linia 6 odejmuje w złą stronę (stary − nowy), więc zużycie wychodzi ujemne i nigdy nie przekracza {{lim}}. "
  "Poprawka: nowy − stary → {{a}}: {{= a2 - a1}}, {{b}}: {{= b2 - b1}}.",
  warianty("a a1 a2 b b1 b2 lim", ("A3", "120", "135", "B12", "458", "470", "14"), ("C7", "1003", "1030", "D1", "77", "80", "20"),
           ("M4", "250", "262", "M5", "300", "301", "10"), ("A1", "40", "52", "A2", "610", "640", "25"),
           ("B3", "999", "1008", "C3", "12", "30", "15")))

S("sl-skr-01", "skrypty", 2, "Faktury po miesiącu", '''
faktury = [("{{m1}}", {{k1}}), ("{{m2}}", {{k2}}), ("{{m3}}", {{k3}})]
suma = {}
for miesiac, kwota in faktury:
    stara = suma.get(miesiac, 0)
    suma[miesiac] = stara + kwota
print(suma)
''', ["miesiac", "kwota", "suma"],
  ["Lista faktur: (miesiąc, kwota).",
   "Pusty słownik na sumy miesięcy.",
   "Pętla po fakturach.",
   "[[get]]: dotychczasowa suma miesiąca albo 0, gdy miesiąca jeszcze nie ma.",
   "Zapisuje nową sumę miesiąca.",
   "Wypisuje sumy."],
  ["Gdy miesiąc pojawia się drugi raz, get zwraca to, co już jest w słowniku.",
   "Słownik ma tyle kluczy, ile RÓŻNYCH miesięcy."],
  "Każda faktura dokłada swoją kwotę do sumy swojego miesiąca. Ten sam miesiąc drugi raz → dodaje do istniejącej wartości. "
  "Wynik: {{= {str(m): sum(k for mm, k in [(m1, k1), (m2, k2), (m3, k3)] if mm == m) for m in [m1, m2, m3]} }}.",
  warianty("m1 k1 m2 k2 m3 k3", ("01", "120", "02", "80", "01", "50"), ("03", "200", "03", "40", "04", "90"),
           ("05", "70", "06", "30", "06", "25"), ("11", "500", "12", "120", "11", "60"), ("07", "15", "08", "45", "07", "15")))

# =====================================================================

NOWY_RODZAJ = {"id": "wywolanie", "nazwa": "Brak wywołania ()",
               "opis": "nazwa funkcji bez nawiasów — funkcja się nie uruchamia"}
lekcje = json.load(open(PLIK_LEKCJI, encoding="utf-8"))
if not any(r["id"] == NOWY_RODZAJ["id"] for r in lekcje["rodzaje_bledow"]):
    lekcje["rodzaje_bledow"].append(NOWY_RODZAJ)
    json.dump(lekcje, open(PLIK_LEKCJI, "w", encoding="utf-8"), ensure_ascii=False, indent=2)

nowe = {e["id"]: e for e in E}
wynik = [nowe.pop(c["id"], c) for c in istniejace] + list(nowe.values())
json.dump(wynik, open(PLIK, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
from collections import Counter  # noqa: E402
print(len(E), "w skrypcie:", dict(Counter(e["typ"] for e in E)), "| razem", len(wynik))
