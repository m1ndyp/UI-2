from prostredie import ZenGarden
from ga import GeneticAlgorithm

sample_stones = [
    (1, 5),
    (2, 1),
    (3, 4),
    (4, 2),
    (6, 8),
    (6, 9)
]

garden = ZenGarden(20, 15, sample_stones)

print("\n\t!   \tPOCIATOCNY STAV\t    !")
grid = garden.create_empty_grid()
garden.print_grid(grid)
print(f"\nCielovy fitness: {garden.max_fitness}")

ga = GeneticAlgorithm(
    garden=garden,
    pop_size=100,
    generations=1000,
    mutation_rate=0.08,
    crossover_rate=0.85,
    elitism_count=2
)
# 1. Test s Ruletovym vyberom
result = ga.run(selection_method="roulette")

print("\n\t!   \tVYSLEDOK NAJLEPSIEHO MNICHA\t    !")
print(f"Dosiahnute fitness: {result['best_fitness']} / {garden.max_fitness}")
garden.print_grid(result["best_grid"])