// pisanie.js — zakładka „Plan" (tydzień 0 i 8 tygodni) i tryb „Napisz kod".
// Korzysta z $, esc, kropki, pokazEkran i stan z app.js (wywoływane dopiero po starcie aplikacji).

const pis = { plan: null, zadania: [], z: null, proby: 0, pokazane: 0, zegarZapisu: null, wToku: false };

// Znaki, których brakuje na pierwszej stronie klawiatury telefonu.
const ZNAKI = ["⇥", "(", ")", "[", "]", "{", "}", ":", "=", '"', "_", ".", ",", "+", "-", "*", "/", "<", ">", "#"];

async function wczytajPlan() {
  const [plan, zadania] = await Promise.all(["data/plan.json", "data/pisanie.json"].map((p) => fetch(p).then((r) => r.json())));
  pis.plan = plan;
  pis.zadania = zadania;
}

// ---------- Plan ----------

const planDane = () => stan.magazyn.dane.plan;
const zaliczone = (id) => Boolean((planDane().zadania[id] || {}).zaliczone);

// Dzień z zadaniami zalicza się sam, gdy wszystkie są zrobione; pozostałe odhacza się ręcznie.
function dzienZrobiony(d) {
  return planDane().odhaczone.includes(d.id) || (d.zadania.length > 0 && d.zadania.every(zaliczone));
}

function postepTygodnia(t) {
  const zrobione = t.dni.filter(dzienZrobiony).length + (planDane().odhaczone.includes(`t${t.nr}-test`) ? 1 : 0);
  return { zrobione, wszystkie: t.dni.length + 1 };
}

function biezacyTydzien() {
  return pis.plan.tygodnie.find((t) => { const p = postepTygodnia(t); return p.zrobione < p.wszystkie; }) || pis.plan.tygodnie.at(-1);
}

// „4.01–10.01" — daty tygodnia liczone od początku planu (z przesunięciem). Tydzień 0 nie ma dat.
function datyTygodnia(nr) {
  if (nr === 0) return "przed tygodniem 1";
  nr += planDane().przesuniecie;
  const [r, m, d] = pis.plan.start.split("-").map(Number);
  const dzien = (ile) => { const x = new Date(r, m - 1, d + ile); return `${x.getDate()}.${String(x.getMonth() + 1).padStart(2, "0")}`; };
  return `${dzien((nr - 1) * 7)}–${dzien((nr - 1) * 7 + 6)}`;
}

function pokazPlan(przewin = true) {
  zapiszSzkic();
  const biezacy = biezacyTydzien().nr;
  const otwarte = new Set([...document.querySelectorAll("details.tydzien[open]")].map((d) => Number(d.dataset.nr)));
  if (!otwarte.size) otwarte.add(biezacy);
  const suma = pis.plan.tygodnie.map(postepTygodnia).reduce((a, p) => ({ z: a.z + p.zrobione, w: a.w + p.wszystkie }), { z: 0, w: 0 });
  $("plan-postep").innerHTML = `<div class="temat-info">Zrobione ${suma.z} z ${suma.w}</div>
    <div class="pasek-postepu"><div style="width:${Math.round((suma.z / suma.w) * 100)}%"></div></div>`;
  $("plan-cofnij").hidden = planDane().przesuniecie === 0;
  $("plan-tygodnie").innerHTML = pis.plan.tygodnie.map((t) => {
    const p = postepTygodnia(t);
    return `<details class="tydzien" data-nr="${t.nr}" ${otwarte.has(t.nr) ? "open" : ""}>
      <summary><span class="temat-nazwa">${p.zrobione === p.wszystkie ? "✅" : t.nr + "."} ${esc(t.tytul)}</span>
        <span class="temat-info">${datyTygodnia(t.nr)} · ${esc(t.gdzie)} · ${p.zrobione}/${p.wszystkie}</span></summary>
      ${t.wkrotce ? `<p class="opis maly">🔜 W aplikacji pojawi się: ${esc(t.wkrotce)}.</p>` : ""}
      ${t.dni.map(wierszDnia).join("")}
      <label class="plan-dzien test"><input type="checkbox" data-odhacz="t${t.nr}-test" ${planDane().odhaczone.includes(`t${t.nr}-test`) ? "checked" : ""}>
        <span><b>🏁 Test tygodnia.</b> ${esc(t.test)}</span></label>
    </details>`;
  }).join("");
  pokazEkran("plan", przewin);
}

function wierszDnia(d) {
  return `<div class="plan-blok"><label class="plan-dzien"><input type="checkbox" data-odhacz="${d.id}" ${dzienZrobiony(d) ? "checked" : ""}>
      <span><b>${esc(d.dzien)}</b> ${esc(d.tekst)}</span></label>
    ${d.zadania.map((id) => {
      const z = pis.zadania.find((x) => x.id === id);
      const w = planDane().zadania[id] || {};
      const znak = w.zaliczone === "sam" ? "✅" : w.zaliczone ? "👀" : "⌨️";
      return `<button class="poboczny pelny plan-zadanie" data-zadanie="${id}">${znak} ${esc(z.tytul)} <span class="poziom">${kropki(z.poziom)}</span></button>`;
    }).join("")}</div>`;
}

// Start tygodnia 1 (i wszystkich kolejnych) o tydzień później albo z powrotem.
function przesunPlan(ile) {
  planDane().przesuniecie = Math.max(0, planDane().przesuniecie + ile);
  stan.magazyn.zapisz();
  pokazPlan(false);
}

function odhacz(id, tak) {
  const p = planDane();
  p.odhaczone = p.odhaczone.filter((x) => x !== id);
  if (tak) p.odhaczone.push(id);
  stan.magazyn.zapisz();
  pokazPlan(false);
}

// ---------- Napisz kod ----------

function pokazZadanie(id) {
  const z = pis.zadania.find((x) => x.id === id);
  const w = planDane().zadania[id] || {};
  Object.assign(pis, { z, proby: w.proby || 0, pokazane: 0 });
  $("pis-licznik").textContent = `⌨️ Napisz kod · tydzień ${id[1]} · ${Number(id.slice(3))} z ${pis.zadania.filter((x) => x.id[1] === id[1]).length}`;
  $("pis-poziom").textContent = kropki(z.poziom);
  $("pis-tytul").textContent = z.tytul;
  $("pis-wstep").innerHTML = zKodem(z.wstep);
  $("pis-przyklad").textContent = z.przyklad;
  $("pis-polecenie").innerHTML = zKodem(z.polecenie);
  $("pis-kod").value = w.kod || z.start;
  $("pis-podpowiedzi").innerHTML = "";
  $("pis-wynik").innerHTML = "";
  odswiezPomoc();
  dopasujEdytor();
  pokazEkran("pisanie");
  przygotujBiblioteki(z);
}

// `kod` w treści zadania zamienia na <code>.
function zKodem(tekst) {
  return esc(tekst).replace(/`([^`]+)`/g, "<code>$1</code>");
}

function odswiezPomoc() {
  $("pis-podpowiedz").hidden = pis.pokazane >= pis.z.podpowiedzi.length;
  $("pis-podpowiedz").textContent = `💡 Podpowiedź ${pis.pokazane + 1}`;
  $("pis-sciagawka").hidden = !pis.z.sciagawka;
  $("pis-rozwiazanie").hidden = pis.proby < 2 && !zaliczone(pis.z.id);
}

function dopasujEdytor() {
  $("pis-kod").rows = Math.max(8, $("pis-kod").value.split("\n").length + 1);
}

// Pandas ma ok. 8 MB, więc zaczynamy pobierać już przy wejściu w zadanie.
async function przygotujBiblioteki(z) {
  $("pis-stan").textContent = "";
  if (!z.pakiety.length) return true;
  $("pis-stan").textContent = `⏳ Wczytuję ${z.pakiety.join(", ")}. Za pierwszym razem może to potrwać do minuty.`;
  const w = await stan.runner.pakiety(z.pakiety);
  if (pis.z !== z) return false;
  $("pis-stan").textContent = w.ok ? "" : "🔴 Nie udało się wczytać biblioteki. Sprawdź internet i kliknij „Uruchom” jeszcze raz.";
  return Boolean(w.ok);
}

function zapiszWpis(zmiany) {
  const p = planDane();
  p.zadania[pis.z.id] = { ...(p.zadania[pis.z.id] || {}), ...zmiany };
  stan.magazyn.zapisz();
}

// Szkic zapisuje się sam, żeby nie stracić kodu po wyjściu z ekranu.
function zapiszSzkic() {
  clearTimeout(pis.zegarZapisu);
  if (pis.z && pis.brudny) zapiszWpis({ kod: $("pis-kod").value });
  pis.brudny = false;
}

function poZmianieKodu() {
  pis.brudny = true;
  dopasujEdytor();
  clearTimeout(pis.zegarZapisu);
  pis.zegarZapisu = setTimeout(zapiszSzkic, 500);
}

async function uruchomPisanie() {
  if (pis.wToku) return;
  const z = pis.z;
  // iPhone lubi zamieniać proste cudzysłowy na drukarskie, a Python ich nie rozumie.
  const kod = $("pis-kod").value.replace(/[„”“]/g, '"').replace(/[‘’]/g, "'");
  if (kod !== $("pis-kod").value) { $("pis-kod").value = kod; pis.brudny = true; }
  zapiszSzkic();
  pis.wToku = true;
  $("pis-uruchom").disabled = true;
  $("pis-wynik").innerHTML = `<p class="opis">⏳ Python sprawdza…</p>`;
  try {
    if (!(await przygotujBiblioteki(z))) { if (pis.z === z) $("pis-wynik").innerHTML = ""; return; }
    const w = await stan.runner.ocen(kod, z);
    if (pis.z !== z) return;
    pokazOcene(z, w);
  } catch (e) {
    if (pis.z === z) $("pis-wynik").innerHTML = `<div class="werdykt zle">Nie udało się uruchomić Pythona. Sprawdź internet i odśwież stronę.</div>`;
  } finally {
    pis.wToku = false;
    $("pis-uruchom").disabled = false;
  }
}

function tekstBledu(b) {
  return `${esc(b.typ)}: ${esc(b.komunikat)}${b.linia ? ` (linia ${b.linia})` : ""}`;
}

function wierszTestu(t) {
  if (t.ok) return `<div class="test-kodu ok">✔ <code>${esc(t.wywolanie)}</code></div>`;
  return `<div class="test-kodu zle">✘ <code>${esc(t.wywolanie)}</code>
    ${t.dane ? `<p class="etykieta-mala">Dane</p><pre class="kod-prosty">${esc(t.dane)}</pre>` : ""}
    <p class="etykieta-mala">Powinno być</p><pre class="kod-prosty wynik">${esc(t.oczekiwane)}</pre>
    <p class="etykieta-mala">Twój wynik</p><pre class="kod-prosty wynik">${t.blad ? tekstBledu(t.blad) : esc(t.dostalem)}</pre>
    ${t.blad && t.blad.po_polsku ? `<p class="maly">💡 ${esc(t.blad.po_polsku)}</p>` : ""}
    ${t.uwaga ? `<p class="maly">💡 ${esc(t.uwaga)}</p>` : ""}</div>`;
}

function pokazOcene(z, w) {
  const wpis = planDane().zadania[z.id] || {};
  let html;
  if (w.zaliczone) {
    const jak = wpis.zaliczone === "sam" || !wpis.widzialem ? "sam" : "z_pomoca";
    zapiszWpis({ zaliczone: jak, data: new Date().toISOString() });
    html = `<div class="werdykt ok">✔ Działa! Wszystkie testy zaliczone.
        ${jak === "sam" ? "" : `<span class="maly">👀 Z pomocą rozwiązania. Wróć jutro i napisz z pamięci od zera.</span>`}</div>
      <div class="wyjasnienie">${zKodem(z.wyjasnienie)}</div>`;
    const nast = pis.zadania[pis.zadania.indexOf(z) + 1];
    html += nast ? `<button class="glowny" data-zadanie="${nast.id}">Następne: ${esc(nast.tytul)}</button>` : "";
  } else {
    pis.proby++;
    zapiszWpis({ proby: pis.proby });
    const naglowek = w.przekroczonoCzas ? "Przerwano po 5 s. Czy pętla na pewno się kończy?"
      : w.blad ? tekstBledu(w.blad)
      : `Zaliczone testy: ${w.testy.filter((t) => t.ok).length} z ${w.testy.length}`;
    // Szczegóły tylko pierwszego błędnego testu, żeby poprawiać po jednej rzeczy.
    const testy = w.testy || [];
    const pierwszyZly = testy.findIndex((t) => !t.ok);
    html = `<div class="werdykt zle">✘ ${naglowek}${w.blad && w.blad.po_polsku ? `<span class="maly">💡 ${esc(w.blad.po_polsku)}</span>` : ""}</div>` +
      testy.filter((t, i) => t.ok || i === pierwszyZly).map(wierszTestu).join("");
  }
  // W krótkich programach błędny wynik widać już w teście, więc nie powtarzamy go niżej.
  if (w.wyjscie && (z.funkcja || w.zaliczone || w.blad)) html += `<p class="etykieta">Wypisane przez print</p><pre class="kod-prosty wynik">${esc(w.wyjscie)}</pre>`;
  $("pis-wynik").innerHTML = html;
  odswiezPomoc();
  $("pis-wynik").scrollIntoView({ block: "nearest" });
}

function pokazRozwiazanie() {
  // Podglądanie po samodzielnym zaliczeniu niczego nie zmienia.
  if (!zaliczone(pis.z.id)) zapiszWpis({ widzialem: true });
  $("pis-podpowiedzi").insertAdjacentHTML("beforeend",
    `<p class="etykieta">Przykładowe rozwiązanie (przepisz ręcznie, nie kopiuj)</p><pre class="kod-prosty">${esc(pis.z.rozwiazanie)}</pre>`);
  $("pis-rozwiazanie").hidden = true;
}

function wstawTekst(tekst) {
  const pole = $("pis-kod");
  pole.focus();
  pole.setRangeText(tekst, pole.selectionStart, pole.selectionEnd, "end");
  poZmianieKodu();
}

// Tab = 4 spacje, Enter = to samo wcięcie co wyżej (po dwukropku o 4 większe), Shift+Tab cofa wcięcie.
function klawiszWEdytorze(e) {
  const pole = $("pis-kod");
  if (e.isComposing) return;
  if ((e.metaKey || e.ctrlKey) && e.key === "Enter") { e.preventDefault(); uruchomPisanie(); return; }
  const poczatek = pole.value.lastIndexOf("\n", pole.selectionStart - 1) + 1;
  if (e.key === "Tab" && e.shiftKey) {
    e.preventDefault();
    const ile = pole.value.slice(poczatek).match(/^ {0,4}/)[0].length;
    if (ile) { pole.setRangeText("", poczatek, poczatek + ile, "preserve"); poZmianieKodu(); }
  } else if (e.key === "Tab") {
    e.preventDefault();
    wstawTekst("    ");
  } else if (e.key === "Enter") {
    e.preventDefault();
    const linia = pole.value.slice(poczatek, pole.selectionStart);
    wstawTekst("\n" + linia.match(/^ */)[0] + (linia.trimEnd().endsWith(":") ? "    " : ""));
  }
}

function podepnijPisanie() {
  document.querySelectorAll("[data-widok]").forEach((b) =>
    b.addEventListener("click", () => (b.dataset.widok === "plan" ? pokazPlan() : pokazTematy())));
  $("plan-pozniej").addEventListener("click", () => przesunPlan(1));
  $("plan-cofnij").addEventListener("click", () => przesunPlan(-1));
  $("ekran-plan").addEventListener("change", (e) => { if (e.target.dataset.odhacz) odhacz(e.target.dataset.odhacz, e.target.checked); });
  document.body.addEventListener("click", (e) => {
    const b = e.target.closest("[data-zadanie]");
    if (b) { zapiszSzkic(); pokazZadanie(b.dataset.zadanie); }
  });
  $("pis-znaki").innerHTML = ZNAKI.map((z) => `<button type="button" data-znak="${esc(z)}">${esc(z)}</button>`).join("");
  $("pis-znaki").addEventListener("pointerdown", (e) => { if (e.pointerType === "mouse") e.preventDefault(); }); // nie zabieraj kursora z pola
  $("pis-znaki").addEventListener("click", (e) => {
    const b = e.target.closest("[data-znak]");
    if (b) wstawTekst(b.dataset.znak === "⇥" ? "    " : b.dataset.znak);
  });
  $("pis-kod").addEventListener("keydown", klawiszWEdytorze);
  $("pis-kod").addEventListener("input", poZmianieKodu);
  window.addEventListener("pagehide", zapiszSzkic);
  $("pis-uruchom").addEventListener("click", uruchomPisanie);
  $("pis-podpowiedz").addEventListener("click", () => {
    $("pis-podpowiedzi").insertAdjacentHTML("beforeend", `<div class="podpowiedz">💡 ${zKodem(pis.z.podpowiedzi[pis.pokazane])}</div>`);
    pis.pokazane++;
    odswiezPomoc();
  });
  $("pis-sciagawka").addEventListener("click", () =>
    pokazSciagawke(tematLekcji(pis.z.sciagawka), () => pokazEkran("pisanie"), "Wróć do zadania"));
  $("pis-rozwiazanie").addEventListener("click", pokazRozwiazanie);
  $("pis-od-nowa").addEventListener("click", () => {
    if (!confirm("Wyczyścić swój kod i zacząć to zadanie od początku?")) return;
    $("pis-kod").value = pis.z.start;
    $("pis-wynik").innerHTML = "";
    $("pis-podpowiedzi").innerHTML = "";
    pis.pokazane = 0;
    zapiszWpis({ widzialem: false }); // pisze od zera, więc może zaliczyć samodzielnie
    odswiezPomoc();
    poZmianieKodu();
  });
  $("pis-wroc").addEventListener("click", () => pokazPlan());
}
