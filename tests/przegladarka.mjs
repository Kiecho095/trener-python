// Testy w Chrome bez okna (Node 22+, bez instalowania bibliotek). Serwer musi działać na porcie 8765.
//   node tests/przegladarka.mjs strona tests.html     — otwiera stronę z testami i czeka na „KONIEC"
//   node tests/przegladarka.mjs ekrany [folder]       — klika po ekranach jak użytkownik, zrzuty zapisuje w folderze
import { spawn } from "node:child_process";
import { mkdtempSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
const ADRES = "http://localhost:8765/";
const [, , tryb, arg] = process.argv;
const profil = mkdtempSync(tmpdir() + "/trener-");
const port = 9400 + (process.pid % 500);
const chrome = spawn("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", ["--headless=new", "--disable-gpu", `--remote-debugging-port=${port}`, `--user-data-dir=${profil}`, "about:blank"], { stdio: "ignore" });
const spij = (ms) => new Promise((r) => setTimeout(r, ms));
let karta;
for (let i = 0; i < 80 && !karta; i++) { await spij(250); try { karta = (await (await fetch(`http://127.0.0.1:${port}/json`)).json()).find((x) => x.type === "page"); } catch {} }
const ws = new WebSocket(karta.webSocketDebuggerUrl);
await new Promise((r) => (ws.onopen = r));
let nr = 0, zle = 0;
const czekajace = new Map(), wyjatki = [];
const cmd = (method, params = {}) => new Promise((r) => { czekajace.set(++nr, r); ws.send(JSON.stringify({ id: nr, method, params })); });
ws.onmessage = (e) => {
  const m = JSON.parse(e.data);
  if (m.id) czekajace.get(m.id)?.(m);
  else if (m.method === "Runtime.exceptionThrown") wyjatki.push(m.params.exceptionDetails.exception?.description);
  else if (m.method === "Page.javascriptDialogOpening") cmd("Page.handleJavaScriptDialog", { accept: true });
};
const js = async (kod) => {
  const r = await cmd("Runtime.evaluate", { expression: kod, awaitPromise: true, returnByValue: true });
  if (r.result.exceptionDetails) throw new Error(kod + " → " + r.result.exceptionDetails.exception?.description);
  return r.result.result.value;
};
const czekaj = async (kod, ms = 60000) => { const k = Date.now() + ms; while (Date.now() < k) { if (await js(kod)) return; await spij(200); } throw new Error("Nie doczekałem: " + kod); };
const spr = (ok, opis) => { console.log(ok ? "✔" : "✘", opis); if (!ok) zle++; };
const zrzut = async (n) => { if (arg) writeFileSync(`${arg}/${n}.png`, Buffer.from((await cmd("Page.captureScreenshot")).result.data, "base64")); };
const klik = (s) => js(`(()=>{const e=document.querySelector(${JSON.stringify(s)}); if(!e||e.hidden) throw new Error("brak albo ukryty"); e.click()})()`);
const tekst = (id) => js(`document.getElementById("${id}").innerText`);
const klawisz = async (k, v) => { for (const type of ["rawKeyDown", "keyUp"]) await cmd("Input.dispatchKeyEvent", { type, key: k, code: k, windowsVirtualKeyCode: v }); };
const pisz = async (t) => { await js(`(()=>{const p=document.getElementById("pis-kod");p.focus();p.select()})()`); for (const z of t) z === "\n" ? await klawisz("Enter", 13) : await cmd("Input.insertText", { text: z }); };
const uruchom = async () => { await klik("#pis-uruchom"); await czekaj(`!document.getElementById("pis-uruchom").disabled`, 90000); return tekst("pis-wynik"); };

async function ekrany() {
  await cmd("Emulation.setDeviceMetricsOverride", { width: 390, height: 844, deviceScaleFactor: 2, mobile: true });
  await cmd("Page.navigate", { url: ADRES });
  await czekaj(`document.querySelectorAll(".temat").length > 0`);
  // Nowe tematy: ściągawka z tabelką, potem ćwiczenie z oceną i wyjaśnieniem
  await klik('[data-temat="zagniezdzone"]');
  spr((await tekst("sciagawka-kroki")).includes("Co masz w ręku"), "ściągawka z tabelką kroków"); await zrzut(1);
  await klik("#sciagawka-dalej"); await czekaj(`document.getElementById("cw-tytul").innerText === "Dwie szuflady"`);
  await js(`document.getElementById("cw-odpowiedz").value = "Anna\\nM4"`); await klik("#cw-sprawdz");
  await czekaj(`!document.getElementById("cw-wynik").hidden`);
  spr((await tekst("cw-wynik")).includes("Dobrze") && !(await tekst("cw-wynik")).includes("`"), "ćwiczenie zaliczone, kod w opisie sformatowany"); await zrzut(2);
  await js(`pokazTematy()`); await klik('[data-temat="listy"]');
  spr(await js(`document.getElementById("sciagawka-kroki").hidden`), "stare ściągawki bez pustej tabelki");
  // Plan i pisanie
  await js("pokazPlan()"); spr((await tekst("plan-tygodnie")).includes("Dzień 6."), "dzień 6 w planie");
  await klik('[data-zadanie="p0-01"]'); spr((await uruchom()).includes("nic nie wypisał"), "pusty program: wskazówka");
  await pisz('print("Dzień dobry")'); spr((await uruchom()).includes("Działa"), "p0-01 zaliczone");
  await js(`pokazZadanie("p0-22")`); spr((await uruchom()).includes("KeyError"), "p0-22 zaczyna od KeyError");
  await pisz('lokal = {"nr": "M4", "najemca": {"imie": "Anna", "tel": "500"}}\nprint("500")');
  spr((await uruchom()).includes("Po zmianie liczb") || !(await tekst("pis-wynik")).includes("Działa"), "gotowy wynik nie przechodzi"); 
  await klik("#pis-sciagawka"); spr((await tekst("sciagawka-tytul")) === "Szuflada po szufladzie", "ściągawka z zadania");
  await klik("#sciagawka-dalej"); spr((await js(`document.getElementById("pis-kod").value`)).includes('print("500")'), "powrót do zadania z zachowanym kodem");
  await js(`pokazZadanie("p0-25")`);
  await js(`(()=>{const p=document.getElementById("pis-kod");p.focus();p.setSelectionRange(p.value.length,p.value.length)})()`);
  for (const z of 'for lokal in lokale:\nprint(lokal["nr"], lokal["stan"])') z === "\n" ? await klawisz("Enter", 13) : await cmd("Input.insertText", { text: z });
  spr((await uruchom()).includes("Działa"), "pętla po słownikach"); await js(`document.getElementById("pis-kod").scrollIntoView({block:"center"})`); await zrzut(3);
  await js(`pokazZadanie("p2-04")`); await js(`document.getElementById("pis-kod").value = pis.z.rozwiazanie`);
  spr((await uruchom()).includes("Działa"), "Pandas działa");
  spr(await js(`document.documentElement.scrollWidth <= 390`), "brak poziomego przewijania");
}

try {
  await cmd("Runtime.enable"); await cmd("Page.enable");
  if (tryb === "strona") {
    await cmd("Page.navigate", { url: ADRES + arg });
    await czekaj(`document.body.innerText.includes("KONIEC:")`, 270000);
    const t = (await js("document.body.innerText")).split("\n").filter((l) => /KONIEC|✘/.test(l));
    console.log(arg, t.join("\n")); if (!t.some((l) => l.includes("oblane 0"))) zle++;
  } else await ekrany();
} catch (e) { spr(false, e.message); }
console.log("wyjątki:", wyjatki.length ? wyjatki : "brak", zle ? `| OBLANE: ${zle}` : "| OK");
chrome.once("exit", () => { rmSync(profil, { recursive: true, force: true, maxRetries: 5 }); process.exit(zle ? 1 : 0); });
chrome.kill();
