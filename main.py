import matplotlib.pyplot as plt
from prostredie import ZenGarden
from ga import GeneticAlgorithm

#Nacitanie zahrady zo suboru
garden = ZenGarden.load_from_file("mapa.txt")

print("\n\t!   \tPOCIATOCNY STAV ZAHRADY\t    !")
grid = garden.create_empty_grid()
garden.print_grid(grid)
print(f"Cielovy fitness: {garden.max_fitness}")

POP_SIZE = 100
GENERATIONS = 200
MUTATION_RATE = 0.08
CROSSOVER_RATE = 0.85
ELITISM = 2

# Run rulety

ga_roulette = GeneticAlgorithm(
    garden=garden,
    pop_size=POP_SIZE,
    generations=GENERATIONS,
    mutation_rate=MUTATION_RATE,
    crossover_rate=CROSSOVER_RATE,
    elitism_count=ELITISM
)
res_roulette = ga_roulette.run(selection_method="roulette")

# Run turnajoveho vyberu

ga_tournament = GeneticAlgorithm(
    garden=garden,
    pop_size=POP_SIZE,
    generations=GENERATIONS,
    mutation_rate=MUTATION_RATE,
    crossover_rate=CROSSOVER_RATE,
    elitism_count=ELITISM
)
res_tournament = ga_tournament.run(selection_method="tournament")

# Vyhodnotenie a vypis
print("\n" + "=="*55)
print("\t       POROVNANIE VYSLEDKOV")
print("="*55)
print(f"Ruleta -> Max fitness: {res_roulette['best_fitness']:3d}/{garden.max_fitness} (Pocet generacii: {len(res_roulette['best_history'])})")
print(f"Turnaj -> Max fitness: {res_tournament['best_fitness']:3d}/{garden.max_fitness} (Pocet generacii: {len(res_tournament['best_history'])})")
print("="*55)

# Vyberieme uspesnejsieho mnícha na vykreslenie mapy
winner_res = res_tournament if res_tournament['best_fitness'] >= res_roulette['best_fitness'] else res_roulette
print("\n!   VYSLEDNA VYHRABANA ZAHRADA (NAJLEPSI MNICH)   !")
garden.print_grid(winner_res["best_grid"])

#Generaciua porovnavacich grafov
plt.figure(figsize=(10, 6))
# Ruleta
plt.plot(res_roulette["best_history"], label="Ruleta - Najlepsie fitness", color="blue", linewidth=2)
plt.plot(res_roulette["avg_history"], label="Ruleta - Priemerne fitness", color="lightblue", linestyle="--")
# Turnaj
plt.plot(res_tournament["best_history"], label="Turnaj - Najlepsie fitness", color="green", linewidth=2)
plt.plot(res_tournament["avg_history"], label="Turnaj - Priemerne fitness", color="lightgreen", linestyle="--")
# Cielove optimum
plt.axhline(y=garden.max_fitness, color="red", linestyle=":", label=f"Cielove optimum ({garden.max_fitness})")
plt.title("Porovnanie konvergencie: Ruletovy vyber vs Turnajovy vyber", fontsize=14)
plt.xlabel("Generacia", fontsize=12)
plt.ylabel("Fitness (pocet pohrabanych policok)", fontsize=12)
plt.grid(True, linestyle="--", alpha=0.6)
plt.legend(loc="lower right", fontsize=10)
plt.tight_layout()
# Ulozenie do suboru pre dokumentaciu
plt.savefig("konvergencia_porovnanie.png", dpi=300)
print("\n[OK] Graf bol uspesne ulozeny ako 'konvergencia_porovnanie.png'!")
plt.show()