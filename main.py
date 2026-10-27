from zadanie2Pyrizhok import ZenGarden

# Súradnice 6 kameňov zo zadania (riadok, stĺpec)
sample_stones = [
    (1, 5),
    (2, 1),
    (3, 4),
    (4, 2),
    (6, 8),
    (6, 9)
]

# Vytvoríme záhradu 12 x 10
garden = ZenGarden(width=12, height=10, stones=sample_stones)

# Vytvoríme čistú mriežku
grid = garden.create_empty_grid()

# Vypíšeme ju
print("=== VZOROVÁ ZENOVÁ ZÁHRADA ===")
garden.print_grid(grid)
print(f"\nCieľová fitness (voľný piesok): {garden.max_fitness}")
print(f"Počet vchodov na obvode: {garden.perimeter_size}")
print(f"Maximálny limit génov: {garden.max_genes}")