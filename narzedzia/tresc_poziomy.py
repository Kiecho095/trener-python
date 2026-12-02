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
