# Generatory treści

Ćwiczenia w `data/exercises.json` zostały wygenerowane tymi skryptami (szablony + warianty):

```bash
python3 narzedzia/tresc_etapy_1-5.py data/exercises.json   # tworzy plik od nowa (72 ćwiczenia)
python3 narzedzia/tresc_etap_6.py   data/exercises.json    # dopisuje etap 6 (46 ćwiczeń)
python3 narzedzia/tresc_poziomy.py data/exercises.json data/lessons.json  # poziomy: uzupełnienia (5 wariantów, zastępuje po id)
python3 narzedzia/warianty_dodatkowe.py data/exercises.json  # warianty 4–5 starszych ćwiczeń (po tresc_*)
python3 tests/odswiez_slady.py                              # wzorce dla testów w przeglądarce
python3 tests/test_exercises.py                             # sprawdzenie wszystkich wariantów
```

`sciagawki_poczatkowe.py` to pierwsza wersja `data/lessons.json` — późniejsze ściągawki (etapy 2–6)
były dopisywane bezpośrednio do pliku JSON, więc NIE uruchamiaj go na obecnym pliku.
