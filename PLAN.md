# Zenová záhrada (Zadanie 2 - Evolučný algoritmus)
## Podrobný štruktúrovaný plán implementácie

---

### Kontrolný zoznam požiadaviek a implementácie:

- [x] **1. Simulátor záhrady (Trieda ZenGarden)**
  - [x] Reprezentácia mriežky ľubovoľných rozmerov (vzor $12 \times 10$).
  - [x] Umiestnenie kameňov `K` (-1) a výpočet cieľovej fitness (114 políčok).
  - [x] Mapovanie obvodu $0 \dots 43$ na súradnice `[r, c]` a smer `(dr, dc)`.
  - [x] Fyzika pohybu mnícha:
    - [x] Krok rovno cez voľný piesok.
    - [x] Detekcia prekážky (kameň / už pohrabané).
    - [x] Otáčanie o 90° vľavo / vpravo (`turn_left`, `turn_right`).
    - [x] Voľba pri dvoch voľných smeroch podľa génu (0 = vľavo, 1 = vpravo).
    - [x] Povinné otočenie pri jednom voľnom smere.
    - [x] Detekcia uviaznutia v strede záhrady = **okamžitý koniec hry**.
  - [x] Formátovanie a výpis matice mriežky do konzoly.

- [x] **2. Genetický algoritmus (Trieda GeneticAlgorithm)**
  - [x] Reprezentácia génu: `(vstup_na_obvode, preferencia_odbočenia)`.
  - [x] Chromozóm: pole maximálne 28 génov.
  - [x] Inicializácia náhodnej populácie (napr. 100–120 jedincov).
  - [x] **Dve rôzne metódy selekcie (požiadavka zadania):**
    - [x] **Metóda 1:** Turnajový výber (`tournament_size = 3`).
    - [x] **Metóda 2:** Ruletový výber (fitness proportionate).
  - [x] Jednobodové kríženie (1-point crossover).
  - [x] Mutácia:
    - [x] Náhodná zmena vchodu na obvode.
    - [x] Prehodenie preferencie odbočky (0 <-> 1).
    - [x] Výmena poradia dvoch ťahov (swap mutácia).
  - [x] Elitizmus (prenos najlepších jedincov bez zmeny).
  - [x] Zastavovacia podmienka pri nájdení 100 % pokrytia (114 políčok).

- [x] **3. Experimenty, grafy a dokumentácia**
  - [x] Porovnanie konvergencie Turnaj vs. Ruleta.
  - [x] Automatické vykreslenie grafu cez `matplotlib` (`convergence_comparison.png`).
  - [x] Zobrazenie maximálnej a priemernej fitness v každej generácii.
  - [x] Výpis finálnej mapy s číslami ťahov `1, 2, 3...` a kameňmi `K`.

---

### Súbory v projekte:
* **[zen_garden_complete.py](file:///c:/FIIT/UI/zadanie2Pyrizhok/zen_garden_complete.py)** – Kompletný, samostatný a plne funkčný projekt so simuláciou, oboma selekciami, výpisom a generovaním grafov do PNG.
* **[zadanie2Pyrizhok.py](file:///c:/FIIT/UI/zadanie2Pyrizhok/zadanie2Pyrizhok.py)** – Váš súbor, kde postupne krok za krokom píšeme kód pre vaše vlastné pochopenie.
* **[main.py](file:///c:/FIIT/UI/zadanie2Pyrizhok/main.py)** – Testovací spúšťač.
