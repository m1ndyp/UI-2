from prostredie import ZenGarden

sample_stones = [
    (1, 5),
    (2, 1),
    (3, 4),
    (4, 2),
    (6, 8),
    (6, 9)
]

garden = ZenGarden(12, 10, sample_stones)

print("\n\t!   \tPOCIATOCNY STAV\t    !")
grid = garden.create_empty_grid()
garden.print_grid(grid)
print(f"\nCielovy fitness: {garden.max_fitness}")