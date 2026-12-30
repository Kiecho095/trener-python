# Trener Python

Etap 1: „Przewidź wynik” · Etap 2: „Znajdź błąd” · Etap 3: „Wyjaśnij” · Etap 4: „Powtórki” · Etap 5: „Śledź zmienne” · warianty ćwiczeń · Etap 6: f-stringi, listy składane, klasy, JSON, daty, CSV, API, dłuższe skrypty

Aplikacja w przeglądarce do nauki czytania kodu Python. Python działa w przeglądarce (Pyodide),
postęp zapisuje się w telefonie/komputerze, po pierwszym wczytaniu działa offline.

## Pliki

| Plik | Rola |
|---|---|
| `index.html` | Wszystkie ekrany: tematy, ściągawka, ćwiczenie, koniec tematu, postęp |
| `styles.css` | Wygląd (telefon, jasny/ciemny motyw) |
| `app.js` | Tryby, przebieg ćwiczeń: podpowiedzi, objaśnienia linii, druga szansa, wynik |
| `runner.js` | Uruchamia kod w tle, przerywa po 5 s |
| `worker.js` | Ładuje Pythona (Pyodide) i wykonuje kod ćwiczenia |
| `compare.js` | Ocena odpowiedzi: porównanie wyniku (tryb 1), linia i rodzaj błędu (tryb 2) |
| `storage.js` | Zapis postępu + eksport/import do pliku |
| `powtorki.js` | Harmonogram powtórek (5 pudełek: 1, 3, 7, 14, 30 dni), daty w czasie lokalnym |
| `pisanie.js` | Zakładka „Plan” (tydzień 0 + 8 tygodni) i tryb „Napisz kod” |
| `py/ocena_kodu.py` | Sprawdza napisany kod: porównuje wyniki z wzorcem na kilku zestawach danych |
| `narzedzia/plan_i_pisanie.py` | Źródło planu i zadań → `data/plan.json`, `data/pisanie.json` |
| `ai.js` | Ocena wyjaśnień przez OpenRouter, tekst do darmowego czatu, ustawienia (klucz, model) |
| `data/exercises.json` | 165 ćwiczeń w 19 tematach (4 tryby), poziomy 1–3, każde w 5 wariantach (`warianty`) — razem 825 |
| `py/warianty.py` | Wstawia wartości wariantu do ćwiczenia: `{{nazwa}}` i `{{= wyrażenie}}` liczone przez Pythona |
| `py/sledzenie.py` | Śledzenie zmiennych linia po linii (`sys.settrace`) |
| `py/udawane_api.py` | Symulowana biblioteka `requests` (adresy `https://api.test/...`) — ćwiczenia z API bez internetu |
| `data/lessons.json` | Ściągawki tematów, „Jak szukać błędów”, „Jak śledzić”, rodzaje błędów, słowniczek (60 haseł) i porównanie typów |
| `narzedzia/slowniczek.py` | Źródło słowniczka i porównania typów — po zmianie: `python3 narzedzia/slowniczek.py` |
| `sw.js`, `manifest.webmanifest`, `icons/` | Działanie offline i ikona na ekranie iPhone'a |
| `tests/test_exercises.py` | Test treści ćwiczeń (na Macu) |
| `tests.html` | Testy w przeglądarce (porównywanie, limit czasu, zapis, wszystkie warianty, ślady = wzorzec) |
| `tests/slady_wzorcowe.json`, `tests/wyniki_wzorcowe.json` | Ślady i wyniki policzone na Macu — przeglądarka musi dać identyczne |

## Uruchomienie na Macu

```bash
cd ~/Claude/trener-python
python3 -m http.server 8765
```
Potem w przeglądarce: <http://localhost:8765>. Zatrzymanie serwera: `Ctrl+C`.
(Plik nie zadziała przez podwójne kliknięcie `index.html` — Python w tle wymaga serwera.)

## Testy

```bash
python3 tests/test_exercises.py      # treść ćwiczeń — każdy wariant (~30 s)
```
Po KAŻDEJ zmianie ćwiczeń odśwież wzorce: `python3 tests/odswiez_slady.py`.
Zadania „Napisz kod”: `python3 tests/test_pisanie.py` (wymaga numpy i pandas) oraz <http://localhost:8765/tests_pisanie.html>.
Testy w przeglądarce: przy działającym serwerze otwórz <http://localhost:8765/tests.html>
i poczekaj ~30 s — na górze ma się pojawić „KONIEC: zaliczone 42, oblane 0” (~1 min — sprawdza wszystkie 216 wariantów) (AI testowane na udawanym serwerze — bez kosztów).

Automatycznie, w Chrome bez okna (przy działającym serwerze): `node tests/przegladarka.mjs strona tests.html`,
`node tests/przegladarka.mjs strona tests_pisanie.html` i `node tests/przegladarka.mjs ekrany`. Można je puścić równocześnie.

## Publikacja na GitHub Pages
Adres: <https://kiecho095.github.io/trener-python/>. Po każdej zmianie:
```bash
cd ~/Claude/trener-python
git status                      # co się zmieniło
git add -A                      # dodaj wszystkie zmiany do commita
git commit -m "Opis zmiany"     # zapisz punkt w historii
git push                        # wyślij na GitHuba — strona odświeży się po ~1 min
```

## Klucz OpenRouter (do oceny w „Wyjaśnij”)
1. Załóż konto na <https://openrouter.ai>.
2. **Keys → Create key**, nazwa np. „Trener Python”, ustaw **limit** (np. 2 $).
3. W aplikacji: ⚙️ → wklej klucz → **Testuj połączenie** → Zapisz.
4. Darmowy model wystarczy na start; przy limitach doładuj konto i wybierz Claude Haiku 5.5 (ok. 0,1 gr za ocenę).

Klucz zostaje tylko w przeglądarce, na której go wpisałeś (telefon i Mac osobno).

## Instalacja na iPhonie
1. Otwórz adres aplikacji w **Safari** (nie w Chrome).
2. Poczekaj, aż u góry pojawi się zielona kropka 🟢.
3. Przycisk **Udostępnij** (kwadrat ze strzałką) → **Do ekranu początkowego** → Dodaj.

## Lista kontrolna na telefonie
- [ ] Ekran tematów pokazuje tematy, u góry po chwili zielona kropka 🟢 (stan Pythona).
- [ ] Wejście w „Start” pokazuje ściągawkę, przy drugim wejściu już nie.
- [ ] Dotknięcie linii kodu pokazuje jej opis pod kodem.
- [ ] Niebieskie podkreślone słowo otwiera słowniczek od dołu ekranu.
- [ ] Podpowiedź 1, potem 2 — po drugiej przycisk znika.
- [ ] Klawiatura nie poprawia słów i nie zaczyna od wielkiej litery w polu odpowiedzi.
- [ ] Zła odpowiedź → „Spróbuj raz jeszcze”; druga zła → tabela różnic + wyjaśnienie.
- [ ] Zaznaczenie „Kod rzuci błąd” pokazuje listę błędów.
- [ ] „Postęp” pokazuje wyniki; „Zapisz do pliku” zapisuje plik (Pliki / iCloud).
- [ ] Tryb samolotowy → aplikacja z ekranu początkowego nadal działa.

## Lista kontrolna — etap 2 („Znajdź błąd”)
- [ ] Na ekranie tematów są 2 przyciski trybów; „Znajdź błąd” pokazuje 9 tematów (z „Z życia”).
- [ ] Pierwsze wejście: najpierw „Jak szukać błędów”, potem ściągawka tematu (jeśli nowa).
- [ ] Widać cel i oczekiwany wynik (po chwili zamiast „liczę…”).
- [ ] „Uruchom kod” pokazuje, co kod naprawdę wypisuje; przycisk znika.
- [ ] Dotknięcie linii ją zaznacza (żółta ramka); „Co robi ta linia?” opisuje zaznaczoną.
- [ ] Wybór rodzaju błędu pokazuje pod listą przykład.
- [ ] Zła odpowiedź → wskazówka, czy linia albo rodzaj się zgadza.
- [ ] Wynik: linia przed (czerwona) i po poprawce (zielona) + oba wyniki obok siebie.
- [ ] Po zamknięciu i otwarciu aplikacji zostaje ostatnio wybrany tryb.
- [ ] Postęp z etapu 1 nadal jest widoczny w „Postęp”.

## Lista kontrolna — etap 3 („Wyjaśnij”)
- [ ] Trzy zakładki trybów mieszczą się w jednej linii; „Wyjaśnij” pokazuje 8 tematów.
- [ ] Bez klucza: brak przycisku „Oceń z AI”, jest informacja z linkiem do ⚙️.
- [ ] „Oceń sam” i „Kopiuj do czatu” przy pustym polu proszą o wyjaśnienie (nie zdradzają wzorca).
- [ ] „Kopiuj do czatu” → wklejenie w Claude/ChatGPT działa, potem zaznaczasz punkty.
- [ ] ⚙️ → klucz → „Testuj połączenie” pokazuje ✔ Działa.
- [ ] „Oceń z AI”: ocena, punkty ✔/✘, wskazówka; przy „Częściowo” można poprawić i ocenić ponownie.
- [ ] Na końcu widać wzorcowe wyjaśnienie z tytułem ćwiczenia.
- [ ] „Zapisz do pliku” w Postępie — plik NIE zawiera klucza.

## Lista kontrolna — etap 4 („Powtórki”)
- [ ] Po aktualizacji na ekranie głównym jest niebieski kafel „🔁 Powtórki na dziś: N” (ćwiczenia, które wcześniej poszły źle).
- [ ] Sesja miesza tryby; u góry „🔁 Powtórka · 1 z N · <tryb>”.
- [ ] Pod wynikiem: „wróci jutro” (źle) albo „następna powtórka: za 3 dni” (dobrze).
- [ ] Koniec sesji: „Poprawnie za pierwszym razem: x z y” + kiedy następne.
- [ ] Bez powtórek na dziś kafla nie ma, jest linijka „Następne powtórki: jutro (N)”.
- [ ] Dobra odpowiedź w zwykłym temacie → przycisk „⭐ Do powtórek”.
- [ ] Postęp → sekcja „Powtórki” z 5 pudełkami.
- [ ] Następnego dnia kafel pokazuje ćwiczenia zaplanowane „na jutro”.

## Lista kontrolna — etap 5 („Śledź zmienne” + warianty)
- [ ] Zakładki trybów w siatce 2×2; „📋 Śledź” pokazuje 8 tematów.
- [ ] Pierwsze wejście: ściągawka „Jak śledzić zmienne”.
- [ ] Strzałka ▶ przy bieżącej linii; tabela kroków; pole do wpisania wartości; klawiatura bez autokorekty.
- [ ] Zła wartość → „✘ Było: …”, krok idzie dalej; „Pokaż wartość” działa.
- [ ] Koniec: „Trafione kroki: x z n” + tabela z ✔/✘.
- [ ] To samo ćwiczenie (dowolny tryb) drugi raz → INNE wartości w kodzie; wyjaśnienie pasuje do nowych wartości.
- [ ] Powtórki pokazują kolejny wariant, nie ten sam.

## Lista kontrolna — etap 6 (nowe tematy)
- [ ] Nowe tematy na liście: f-stringi, Listy składane, Klasy i obiekty, JSON, Daty, CSV, API (requests), Dłuższe skrypty.
- [ ] API: kod z `requests.get(...)` działa bez internetu (tryb samolotowy) — to symulacja.
- [ ] Dłuższe skrypty (do ~22 linii) mieszczą się na szerokość ekranu (czcionka sama się zmniejsza).
- [ ] Błędy pokazują pełny komunikat, np. `KeyError: 'kwota' (linia 4)`.

## Lista kontrolna — słowniczek
- [ ] 📖 w pasku otwiera słowniczek; pasek mieści się w jednej linii (Postęp, 📖, ⚙️).
- [ ] Na górze karty porównania typów: int, float, str, bool, list, dict, None.
- [ ] Wyszukiwarka (np. „float”, „KeyError”) zawęża hasła i otwiera pierwsze trafienia.
- [ ] Hasło rozwija się po dotknięciu: opis + przykład + wynik.
- [ ] W ćwiczeniu: podkreślone pojęcie → panel z przykładem → „Cały słowniczek” → „← Wróć” wraca do ćwiczenia z zachowaną odpowiedzią.

## 3 ćwiczenia do ręcznego sprawdzenia
- **if-03 „Kolejność elif”** — wynik `średnie`, mimo że 120 > 100.
- **listy-03 „Kopia czy ta sama lista?”** — wynik `[1, 2, 3, 4]`.
- **wyjatki-03 „Nie ten wyjątek”** — nic się nie wypisuje, sam `TypeError`.
- **Z życia → „Zużycie między odczytami”** — z błędem `[10]`, po poprawce `[10, 15, 6]` (linia 5, złe wcięcie).
