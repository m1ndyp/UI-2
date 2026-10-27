from zadanie2Pyrizhok import ZenGarden

sample_stones = [
    (1, 5),
    (2, 1),
    (3, 4),
    (4, 2),
    (6, 8),
    (6, 9)
]

garden = ZenGarden(12, 10, sample_stones)
print("!\t\tPOCIATOCNY STAV\t\t!")
grid = garden.create_empty_grid()
garden.print_grid(grid)
print(f"Cielovy fitness: {garden.max_fitness}")