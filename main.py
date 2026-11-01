import random
from pathlib import Path

import matplotlib.pyplot as plt

from ga import GeneticAlgorithm
from prostredie import ZenGarden


BASE_DIR = Path(__file__).resolve().parent
SEEDS = (42, 43, 44, 45, 46)
GENERATIONS = 150
CROSSOVER_RATE = 0.85
ELITISM = 2


def run_config(garden, selection, pop_size, mutation_rate):
    runs = []
    for seed in SEEDS:
        random.seed(seed)
        ga = GeneticAlgorithm(garden, pop_size, GENERATIONS, mutation_rate, CROSSOVER_RATE, ELITISM)
        result = ga.run(selection_method=selection)
        runs.append({
            "seed": seed,
            "result": result,
            "success": result["success"],
            "generations": len(result["best_history"]),
        })
    return runs


def print_summary(label, runs):
    mean_fitness = sum(r["result"]["best_fitness"] for r in runs) / len(runs)
    successes = [r for r in runs if r["success"]]
    success_pct = 100 * len(successes) / len(runs)
    mean_gens = (f"{sum(r['generations'] for r in successes) / len(successes):.1f}"if successes else "—")
    print(f"{label:<20} {mean_fitness:>12.2f} {success_pct:>11.0f}% {mean_gens:>18}")
    for run in runs:
        outcome = (f"úspech po {run['generations']} generáciách" if run["success"]else f"dosiahnutý limit {GENERATIONS} generácií")
        print(f"  seed {run['seed']}: fitness {run['result']['best_fitness']}, {outcome}")


def save_curves(garden, filename, title, configurations):
    # Zobrazi jeden beh kazdeho nastavenia s rovnakym sidom
    fig, (best_ax, avg_ax) = plt.subplots(2, 1, figsize=(10, 8), sharex=True)
    for label, runs in configurations.items():
        representative = runs[0]["result"]
        best_ax.plot(representative["best_history"], label=label)
        avg_ax.plot(representative["avg_history"], label=label)
    best_ax.axhline(garden.max_fitness, color="black", linestyle=":", label="Uplne pokrytie")
    best_ax.set_title(f"{title} - jednotlive behy, seed {SEEDS[0]}")
    best_ax.set_ylabel("Najlepsia fitness")
    avg_ax.set_ylabel("Priemerna fitness")
    avg_ax.set_xlabel("Generacia (od 0)")
    for ax in (best_ax, avg_ax):
        ax.grid(alpha=0.3)
        ax.legend()
    fig.tight_layout()
    fig.savefig(BASE_DIR / filename, dpi=200)
    plt.close(fig)


def main():
    garden = ZenGarden.load_from_file(BASE_DIR / "mapa.txt")
    print(f"Mapa: {garden.width} × {garden.height}; kamene: {len(garden.stones)}; "f"maximalny fitness: {garden.max_fitness}")
    print("Pociatocna zahrada:")
    garden.print_grid(garden.create_empty_grid())
    print(f"Seedy: {SEEDS}; limit: {GENERATIONS} generácií; "f"kríženie: {CROSSOVER_RATE}; elitarizmus: {ELITISM}")

    groups = {
        "Vyber rodicov": [
            ("Ruleta", "roulette", 100, 0.08),
            ("Turnaj", "tournament", 100, 0.08),
        ],
        "Velkost populacie": [
            (f"Populacia {n}", "tournament", n, 0.08) for n in (30, 100, 200)
        ],
        "Miera mutacie": [
            (f"Mutacia {p:.0%}", "tournament", 100, p) for p in (0.02, 0.08, 0.25)
        ],
    }
    filenames = {
        "Vyber rodicov": "porovnanie_vyberu.png",
        "Velkost populacie": "vplyv_populacie.png",
        "Miera mutacie": "vplyv_mutacie.png",
    }
    cache = {}
    best_result = None
    best_description = ""

    for group, configs in groups.items():
        print(f"\n{'=' * 70}\n{group}\n{'=' * 70}")
        print(f"{'Konfiguracia':<20} {'Priem. fitness':>12} {'Uspesnosť':>12} {'Gen. uspech':>18}")
        group_runs = {}
        for label, selection, pop_size, mutation_rate in configs:
            key = (selection, pop_size, mutation_rate)
            if key not in cache:
                cache[key] = run_config(garden, selection, pop_size, mutation_rate)
            runs = cache[key]
            group_runs[label] = runs
            print_summary(label, runs)
            for run in runs:
                result = run["result"]
                if best_result is None or (result["best_fitness"], result["success"]) > (best_result["best_fitness"], best_result["success"]):
                    best_result = result
                    best_description = f"{label}, seed {run['seed']}"
        save_curves(garden, filenames[group], group, group_runs)

    print(f"\nNajlepsie riesenie: {best_description}, "
          f"fitness {best_result['best_fitness']}/{garden.max_fitness}")
    garden.print_grid(best_result["best_grid"])
    print("Grafy: " + ", ".join(filenames.values()))


if __name__ == "__main__":
    main()
