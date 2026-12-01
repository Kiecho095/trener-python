"""Etap 6: nowe tematy. Dopisuje ćwiczenia do istniejącego exercises.json (po build_v5)."""
import json, sys
PLIK = sys.argv[1]
istniejace = [c for c in json.load(open(PLIK, encoding="utf-8"))]
E = []

def _baza(id, typ, temat, poziom, tytul, kod, linie, podpowiedzi, wyjasnienie, pulapka, warianty, **dod):
    kod = kod.strip("\n")
    n = len(kod.split("\n"))
    assert len(linie) == n, (id, len(linie), n)
    assert len(podpowiedzi) == 2, id
    assert len(warianty) >= 2, id
    for w in warianty:
        assert set(w) == set(warianty[0]), (id, w)
    E.append({"id": id, "typ": typ, "temat": temat, "poziom": poziom, "tytul": tytul, "kod": kod,
              "podpowiedzi": podpowiedzi, "linie": {str(i + 1): t for i, t in enumerate(linie)},
              "wyjasnienie": wyjasnienie, "pulapka": pulapka, **dod, "warianty": warianty})

def P(id, temat, poziom, tytul, kod, linie, podp, wyj, pulapka, warianty):
    _baza(id, "przewidz", temat, poziom, tytul, kod, linie, podp, wyj, pulapka, warianty)
def B(id, temat, poziom, tytul, cel, kod, linia_bledu, poprawka, rodzaj, linie, podp, wyj, warianty):
    _baza(id, "znajdz_blad", temat, poziom, tytul, kod, linie, podp, wyj, None, warianty, cel=cel, linia_bledu=linia_bledu, poprawka=poprawka, rodzaj=rodzaj)
def W(id, temat, poziom, tytul, kod, linie, podp, wzorzec, punkty, warianty):
    _baza(id, "wyjasnij", temat, poziom, tytul, kod, linie, podp, wzorzec, None, warianty, punkty=punkty)
def S(id, temat, poziom, tytul, kod, sledz, linie, podp, wyj, warianty):
    _baza(id, "sledz", temat, poziom, tytul, kod, linie, podp, wyj, None, warianty, sledz=sledz)

# =====================================================================
# F-STRINGI
# =====================================================================
P("fstr-01", "fstringi", 1, "Litera f robi różnicę", '''
lokal = {{l}}
kwota = {{k}}
print(f"Lokal {lokal}: {kwota} zł")
print("Lokal {lokal}")
''', ["Numer lokalu.", "Kwota.", "[[fstring|f-string]]: litera f przed cudzysłowem — {nazwa} zamienia się na wartość zmiennej.",
      "Zwykły tekst BEZ litery f — nawiasy klamrowe zostają dosłownie."],
 ["Porównaj początek tekstu w linii 3 i 4.", "Bez f Python nie wstawia wartości — wypisze {lokal} dosłownie."],
 "Linia 3 to f-string, więc {lokal} i {kwota} zamieniają się na wartości: „Lokal {{l}}: {{k}} zł”. Linia 4 nie ma f, więc wypisuje dosłownie „Lokal {lokal}”.",
 "Bez litery f nawiasy klamrowe nie działają.",
 [{"l": "12", "k": "150"}, {"l": "7", "k": "80.5"}, {"l": "21", "k": "1200"}])

P("fstr-02", "fstringi", 2, "Miejsca po przecinku", '''
kwota = {{k}}
print(f"{kwota:.2f} zł")
print(f"{kwota / 3:.1f}")
''', ["Kwota.", ":.2f oznacza: liczba z dokładnie 2 miejscami po kropce.", "Najpierw dzielenie przez 3, potem zaokrąglenie do 1 miejsca."],
 ["Co dopisze :.2f do liczby bez części ułamkowej?", "{{k}} / 3 = {{= k / 3}} — zaokrąglij do 1 miejsca."],
 "Linia 2: :.2f zawsze pokazuje 2 miejsca po kropce → „{{= '%.2f' % k}} zł”. Linia 3: {{k}} / 3 = {{= k / 3}}, a :.1f zaokrągla do jednego miejsca → {{= '%.1f' % (k / 3)}}.",
 ":.2f dopisuje zera i zaokrągla — wynik to tekst do wyświetlenia, nie nowa liczba.",
 [{"k": "100"}, {"k": "45.5"}, {"k": "7"}])

B("blad-fstr-01", "fstringi", 1, "Wartości się nie wstawiają", "Wypisać: Najemca {{imie}}, saldo: {{s}}", '''
imie = "{{imie}}"
saldo = {{s}}
print("Najemca {imie}, saldo: {saldo}")
''', 3, 'print(f"Najemca {imie}, saldo: {saldo}")', "fstring",
 ["Imię najemcy.", "Saldo.", "Wypisuje tekst z nawiasami klamrowymi."],
 ["Uruchom — co pojawia się zamiast imienia?", "Czego brakuje przed cudzysłowem?"],
 "Bez litery f nawiasy klamrowe zostają dosłownie: „Najemca {imie}, saldo: {saldo}”. Poprawka: f przed cudzysłowem.",
 [{"imie": "Anna", "s": "-50"}, {"imie": "Jan", "s": "0"}, {"imie": "Ola", "s": "120"}])

B("blad-fstr-02", "fstringi", 2, "Nie ta kwota", "Wypisać kwotę BRUTTO z dwoma miejscami po przecinku.", '''
netto = {{n}}
brutto = netto * 1.23
print(f"Do zapłaty: {netto:.2f} zł")
''', 3, 'print(f"Do zapłaty: {brutto:.2f} zł")', "zmienna",
 ["Kwota netto.", "Liczy brutto.", "Wypisuje kwotę w f-stringu — sprawdź, którą zmienną."],
 ["Obliczenie w linii 2 jest dobre — sprawdź, co jest wypisywane.", "W nawiasach klamrowych jest nazwa zmiennej."],
 "Linia 2 liczy brutto ({{= '%.2f' % (n * 1.23)}}), ale f-string wypisuje netto ({{= '%.2f' % n}}). Poprawka: {brutto:.2f}.",
 [{"n": "100"}, {"n": "250"}, {"n": "80"}])

W("wyj-fstr-01", "fstringi", 1, "Przypomnienie", '''
imie = "{{imie}}"
lokal = {{l}}
dni = {{d}}
print(f"{imie}, czynsz za lokal {lokal}")
print(f"zapłać w ciągu {dni} dni.")
''', ["Imię najemcy.", "Numer lokalu.", "Liczba dni na zapłatę.", "f-string wstawia imię i numer lokalu.", "f-string wstawia liczbę dni."],
 ["Co to za komunikat — do kogo i w jakiej sprawie?", "Wartości w {…} biorą się ze zmiennych z linii 1–3."],
 "Buduje przypomnienie o czynszu dla najemcy: wstawia do tekstu imię, numer lokalu i termin. Wypisuje: „{{imie}}, czynsz za lokal {{l}}” i „zapłać w ciągu {{d}} dni.”",
 ["tworzy komunikat/przypomnienie o zapłacie czynszu", "wstawia do tekstu dane ze zmiennych (f-string)", "wypisuje komunikat w dwóch liniach"],
 [{"imie": "Anna", "l": "12", "d": "7"}, {"imie": "Jan", "l": "3", "d": "14"}, {"imie": "Ola", "l": "21", "d": "3"}])

S("sl-fstr-01", "fstringi", 2, "Sklejanie etykiety", '''
tekst = ""
for nr in [{{lista}}]:
    tekst = tekst + f"[{nr}]"
''', ["nr", "tekst"],
 ["Pusty tekst.", "nr przyjmuje kolejne numery.", "Dokleja do tekstu numer w nawiasach kwadratowych."],
 ["Tekst rośnie o jeden kawałek w każdym obrocie.", "Tekst wpisuj w cudzysłowach, np. '[1]'."],
 "Po każdym obrocie tekst dostaje kolejny kawałek. Na końcu: {{= repr(''.join('[' + str(x) + ']' for x in lista))}}.",
 [{"lista": "12, 14, 15"}, {"lista": "3, 7"}, {"lista": "1, 2, 3"}])

# =====================================================================
# LISTY SKŁADANE
# =====================================================================
P("skl-01", "skladane", 2, "Lista w jednej linii", '''
kwoty = [{{lista}}]
wyniki = [k * {{m}} for k in kwoty]
print(wyniki)
''', ["Lista kwot.", "[[skladana|Lista składana]]: dla każdego k z kwoty weź k × {{m}} i zbierz w nową listę.", "Wypisuje nową listę."],
 ["Czytaj od środka: „for k in kwoty” — a potem co się dzieje z każdym k?", "Każdy element razy {{m}}."],
 "Lista składana to skrócona pętla: każdą kwotę mnoży przez {{m}} i zbiera wyniki w nowej liście → {{= [k * m for k in lista]}}.", None,
 [{"lista": "10, 20, 30", "m": "2"}, {"lista": "5, 1", "m": "10"}, {"lista": "3, 4, 5, 6", "m": "3"}])

P("skl-02", "skladane", 3, "Lista z warunkiem", '''
odczyty = [{{lista}}]
dobre = [o for o in odczyty if o > 0]
print(len(dobre), dobre)
''', ["Lista odczytów — niektóre są zerowe albo ujemne (błędne).", "Bierze tylko te o, które są większe od zera.", "Wypisuje liczbę dobrych odczytów i samą listę."],
 ["„if o > 0” na końcu działa jak filtr.", "Zero NIE jest większe od zera."],
 "Do listy dobre trafiają tylko odczyty większe od zera: {{= [o for o in lista if o > 0]}}. Linia 3 wypisuje ich liczbę i listę.",
 "Warunek na końcu listy składanej filtruje elementy — 0 nie przechodzi przez > 0.",
 [{"lista": "120, 0, 135, -5"}, {"lista": "0, 0, 7"}, {"lista": "40, 41, -1, 42"}])

B("blad-skl-01", "skladane", 2, "Odwrotny filtr", "Wybrać salda z zaległością (poniżej zera).", '''
salda = [{{lista}}]
zalegle = [s for s in salda if s > 0]
print(zalegle)
''', 2, "zalegle = [s for s in salda if s < 0]", "warunek",
 ["Lista sald lokali.", "Wybiera salda spełniające warunek.", "Wypisuje wybrane salda."],
 ["Uruchom i porównaj z oczekiwanym — jakie salda zostały wybrane?", "Zaległość to saldo UJEMNE."],
 "Warunek s > 0 wybiera nadpłaty, a zaległości to salda poniżej zera. Poprawka: if s < 0 → {{= [s for s in lista if s < 0]}}.",
 [{"lista": "-50, 0, 30, -20"}, {"lista": "10, -5"}, {"lista": "-1, -2, 3"}])

B("blad-skl-02", "skladane", 3, "Brutto bez VAT", "Policzyć listę kwot brutto (netto × 1.23, zaokrąglone do 2 miejsc).", '''
netto = [{{lista}}]
brutto = [round(n, 2) for n in netto]
print(brutto)
''', 2, "brutto = [round(n * 1.23, 2) for n in netto]", "zmienna",
 ["Kwoty netto.", "Dla każdej kwoty bierze round(n, 2).", "Wypisuje listę."],
 ["Porównaj listę z wynikiem — czy kwoty się zmieniły?", "Gdzie jest mnożenie przez 1.23?"],
 "Lista składana zaokrągla kwoty, ale ich nie przelicza — brakuje × 1.23. Poprawnie: {{= [round(n * 1.23, 2) for n in lista]}}.",
 [{"lista": "100, 50"}, {"lista": "200, 10, 1"}, {"lista": "80, 40"}])

W("wyj-skl-01", "skladane", 2, "Adresy e-mail", '''
najemcy = [{{lista}}]
maile = [n.lower() + "@firma.pl" for n in najemcy]
print(maile)
''', ["Lista imion najemców.", "Dla każdego imienia: małe litery (lower) + domena.", "Wypisuje listę adresów."],
 ["Co robi .lower()?", "Każde imię daje jeden adres."],
 "Z listy imion tworzy listę adresów e-mail: imię małymi literami + „@firma.pl”. Wypisuje {{= [n.lower() + '@firma.pl' for n in lista]}}.",
 ["tworzy listę adresów e-mail na podstawie imion", "zamienia imiona na małe litery", "dokleja domenę do każdego imienia"],
 [{"lista": "\"Anna\", \"Jan\""}, {"lista": "\"Ola\", \"Ewa\", \"Piotr\""}, {"lista": "\"Marek\", \"Zofia\""}])

S("sl-skl-01", "skladane", 2, "Jeden krok", '''
kwoty = [{{lista}}]
duze = [k for k in kwoty if k > {{p}}]
ile = len(duze)
''', ["duze", "ile"],
 ["Lista kwot.", "Lista składana — cała powstaje w JEDNYM kroku.", "Liczba elementów listy duze."],
 ["Cała lista składana to jeden krok.", "Listę wpisz w nawiasach kwadratowych, np. [5, 8]."],
 "Lista składana od razu daje {{= [k for k in lista if k > p]}}, a len → {{= len([k for k in lista if k > p])}}.",
 [{"lista": "3, 8, 1, 9", "p": "5"}, {"lista": "10, 20, 30", "p": "15"}, {"lista": "7, 2, 6", "p": "1"}])

# =====================================================================
# KLASY
# =====================================================================
P("kl-01", "klasy", 2, "Obiekt z danymi", '''
class Lokal:
    def __init__(self, nr, saldo):
        self.nr = nr
        self.saldo = saldo

l = Lokal({{nr}}, {{s}})
print(l.nr, l.saldo)
''', ["[[klasa|Klasa]] to przepis na [[obiekt|obiekty]] — tu „Lokal”.", "[[init|__init__]] uruchamia się przy tworzeniu obiektu; [[self]] to tworzony obiekt.",
      "Zapisuje nr w obiekcie jako [[atrybut]].", "Zapisuje saldo w obiekcie.", "Pusta linia.", "Tworzy obiekt: nr = {{nr}}, saldo = {{s}}.", "Wypisuje oba atrybuty."],
 ["Lokal(…) wywołuje __init__ z podanymi wartościami.", "l.nr to atrybut nr obiektu l."],
 "Linia 6 tworzy obiekt Lokal — __init__ zapisuje w nim nr = {{nr}} i saldo = {{s}}. Linia 7 wypisuje „{{nr}} {{s}}”.", None,
 [{"nr": "12", "s": "-50"}, {"nr": "3", "s": "40"}, {"nr": "21", "s": "0"}])

P("kl-02", "klasy", 3, "Licznik pamięta stan", '''
class Licznik:
    def __init__(self, stan):
        self.stan = stan

    def odczyt(self, nowy):
        zuzycie = nowy - self.stan
        self.stan = nowy
        return zuzycie

w = Licznik({{a}})
print(w.odczyt({{b}}))
print(w.odczyt({{c}}))
''', ["Klasa Licznik.", "__init__ z początkowym stanem licznika.", "Zapisuje stan w obiekcie.", "Pusta linia.",
      "[[metoda|Metoda]] odczyt — funkcja należąca do obiektu.", "Zużycie = nowy odczyt − zapamiętany stan.", "Zapamiętuje nowy stan (to ważne!).", "Zwraca zużycie.",
      "Pusta linia.", "Tworzy licznik ze stanem {{a}}.", "Pierwszy odczyt: {{b}}.", "Drugi odczyt: {{c}} — liczy od stanu zapamiętanego w linii 7."],
 ["Po pierwszym odczycie self.stan = {{b}}.", "Drugi wynik to {{c}} − {{b}}, nie {{c}} − {{a}}."],
 "Pierwszy odczyt: {{b}} − {{a}} = {{= b - a}}, a obiekt zapamiętuje stan {{b}}. Drugi: {{c}} − {{b}} = {{= c - b}}.",
 "Obiekt pamięta swoje atrybuty między wywołaniami metod.",
 [{"a": "100", "b": "110", "c": "125"}, {"a": "50", "b": "58", "c": "70"}, {"a": "0", "b": "40", "c": "41"}])

B("blad-kl-01", "klasy", 2, "Zgubiony atrybut", "Wypisać imię najemcy z obiektu.", '''
class Najemca:
    def __init__(self, imie):
        imie = imie

n = Najemca("{{imie}}")
print(n.imie)
''', 3, "        self.imie = imie", "obiekt",
 ["Klasa Najemca.", "__init__ dostaje imię.", "Przypisuje imie do zmiennej imie.", "Pusta linia.", "Tworzy obiekt.", "Wypisuje atrybut imie obiektu."],
 ["Uruchom — jaki błąd? Czego obiekt nie ma?", "Atrybuty zapisuje się przez self.nazwa."],
 "Linia 3 zapisuje imię do zwykłej zmiennej lokalnej, która znika po __init__. Obiekt nie ma atrybutu imie → AttributeError. Poprawka: self.imie = imie.",
 [{"imie": "Anna"}, {"imie": "Jan"}, {"imie": "Ola"}])

B("blad-kl-02", "klasy", 3, "Wpłaty znikają", "Saldo konta ma rosnąć o każdą wpłatę.", '''
class Konto:
    def __init__(self):
        self.saldo = 0

    def wplata(self, kwota):
        saldo = self.saldo + kwota

k = Konto()
k.wplata({{a}})
k.wplata({{b}})
print(k.saldo)
''', 6, "        self.saldo = self.saldo + kwota", "obiekt",
 ["Klasa Konto.", "__init__ bez argumentów.", "Saldo startuje od 0.", "Pusta linia.", "Metoda wpłaty.", "Liczy nowe saldo i zapisuje w zmiennej saldo.",
  "Pusta linia.", "Tworzy konto.", "Wpłata {{a}}.", "Wpłata {{b}}.", "Wypisuje saldo konta."],
 ["Uruchom — dlaczego saldo dalej jest 0?", "Zmienna saldo ≠ atrybut self.saldo."],
 "Metoda liczy nowe saldo, ale zapisuje je w zmiennej lokalnej, nie w obiekcie. self.saldo zostaje 0. Poprawka: self.saldo = self.saldo + kwota → {{= a + b}}.",
 [{"a": "100", "b": "50"}, {"a": "20", "b": "30"}, {"a": "7", "b": "8"}])

W("wyj-kl-01", "klasy", 2, "Faktura", '''
class Faktura:
    def __init__(self, netto, vat):
        self.netto = netto
        self.vat = vat

    def brutto(self):
        kwota = self.netto * (1 + self.vat)
        return round(kwota, 2)

f = Faktura({{n}}, {{v}})
print(f.brutto())
''', ["Klasa Faktura.", "__init__ z kwotą netto i stawką VAT.", "Zapisuje netto.", "Zapisuje VAT.", "Pusta linia.",
      "Metoda brutto.", "Liczy netto powiększone o VAT (atrybuty obiektu).", "Zwraca kwotę zaokrągloną do 2 miejsc.", "Pusta linia.", "Tworzy fakturę.", "Wypisuje kwotę brutto."],
 ["Co przechowuje obiekt, a co liczy metoda?", "brutto() korzysta z zapisanych atrybutów."],
 "Definiuje klasę Faktura, która przechowuje netto i stawkę VAT, a metoda brutto() liczy kwotę z podatkiem. Tworzy fakturę {{n}} zł z VAT {{= round(v * 100)}}% i wypisuje brutto ({{= round(n * (1 + v), 2)}}).",
 ["definiuje klasę/obiekt faktury z kwotą netto i stawką VAT", "metoda liczy kwotę brutto", "tworzy fakturę i wypisuje kwotę brutto"],
 [{"n": "100", "v": "0.23"}, {"n": "50", "v": "0.08"}, {"n": "1000", "v": "0.23"}])

# =====================================================================
# JSON
# =====================================================================
P("js-01", "json", 2, "Tekst na słownik", '''
import json
tekst = '{"lokal": {{l}}, "saldo": {{s}}}'
dane = json.loads(tekst)
print(dane["saldo"] + 10)
print(type(dane))
''', ["[[import]] dołącza [[modul|moduł]] json.", "To TEKST w formacie JSON (w apostrofach).", "[[loads]] zamienia tekst JSON na słownik Pythona.",
      "Liczba z słownika + 10.", "Typ wyniku loads."],
 ["Po json.loads mamy zwykły słownik.", "dane[\"saldo\"] to liczba, więc można dodawać."],
 "json.loads zamienia tekst na słownik, więc dane[\"saldo\"] to liczba {{s}} → {{= s + 10}}. Linia 5 wypisuje <class 'dict'>.", None,
 [{"l": "12", "s": "-50"}, {"l": "3", "s": "40"}, {"l": "21", "s": "0"}])

P("js-02", "json", 3, "True czy true?", '''
import json
dane = {"lokal": {{l}}, "ok": {{ok}}}
print(json.dumps(dane))
''', ["Moduł json.", "Słownik Pythona (True/False z wielkiej litery).", "[[dumps]] zamienia słownik na tekst JSON."],
 ["W JSON wartości logiczne pisze się małymi literami.", "dumps używa cudzysłowów \"…\"."],
 "json.dumps zamienia słownik na tekst w formacie JSON. Python-owe {{ok}} w JSON to {{= 'true' if ok else 'false'}} — wynik: {\"lokal\": {{l}}, \"ok\": {{= 'true' if ok else 'false'}}}.",
 "True/False w Pythonie → true/false w JSON.",
 [{"l": "12", "ok": "True"}, {"l": "3", "ok": "False"}, {"l": "21", "ok": "True"}])

B("blad-js-01", "json", 2, "Tekst to nie słownik", "Wypisać kurs z tekstu JSON.", '''
import json
tekst = '{"kurs": {{k}}}'
print(tekst["kurs"])
''', 3, 'print(json.loads(tekst)["kurs"])', "typ",
 ["Moduł json.", "Tekst w formacie JSON.", "Pobiera [\"kurs\"] z tekstu."],
 ["Uruchom — jaki błąd? Czym jest zmienna tekst?", "Tekst trzeba najpierw zamienić na słownik."],
 "tekst to zwykły napis, a nie słownik — nie da się z niego wziąć [\"kurs\"] → TypeError. Najpierw json.loads(tekst), potem [\"kurs\"] → {{k}}.",
 [{"k": "4.31"}, {"k": "3.98"}, {"k": "5.12"}])

B("blad-js-02", "json", 3, "Lista, nie słownik", "Wypisać numer PIERWSZEGO lokalu z odpowiedzi.", '''
import json
tekst = '[{"nr": {{a}}}, {"nr": {{b}}}]'
dane = json.loads(tekst)
print(dane["nr"])
''', 4, 'print(dane[0]["nr"])', "zakres",
 ["Moduł json.", "JSON z LISTĄ dwóch obiektów (nawiasy kwadratowe).", "Zamienia tekst na listę słowników.", "Pobiera [\"nr\"] z całej listy."],
 ["Uruchom — jaki błąd? Czym jest dane: listą czy słownikiem?", "Najpierw wybierz element listy indeksem."],
 "JSON zaczyna się od [ — to lista. Lista nie ma klucza \"nr\" → TypeError. Najpierw dane[0] (pierwszy lokal), potem [\"nr\"] → {{a}}.",
 [{"a": "12", "b": "14"}, {"a": "3", "b": "4"}, {"a": "21", "b": "22"}])

W("wyj-js-01", "json", 2, "Suma z JSON", '''
import json
tekst = '{"odczyty": [{{a}}, {{b}}, {{c}}]}'
dane = json.loads(tekst)
suma = sum(dane["odczyty"])
print(json.dumps({"suma": suma}))
''', ["Moduł json.", "Tekst JSON z listą odczytów.", "Zamienia tekst na słownik.", "sum() dodaje wszystkie liczby z listy.", "Zamienia wynik z powrotem na tekst JSON i wypisuje."],
 ["Prześledź: tekst → słownik → liczba → tekst.", "sum([…]) to suma elementów listy."],
 "Odczytuje dane w formacie JSON, sumuje listę odczytów i wypisuje wynik znowu jako JSON: {\"suma\": {{= a + b + c}}}.",
 ["zamienia tekst JSON na dane Pythona (json.loads)", "sumuje listę odczytów", "zwraca/wypisuje wynik jako JSON (json.dumps)"],
 [{"a": "10", "b": "20", "c": "30"}, {"a": "5", "b": "5", "c": "1"}, {"a": "100", "b": "0", "c": "25"}])

S("sl-js-01", "json", 2, "Słownik z JSON", '''
import json
dane = json.loads('{"woda": {{w}}}')
dane["gaz"] = {{g}}
tekst = json.dumps(dane)
''', ["dane", "tekst"],
 ["Moduł json.", "Tekst JSON → słownik.", "Dodaje klucz gaz.", "Słownik → tekst JSON."],
 ["dane to słownik: {'woda': …}.", "tekst to napis — wpisz go z cudzysłowami JSON w środku."],
 "dane: {{= {'woda': w} }}, potem {{= {'woda': w, 'gaz': g} }}; tekst to napis {\"woda\": {{w}}, \"gaz\": {{g}}}.",
 [{"w": "100", "g": "40"}, {"w": "7", "g": "3"}, {"w": "50", "g": "50"}])

# =====================================================================
# DATY
# =====================================================================
P("dt-01", "daty", 2, "Termin płatności", '''
from datetime import date, timedelta
odczyt = date({{r}}, {{m}}, {{d}})
termin = odczyt + timedelta(days={{n}})
print(termin)
''', ["Z modułu [[datetime]] bierzemy date i [[timedelta]].", "Data: rok, miesiąc, dzień.", "Dodaje {{n}} dni.", "Wypisuje datę w formacie RRRR-MM-DD."],
 ["timedelta(days=…) to „ileś dni”.", "Python sam przechodzi przez koniec miesiąca i roku."],
 "{{= date(r, m, d)}} + {{n}} dni = {{= date(r, m, d) + timedelta(days=n)}}. Daty wypisują się jako RRRR-MM-DD.",
 "Dodawanie dni przechodzi przez koniec miesiąca — nie trzeba liczyć ręcznie.",
 [{"r": "2026", "m": "1", "d": "25", "n": "10"}, {"r": "2026", "m": "12", "d": "20", "n": "14"}, {"r": "2026", "m": "2", "d": "20", "n": "10"}])

P("dt-02", "daty", 3, "Ile dni?", '''
from datetime import date
start = date({{r1}}, {{m1}}, {{d1}})
koniec = date({{r2}}, {{m2}}, {{d2}})
dni = (koniec - start).days
print(dni)
print(koniec > start)
''', ["Moduł datetime — tylko date.", "Data początkowa.", "Data końcowa.", "Różnica dat → .days to liczba dni.", "Wypisuje liczbę dni.", "Daty można porównywać."],
 ["Ile dni ma luty w tym roku?", "Odejmowanie dat daje odstęp, a .days zamienia go na liczbę."],
 "Od {{= date(r1, m1, d1)}} do {{= date(r2, m2, d2)}} jest {{= (date(r2, m2, d2) - date(r1, m1, d1)).days}} dni. Późniejsza data jest „większa”, więc koniec > start → {{= date(r2, m2, d2) > date(r1, m1, d1)}}.",
 None,
 [{"r1": "2026", "m1": "1", "d1": "31", "r2": "2026", "m2": "3", "d2": "1"},
  {"r1": "2028", "m1": "2", "d1": "1", "r2": "2028", "m2": "3", "d2": "1"},
  {"r1": "2026", "m1": "12", "d1": "1", "r2": "2027", "m2": "1", "d2": "1"}])

B("blad-dt-01", "daty", 2, "Za dużo w wyniku", "Wypisać SAMĄ liczbę dni do terminu.", '''
from datetime import date
dzis = date({{r}}, {{m}}, {{d}})
termin = date({{r}}, {{m}}, {{d2}})
print(termin - dzis)
''', 4, "print((termin - dzis).days)", "typ",
 ["Moduł datetime.", "Dzisiejsza data.", "Termin.", "Wypisuje różnicę dat."],
 ["Uruchom — co jeszcze jest w wyniku poza liczbą?", "Różnica dat to timedelta; liczba dni to .days."],
 "termin − dzis to timedelta, który wypisuje się jako „{{= date(r, m, d2) - date(r, m, d)}}”. Samą liczbę daje .days → {{= (date(r, m, d2) - date(r, m, d)).days}}.",
 [{"r": "2026", "m": "3", "d": "1", "d2": "15"}, {"r": "2026", "m": "6", "d": "10", "d2": "30"}, {"r": "2027", "m": "1", "d": "2", "d2": "9"}])

B("blad-dt-02", "daty", 3, "Pomieszana data", "Utworzyć datę {{d}}.{{m}}.{{r}} i wypisać ją.", '''
from datetime import date
termin = date({{d}}, {{m}}, {{r}})
print(termin)
''', 2, "termin = date({{r}}, {{m}}, {{d}})", "argumenty",
 ["Moduł datetime.", "Tworzy datę z trzech liczb.", "Wypisuje datę."],
 ["Uruchom — jaki błąd? W jakiej kolejności date() przyjmuje wartości?", "date(rok, miesiąc, dzień)."],
 "date przyjmuje kolejno rok, miesiąc, dzień. Zapis polski (dzień, miesiąc, rok) daje rok {{d}} i dzień {{r}} → ValueError. Poprawnie: date({{r}}, {{m}}, {{d}}).",
 [{"r": "2026", "m": "3", "d": "15"}, {"r": "2027", "m": "11", "d": "30"}, {"r": "2026", "m": "1", "d": "31"}])

W("wyj-dt-01", "daty", 2, "Po terminie?", '''
from datetime import date
termin = date({{r}}, {{m}}, {{d}})
dzis = date({{r}}, {{m2}}, {{d2}})
if dzis > termin:
    dni = (dzis - termin).days
    print("Po terminie o", dni, "dni")
else:
    print("W terminie")
''', ["Moduł datetime.", "Termin płatności.", "Dzisiejsza data.", "Czy dziś jest później niż termin?", "Liczba dni spóźnienia.", "Wypisuje, o ile dni spóźniona jest płatność.", "W przeciwnym razie…", "…„W terminie”."],
 ["Porównanie dat: późniejsza jest większa.", "(dzis − termin).days to liczba dni spóźnienia."],
 "Sprawdza, czy termin płatności minął: jeśli tak, liczy dni opóźnienia, inaczej wypisuje „W terminie”. Tu: {{= 'Po terminie o ' + str((date(r, m2, d2) - date(r, m, d)).days) + ' dni' if date(r, m2, d2) > date(r, m, d) else 'W terminie'}}.",
 ["porównuje dzisiejszą datę z terminem płatności", "jeśli termin minął — liczy, o ile dni", "w przeciwnym razie wypisuje „W terminie”"],
 [{"r": "2026", "m": "3", "d": "10", "m2": "3", "d2": "17"}, {"r": "2026", "m": "5", "d": "31", "m2": "5", "d2": "20"}, {"r": "2026", "m": "1", "d": "31", "m2": "2", "d2": "3"}])

S("sl-dt-01", "daty", 2, "Dni i tygodnie", '''
from datetime import date
start = date({{r}}, {{m1}}, {{d1}})
koniec = date({{r}}, {{m2}}, {{d2}})
dni = (koniec - start).days
tygodnie = dni // 7
''', ["dni", "tygodnie"],
 ["Moduł datetime.", "Data początkowa.", "Data końcowa.", "Liczba dni między datami.", "Pełne tygodnie."],
 ["Policz dni w kalendarzu albo odejmij dni miesięcy.", "// to dzielenie całkowite."],
 "dni = {{= (date(r, m2, d2) - date(r, m1, d1)).days}}, tygodnie = {{= (date(r, m2, d2) - date(r, m1, d1)).days // 7}}.",
 [{"r": "2026", "m1": "3", "d1": "1", "m2": "3", "d2": "20"}, {"r": "2026", "m1": "1", "d1": "25", "m2": "2", "d2": "10"}, {"r": "2026", "m1": "6", "d1": "1", "m2": "7", "d2": "1"}])

# =====================================================================
# CSV
# =====================================================================
P("csv-01", "csv", 2, "Wiersze z CSV", r'''
import csv, io
plik = io.StringIO("lokal;kwota\n{{a}};{{x}}\n{{b}};{{y}}")
for w in csv.DictReader(plik, delimiter=";"):
    print(w["lokal"], w["kwota"])
''', ["Moduły [[csv]] i io.", "Udajemy plik CSV (w prawdziwym kodzie: open(\"plik.csv\")). \\n to nowa linia, ; rozdziela kolumny.",
      "DictReader czyta kolejne wiersze jako słowniki; nagłówek (pierwsza linia) to klucze.", "Wypisuje lokal i kwotę z wiersza."],
 ["Pierwsza linia to nagłówek — nie jest wypisywana.", "Każdy wiersz to słownik {\"lokal\": …, \"kwota\": …}."],
 "Nagłówek „lokal;kwota” daje klucze, a dwa kolejne wiersze są wypisywane: „{{a}} {{x}}” i „{{b}} {{y}}”.", None,
 [{"a": "A", "x": "120", "b": "B", "y": "80"}, {"a": "12", "x": "45.5", "b": "14", "y": "0"}, {"a": "X", "x": "7", "b": "Y", "y": "9"}])

P("csv-02", "csv", 3, "Liczby czy teksty?", r'''
import csv, io
plik = io.StringIO("kwota\n{{a}}\n{{b}}")
kwoty = [w["kwota"] for w in csv.DictReader(plik)]
print(kwoty)
print(kwoty[0] + kwoty[1])
''', ["Moduły csv i io.", "Plik z jedną kolumną kwota.", "Lista składana: kwota z każdego wiersza.", "Wypisuje listę.", "Dodaje dwa pierwsze elementy."],
 ["CSV zawsze daje TEKSTY.", "Tekst + tekst to sklejanie."],
 "csv czyta wszystko jako tekst, więc lista to {{= [str(a), str(b)]}}, a + skleja: „{{a}}{{b}}”. Żeby dodać, trzeba int() albo float().",
 "Wartości z CSV to zawsze tekst.",
 [{"a": "120", "b": "80"}, {"a": "5", "b": "7"}, {"a": "10", "b": "10"}])

B("blad-csv-01", "csv", 2, "Zły separator", "Wypisać kwotę z każdego wiersza (plik ze średnikami).", r'''
import csv, io
plik = io.StringIO("lokal;kwota\n{{a}};{{x}}")
for w in csv.DictReader(plik):
    print(w["kwota"])
''', 3, 'for w in csv.DictReader(plik, delimiter=";"):', "argumenty",
 ["Moduły csv i io.", "Plik CSV ze średnikiem jako separatorem.", "Czyta wiersze — bez podania separatora.", "Wypisuje kwotę."],
 ["Uruchom — jaki błąd? Jakie klucze ma wiersz?", "Domyślnie csv rozdziela przecinkiem."],
 "Bez delimiter=\";\" csv szuka przecinków, więc cały nagłówek „lokal;kwota” to JEDNA kolumna. Klucza \"kwota\" nie ma → KeyError. Poprawka: delimiter=\";\".",
 [{"a": "A", "x": "120"}, {"a": "12", "x": "45"}, {"a": "B", "x": "7"}])

B("blad-csv-02", "csv", 2, "Wielka litera w nagłówku", "Zsumować kolumnę Kwota.", r'''
import csv, io
plik = io.StringIO("Kwota\n{{a}}\n{{b}}")
suma = 0
for w in csv.DictReader(plik):
    suma = suma + int(w["kwota"])
print(suma)
''', 5, '    suma = suma + int(w["Kwota"])', "klucz",
 ["Moduły csv i io.", "Plik z kolumną „Kwota” (wielka litera).", "Suma od 0.", "Pętla po wierszach.", "Dodaje kwotę z klucza \"kwota\".", "Wypisuje sumę."],
 ["Uruchom — jaki błąd? Porównaj nagłówek z kluczem.", "Klucze rozróżniają wielkość liter."],
 "Nagłówek to „Kwota”, a kod szuka \"kwota\" → KeyError. Poprawka: w[\"Kwota\"] → suma {{= a + b}}.",
 [{"a": "120", "b": "80"}, {"a": "5", "b": "7"}, {"a": "40", "b": "60"}])

W("wyj-csv-01", "csv", 2, "Suma zużycia", r'''
import csv, io
plik = io.StringIO("lokal;zuzycie\n{{a}};{{x}}\n{{b}};{{y}}")
suma = 0
for w in csv.DictReader(plik, delimiter=";"):
    suma = suma + float(w["zuzycie"])
print(f"Razem: {suma}")
''', ["Moduły csv i io.", "Dane CSV: lokal i zużycie (średnik).", "Suma od 0.", "Pętla po wierszach.", "Dodaje zużycie zamienione z tekstu na liczbę.", "Wypisuje sumę."],
 ["Co jest w kolumnie zuzycie i po co float()?", "Wynik to suma całej kolumny."],
 "Czyta dane CSV (separator średnik), zamienia zużycie z tekstu na liczbę i sumuje całą kolumnę. Wypisuje „Razem: {{= float(x) + float(y)}}”.",
 ["czyta dane w formacie CSV (wiersz po wierszu)", "zamienia tekst na liczby i sumuje kolumnę zużycia", "wypisuje łączne zużycie"],
 [{"a": "A", "x": "12.5", "b": "B", "y": "7.5"}, {"a": "12", "x": "100", "b": "14", "y": "50"}, {"a": "X", "x": "3", "b": "Y", "y": "4"}])

S("sl-csv-01", "csv", 3, "Wiersz po wierszu", r'''
import csv, io
plik = io.StringIO("kwota\n{{a}}\n{{b}}")
suma = 0
for w in csv.DictReader(plik):
    suma = suma + int(w["kwota"])
''', ["w", "suma"],
 ["Moduły csv i io.", "Plik z kolumną kwota.", "Suma od 0.", "w to kolejny wiersz — słownik.", "Dodaje kwotę zamienioną na liczbę."],
 ["w wygląda tak: {'kwota': '120'} — wartość to tekst!", "suma rośnie o liczbę z wiersza."],
 "w przyjmuje kolejno {{= {'kwota': str(a)} }} i {{= {'kwota': str(b)} }}; suma: {{a}}, potem {{= a + b}}.",
 [{"a": "120", "b": "80"}, {"a": "5", "b": "7"}, {"a": "40", "b": "60"}])

# =====================================================================
# API (requests — symulowane)
# =====================================================================
P("api-01", "api", 2, "Kurs z API", '''
import requests
odp = requests.get("https://api.test/kurs/{{w}}")
print(odp.status_code)
dane = odp.json()
print(dane["kurs"])
''', ["[[requests]] — biblioteka do zapytań HTTP (tu: symulowana, bez internetu).", "Zapytanie GET pod adres API — wynik to obiekt odpowiedzi.",
      "[[status|status_code]]: 200 = OK.", ".json() zamienia treść odpowiedzi na słownik.", "Pobiera kurs ze słownika."],
 ["200 oznacza sukces.", "Po .json() mamy zwykły słownik."],
 "Serwer odpowiada kodem 200 (OK), a .json() daje słownik z kursem {{w}}: {{= {'EUR': 4.31, 'USD': 3.98, 'CHF': 4.52, 'GBP': 5.12}[w]}}.", None,
 [{"w": "EUR"}, {"w": "USD"}, {"w": "CHF"}])

P("api-02", "api", 3, "Najemca albo błąd", '''
import requests
odp = requests.get("https://api.test/najemcy/{{nr}}")
if odp.status_code == 200:
    print(odp.json()["imie"])
else:
    print("Błąd", odp.status_code)
''', ["Biblioteka requests (symulowana).", "Pobiera dane najemcy o numerze {{nr}}.", "Sprawdza, czy odpowiedź to 200 (OK).", "Wypisuje imię.", "W przeciwnym razie…", "…wypisuje kod błędu."],
 ["Najemcy w API: 12, 14, 21. Inny numer → 404 (nie znaleziono).", "404 ≠ 200 → gałąź else."],
 "{{= 'Najemca ' + str(nr) + ' istnieje → kod 200 i wypisuje się imię: ' + {12: 'Anna', 14: 'Jan', 21: 'Ola'}[nr] + '.' if nr in (12, 14, 21) else 'Najemcy ' + str(nr) + ' nie ma → serwer zwraca 404 i wykonuje się else: „Błąd 404”.'}}",
 "Zawsze sprawdzaj status_code — 404 i 500 to też odpowiedzi.",
 [{"nr": "12"}, {"nr": "99"}, {"nr": "14"}])

B("blad-api-01", "api", 2, "Odpowiedź to nie słownik", "Wypisać kurs {{w}} z API.", '''
import requests
odp = requests.get("https://api.test/kurs/{{w}}")
dane = odp
print(dane["kurs"])
''', 3, "dane = odp.json()", "obiekt",
 ["Biblioteka requests (symulowana).", "Zapytanie do API.", "Przypisuje obiekt odpowiedzi do dane.", "Pobiera [\"kurs\"]."],
 ["Uruchom — jaki błąd? Czym jest odp?", "Treść odpowiedzi wyciąga się metodą .json()."],
 "odp to obiekt odpowiedzi (kod, nagłówki, treść), a nie słownik → TypeError. Słownik daje odp.json().",
 [{"w": "EUR"}, {"w": "GBP"}, {"w": "USD"}])

B("blad-api-02", "api", 3, "Kod jako tekst", "Wypisać imię najemcy {{nr}}, gdy zapytanie się uda.", '''
import requests
odp = requests.get("https://api.test/najemcy/{{nr}}")
if odp.status_code == "200":
    print(odp.json()["imie"])
else:
    print("Błąd", odp.status_code)
''', 3, "if odp.status_code == 200:", "typ",
 ["Biblioteka requests (symulowana).", "Zapytanie o najemcę.", "Porównuje kod odpowiedzi z \"200\".", "Wypisuje imię.", "W przeciwnym razie…", "…wypisuje błąd."],
 ["Uruchom — kod to 200, a mimo to „Błąd”. Dlaczego?", "status_code to liczba, \"200\" to tekst."],
 "status_code to liczba 200, a porównanie jest z tekstem \"200\" — zawsze fałsz. Poprawka: == 200.",
 [{"nr": "12"}, {"nr": "14"}, {"nr": "21"}])

W("wyj-api-01", "api", 3, "Wezwania do zapłaty", '''
import requests
odp = requests.get("https://api.test/lokale/{{b}}")
odp.raise_for_status()
for lokal in odp.json():
    if lokal["saldo"] < 0:
        print("Wezwanie dla lokalu", lokal["nr"])
''', ["Biblioteka requests (symulowana).", "Pobiera listę lokali z budynku {{b}}.", "raise_for_status() rzuca błąd, jeśli serwer odpowiedział błędem (4xx/5xx).",
      "Pętla po lokalach z odpowiedzi.", "Czy saldo ujemne?", "Wypisuje wezwanie."],
 ["Co się stanie, gdy API zwróci 500?", "Kto dostaje wezwanie?"],
 "Pobiera z API listę lokali, przerywa z błędem, jeśli zapytanie się nie udało, a dla lokali z ujemnym saldem wypisuje wezwanie do zapłaty.",
 ["pobiera listę lokali z API", "sprawdza, czy zapytanie się udało (raise_for_status)", "wypisuje wezwania dla lokali z ujemnym saldem"],
 [{"b": "1"}, {"b": "2"}, {"b": "3"}])

S("sl-api-01", "api", 2, "Przeliczenie waluty", '''
import requests
odp = requests.get("https://api.test/kurs/{{w}}")
kod = odp.status_code
kurs = odp.json()["kurs"]
kwota = round({{k}} * kurs, 2)
''', ["kod", "kurs", "kwota"],
 ["Biblioteka requests (symulowana).", "Zapytanie o kurs.", "Kod odpowiedzi.", "Kurs z odpowiedzi.", "Kwota w złotych."],
 ["Kursy w API: EUR 4.31, USD 3.98, CHF 4.52, GBP 5.12.", "round(…, 2) — dwa miejsca po kropce."],
 "kod = 200, kurs = {{= {'EUR': 4.31, 'USD': 3.98, 'CHF': 4.52, 'GBP': 5.12}[w]}}, kwota = {{= round(k * {'EUR': 4.31, 'USD': 3.98, 'CHF': 4.52, 'GBP': 5.12}[w], 2)}}.",
 [{"w": "EUR", "k": "100"}, {"w": "USD", "k": "50"}, {"w": "CHF", "k": "10"}])

# =====================================================================
# DŁUŻSZE SKRYPTY
# =====================================================================
SKRYPT_MEDIA_LINIE = [
 "Stawki za jednostkę: słownik (stała — wielkie litery to zwyczaj dla stałych).", "…stawka za wodę,", "…stawka za gaz.", "Koniec słownika.", "Pusta linia.",
 "Funkcja licząca koszt jednego lokalu ze słownika odczytów.", "Suma od 0.",
 ".items() daje pary (klucz, wartość): medium i zużycie.", "LINIA_9", "Zwraca sumę zaokrągloną do 2 miejsc.", "Pusta linia.",
 "Dane: lokal → odczyty mediów.", "…lokal A,", "…lokal B.", "Koniec danych.", "Pusta linia.", "Łączna kwota do zafakturowania.",
 "Pętla po lokalach (nr, odczyty).", "Koszt lokalu z funkcji.", "Dodaje do łącznej kwoty.", "Wypisuje koszt lokalu.", "Wypisuje sumę wszystkich lokali."]
SKRYPT_MEDIA = '''
STAWKI = {
    "woda": {{sw}},
    "gaz": {{sg}},
}

def koszt_lokalu(odczyty):
    suma = 0
    for medium, zuzycie in odczyty.items():
        LINIA_9
    return round(suma, 2)

lokale = {
    "A": {"woda": {{aw}}, "gaz": {{ag}}},
    "B": {"woda": {{bw}}, "gaz": {{bg}}},
}

razem = 0
for nr, odczyty in lokale.items():
    koszt = koszt_lokalu(odczyty)
    razem = razem + koszt
    print(f"Lokal {nr}: {koszt} zł")
print(f"Razem: {razem} zł")
'''
WAR_MEDIA = [{"sw": "12.5", "sg": "3.2", "aw": "4", "ag": "30", "bw": "2", "bg": "10"},
             {"sw": "10", "sg": "2", "aw": "6", "ag": "50", "bw": "1", "bg": "5"},
             {"sw": "15", "sg": "4", "aw": "2", "ag": "10", "bw": "3", "bg": "0"}]
KA = "{{= round(aw * sw + ag * sg, 2)}}"; KB = "{{= round(bw * sw + bg * sg, 2)}}"

B("blad-skr-01", "skrypty", 3, "Rozliczenie mediów", "Policzyć koszt mediów każdego lokalu (zużycie × stawka, suma mediów) i sumę wszystkich lokali.",
 SKRYPT_MEDIA.replace("LINIA_9", "suma = zuzycie * STAWKI[medium]"), 9, "        suma = suma + zuzycie * STAWKI[medium]", "zmienna",
 [l.replace("LINIA_9", "Zapisuje w suma koszt bieżącego medium.") for l in SKRYPT_MEDIA_LINIE],
 ["Uruchom i porównaj: koszt lokalu jest za mały — liczy tylko jedno medium. Które?", "W pętli suma powinna ROSNĄĆ, a nie być nadpisywana."],
 "Linia 9 nadpisuje sumę kosztem bieżącego medium zamiast go dodać, więc zostaje tylko ostatnie medium (gaz). Poprawka: suma = suma + … → lokal A: " + KA + " zł, lokal B: " + KB + " zł.",
 WAR_MEDIA)

W("wyj-skr-01", "skrypty", 3, "Rozliczenie mediów", SKRYPT_MEDIA.replace("LINIA_9", "suma = suma + zuzycie * STAWKI[medium]"),
 [l.replace("LINIA_9", "Dodaje koszt medium: zużycie × stawka.") for l in SKRYPT_MEDIA_LINIE],
 ["Zacznij od dołu: co robi pętla w liniach 18–21?", "Funkcja koszt_lokalu liczy jeden lokal, a pętla na dole — wszystkie."],
 "Rozliczenie mediów: dla każdego lokalu funkcja mnoży zużycie każdego medium przez stawkę i sumuje koszt; skrypt wypisuje koszt każdego lokalu (A: " + KA + " zł, B: " + KB + " zł) i łączną kwotę.",
 ["dla każdego lokalu liczy koszt mediów (zużycie × stawka)", "sumuje koszty mediów w funkcji koszt_lokalu", "wypisuje koszt każdego lokalu i sumę wszystkich"],
 WAR_MEDIA)

SKRYPT_PRZYP = '''
from datetime import date, timedelta

DZIS = date({{r}}, {{m}}, {{d}})

najemcy = [
    ("{{i1}}", date({{r}}, {{m}}, {{t1}}), {{k1}}),
    ("{{i2}}", date({{r}}, {{m}}, {{t2}}), {{k2}}),
]

def status(termin):
    if DZIS WARUNEK termin:
        return "po terminie"
    if termin - DZIS <= timedelta(days=3):
        return "przypomnij"
    return "ok"

for imie, termin, kwota in najemcy:
    s = status(termin)
    if s != "ok":
        print(f"{imie}: {s}, {kwota} zł")
'''
PRZYP_LINIE = ["Z datetime: date i timedelta.", "Pusta linia.", "Dzisiejsza data (stała).", "Pusta linia.", "Lista najemców…",
 "…najemca 1: imię, termin płatności, kwota (trójka wartości w nawiasach okrągłych),", "…najemca 2.", "Koniec listy.", "Pusta linia.", "Funkcja: status płatności dla terminu.",
 "WARUNEK_OPIS", "Zwraca „po terminie”.", "Czy do terminu zostały najwyżej 3 dni?", "Zwraca „przypomnij”.", "W pozostałych przypadkach „ok”.",
 "Pusta linia.", "Pętla po najemcach — od razu rozdziela imię, termin i kwotę.", "Status najemcy.", "Wypisujemy tylko tych, którzy nie mają „ok”.", "f-string: imię, status i kwota."]
def _war_przyp(w):
    return w
WAR_PRZYP = [{"r": "2026", "m": "3", "d": "10", "i1": "Anna", "t1": "5", "k1": "1200", "i2": "Jan", "t2": "12", "k2": "950"},
             {"r": "2026", "m": "6", "d": "20", "i1": "Ola", "t1": "22", "k1": "800", "i2": "Ewa", "t2": "15", "k2": "1100"},
             {"r": "2026", "m": "9", "d": "1", "i1": "Piotr", "t1": "3", "k1": "700", "i2": "Zofia", "t2": "28", "k2": "1000"}]
def _status(w, i):
    d = f"date(r, m, d)"; t = f"date(r, m, t{i})"
    return f"('po terminie' if {d} > {t} else 'przypomnij' if {t} - {d} <= timedelta(days=3) else 'ok')"
OPIS_PRZYP = ("{{i1}}: {{= " + _status(None, 1) + "}}, {{i2}}: {{= " + _status(None, 2) + "}}")

B("blad-skr-02", "skrypty", 3, "Przypomnienia o płatności", "Wypisać najemców po terminie (termin minął) oraz tych, którym zostały najwyżej 3 dni.",
 SKRYPT_PRZYP.replace("WARUNEK", "<"), 11, "    if DZIS > termin:", "warunek",
 [l.replace("WARUNEK_OPIS", "Sprawdza, czy dziś jest WCZEŚNIEJ niż termin.") for l in PRZYP_LINIE],
 ["Uruchom i porównaj z celem: kto dostaje „po terminie”?", "„Po terminie” = dziś jest PÓŹNIEJ niż termin."],
 "Warunek DZIS < termin jest prawdziwy, gdy termin jeszcze NIE minął — skrypt odwraca logikę. Poprawka: DZIS > termin. Prawidłowo: " + OPIS_PRZYP + ".",
 WAR_PRZYP)

W("wyj-skr-02", "skrypty", 3, "Przypomnienia o płatności", SKRYPT_PRZYP.replace("WARUNEK", ">"),
 [l.replace("WARUNEK_OPIS", "Sprawdza, czy termin już minął.") for l in PRZYP_LINIE],
 ["Funkcja status ma trzy możliwe wyniki — jakie?", "Kto jest wypisywany na końcu?"],
 "Skrypt sprawdza terminy płatności najemców: oznacza tych po terminie i tych, którym zostały najwyżej 3 dni (przypomnienie), i wypisuje tylko ich wraz z kwotą. Tu: " + OPIS_PRZYP + ".",
 ["dla każdego najemcy ustala status płatności na podstawie dat", "rozróżnia „po terminie” i „przypomnij” (do 3 dni)", "wypisuje tylko najemców wymagających działania, z kwotą"],
 WAR_PRZYP)

P("skr-03", "skrypty", 3, "Raport z API", '''
import requests

URL = "https://api.test/lokale/"

def pobierz(budynek):
    odp = requests.get(URL + str(budynek))
    if not odp.ok:
        return []
    return odp.json()

def zalegle(lokale):
    return [l for l in lokale if l["saldo"] < 0]

for b in [{{b1}}, {{b2}}]:
    lista = zalegle(pobierz(b))
    suma = sum(-l["saldo"] for l in lista)
    print(f"Bud. {b}: {suma} zł ({len(lista)})")
''', ["Biblioteka requests (symulowana).", "Pusta linia.", "Stały początek adresu API.", "Pusta linia.", "Funkcja pobierająca lokale budynku.",
      "Zapytanie do API: adres + numer budynku.", "odp.ok jest fałszywe przy błędzie (np. 404).", "Przy błędzie zwraca pustą listę.", "Zwraca listę lokali.", "Pusta linia.",
      "Funkcja wybierająca zaległości.", "Lista składana: lokale z ujemnym saldem.", "Pusta linia.", "Pętla po dwóch budynkach.",
      "Zaległe lokale budynku.", "Suma zaległości jako liczba dodatnia.", "Raport: budynek, suma zaległości i liczba zaległych lokali."],
 ["API zna budynki 1, 2 i 3 — inny numer daje 404, czyli pustą listę.", "Budynek 1: salda −50, 0, −20; budynek 2: 40, −15; budynek 3: −5, −80, 10."],
 "Dla każdego budynku skrypt pobiera lokale z API, wybiera te z ujemnym saldem i sumuje zaległości (nieznany budynek → pusta lista). Wynik: {{= '; '.join('Bud. ' + str(b) + ': ' + str({1: 70, 2: 15, 3: 85}.get(b, 0)) + ' zł (' + str({1: 2, 2: 1, 3: 2}.get(b, 0)) + ')' for b in (b1, b2))}}.", None,
 [{"b1": "1", "b2": "2"}, {"b1": "3", "b2": "7"}, {"b1": "2", "b2": "1"}])

json.dump(istniejace + E, open(PLIK, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
from collections import Counter
print(len(E), "nowych:", dict(Counter(e["typ"] for e in E)), "| razem", len(istniejace) + len(E))
