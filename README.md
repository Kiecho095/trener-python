# Trener Python — etap 1: „Przewidź wynik”

Aplikacja w przeglądarce do nauki czytania kodu Python. Python działa w przeglądarce (Pyodide),
postęp zapisuje się w telefonie/komputerze, po pierwszym wczytaniu działa offline.

## Pliki

| Plik | Rola |
|---|---|
| `index.html` | Wszystkie ekrany: tematy, ściągawka, ćwiczenie, koniec tematu, postęp |
| `styles.css` | Wygląd (telefon, jasny/ciemny motyw) |
| `app.js` | Przebieg ćwiczenia: podpowiedzi, objaśnienia linii, druga szansa, wynik |
| `runner.js` | Uruchamia kod w tle, przerywa po 5 s |
| `worker.js` | Ładuje Pythona (Pyodide) i wykonuje kod ćwiczenia |
| `compare.js` | Porównuje odpowiedź z wynikiem (spacje, puste linie, błędy) |
| `storage.js` | Zapis postępu + eksport/import do pliku |
| `data/exercises.json` | 24 ćwiczenia |
| `data/lessons.json` | Ściągawki do 8 tematów + słowniczek |
| `sw.js`, `manifest.webmanifest`, `icons/` | Działanie offline i ikona na ekranie iPhone'a |
| `tests/test_exercises.py` | Test treści ćwiczeń (na Macu) |
| `tests.html` | Testy w przeglądarce (porównywanie, limit czasu, zapis, wszystkie ćwiczenia) |

## Uruchomienie na Macu

```bash
cd ~/Claude/trener-python
python3 -m http.server 8765
```
Potem w przeglądarce: <http://localhost:8765>. Zatrzymanie serwera: `Ctrl+C`.
(Plik nie zadziała przez podwójne kliknięcie `index.html` — Python w tle wymaga serwera.)

## Testy

```bash
python3 tests/test_exercises.py      # treść ćwiczeń
```
Testy w przeglądarce: przy działającym serwerze otwórz <http://localhost:8765/tests.html>
i poczekaj ~30 s — na górze ma się pojawić „KONIEC: zaliczone 16, oblane 0”.

## Publikacja na GitHub Pages
Robimy razem w osobnym kroku (konto GitHub → repozytorium → włączenie Pages).
Adres będzie w formie `https://<twoj-login>.github.io/trener-python/`.

## Instalacja na iPhonie
1. Otwórz adres aplikacji w **Safari** (nie w Chrome).
2. Poczekaj, aż u góry pojawi się „Python gotowy”.
3. Przycisk **Udostępnij** (kwadrat ze strzałką) → **Do ekranu początkowego** → Dodaj.

## Lista kontrolna na telefonie
- [ ] Ekran tematów pokazuje 8 tematów, u góry po chwili „Python gotowy”.
- [ ] Wejście w „Start” pokazuje ściągawkę, przy drugim wejściu już nie.
- [ ] Dotknięcie linii kodu pokazuje jej opis pod kodem.
- [ ] Niebieskie podkreślone słowo otwiera słowniczek od dołu ekranu.
- [ ] Podpowiedź 1, potem 2 — po drugiej przycisk znika.
- [ ] Klawiatura nie poprawia słów i nie zaczyna od wielkiej litery w polu odpowiedzi.
- [ ] Zła odpowiedź → „Spróbuj raz jeszcze”; druga zła → tabela różnic + wyjaśnienie.
- [ ] Zaznaczenie „Kod rzuci błąd” pokazuje listę błędów.
- [ ] „Postęp” pokazuje wyniki; „Zapisz do pliku” zapisuje plik (Pliki / iCloud).
- [ ] Tryb samolotowy → aplikacja z ekranu początkowego nadal działa.

## 3 ćwiczenia do ręcznego sprawdzenia
- **if-03 „Kolejność elif”** — wynik `średnie`, mimo że 120 > 100.
- **listy-03 „Kopia czy ta sama lista?”** — wynik `[1, 2, 3, 4]`.
- **wyjatki-03 „Nie ten wyjątek”** — nic się nie wypisuje, sam `TypeError`.
