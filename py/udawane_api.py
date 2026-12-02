"""Udawana biblioteka requests — do ćwiczeń bez internetu.

W ćwiczeniach kod wygląda jak prawdziwy:
    import requests
    odp = requests.get("https://api.test/kurs/EUR")
    print(odp.status_code, odp.json())
ale zamiast łączyć się z internetem, dostaje gotowe odpowiedzi z tabeli DANE poniżej.
Dzięki temu wynik jest zawsze ten sam i aplikacja działa offline.
W prawdziwym kodzie zamiast tego pliku jest biblioteka requests (pip install requests).
"""
import json as _json

# Adres → (kod HTTP, dane w odpowiedzi)
DANE = {
    "https://api.test/kurs/EUR": (200, {"waluta": "EUR", "kurs": 4.31}),
    "https://api.test/kurs/USD": (200, {"waluta": "USD", "kurs": 3.98}),
    "https://api.test/kurs/CHF": (200, {"waluta": "CHF", "kurs": 4.52}),
    "https://api.test/kurs/GBP": (200, {"waluta": "GBP", "kurs": 5.12}),
    "https://api.test/kurs/NOK": (200, {"waluta": "NOK", "kurs": 0.37}),
    "https://api.test/kurs/CZK": (200, {"waluta": "CZK", "kurs": 0.17}),
    "https://api.test/najemcy/12": (200, {"imie": "Anna", "lokal": 12, "saldo": -50}),
    "https://api.test/najemcy/14": (200, {"imie": "Jan", "lokal": 14, "saldo": 0}),
    "https://api.test/najemcy/21": (200, {"imie": "Ola", "lokal": 21, "saldo": -120}),
    "https://api.test/najemcy/7": (200, {"imie": "Ewa", "lokal": 7, "saldo": 35}),
    "https://api.test/najemcy/30": (200, {"imie": "Marek", "lokal": 30, "saldo": -210}),
    "https://api.test/lokale/1": (200, [{"nr": 12, "saldo": -50}, {"nr": 14, "saldo": 0}, {"nr": 15, "saldo": -20}]),
    "https://api.test/lokale/2": (200, [{"nr": 3, "saldo": 40}, {"nr": 4, "saldo": -15}]),
    "https://api.test/lokale/3": (200, [{"nr": 21, "saldo": -5}, {"nr": 22, "saldo": -80}, {"nr": 23, "saldo": 10}]),
    "https://api.test/lokale/4": (200, [{"nr": 41, "saldo": -60}, {"nr": 42, "saldo": -10}]),
    "https://api.test/lokale/5": (200, [{"nr": 51, "saldo": 0}, {"nr": 52, "saldo": 25}, {"nr": 53, "saldo": -75}]),
    "https://api.test/awaria": (500, {"blad": "Błąd serwera"}),
}


class HTTPError(Exception):
    """Błąd rzucany przez raise_for_status(), gdy serwer odpowie kodem 400 lub wyższym."""


class Response:
    """To, co zwraca requests.get(): kod HTTP, treść i metody json() / raise_for_status()."""

    def __init__(self, url, status_code, dane):
        self.url = url
        self.status_code = status_code
        self._dane = dane

    @property
    def ok(self):
        return self.status_code < 400

    @property
    def text(self):
        return _json.dumps(self._dane, ensure_ascii=False)

    def json(self):
        return _json.loads(self.text)  # zawsze świeża kopia danych, jak w prawdziwym requests

    def raise_for_status(self):
        if self.status_code >= 400:
            raise HTTPError(f"{self.status_code} dla adresu {self.url}")

    def __repr__(self):
        return f"<Response [{self.status_code}]>"


def get(url, params=None, headers=None, timeout=None):
    status, dane = DANE.get(url, (404, {"blad": "Nie znaleziono"}))
    return Response(url, status, dane)


def post(url, json=None, headers=None, timeout=None):
    """Udaje zapis: odsyła wysłane dane z nadanym id i kodem 201 (utworzono)."""
    return Response(url, 201, {"id": 1, **(json or {})})
