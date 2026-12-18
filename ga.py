import random
import copy

class Gene:
    def __init__(self, entry: int, turn_pref):
        self.entry = entry
        self.turn_pref = turn_pref

    def to_tuple(self):
        return (self.entry, self.turn_pref)

    def __repr__(self):
        direction = "L" if self.turn_pref == 0 else "R"
        return f"({self.entry}, {direction})"

class Individual:
    def __init__(self, genes=None):
        self.genes = genes if genes is not None else []
        self.fitness = 0
        self.grid = None
        self.trapped = False

    def get_chromosome_tuples(self):
        return [g.to_tuple() for g in self.genes]

class GeneticAlgorithm:
    def __init__(self, garden, pop_size=100, generations=200, mutation_rate=0.12, crossover_rate=0.85, elitism_count=2):
        self.garden = garden
        self.pop_size = pop_size
        self.generations = generations
        self.mutation_rate = mutation_rate
        self.crossover_rate = crossover_rate
        self.elitism_count = elitism_count

    def create_random_gene(self):
        entry = random.randint(0, self.garden.perimeter_size - 1) 
        turn_pref = random.randint(0, 1)
        return Gene(entry, turn_pref)

    def create_random_individual(self):
        genes = [self.create_random_gene() for gen in range(self.garden.max_genes)]
        return Individual(genes)

    def initialize_population(self):
        return [self.create_random_individual() for i in range(self.pop_size)]

    def select_roulette(self, population):
        Sum = sum(ind.fitness for ind in population)

        if Sum == 0:
            return copy.deepcopy(random.choice(population))

        r = random.uniform(0, Sum)

        s = 0
        for ind in population:
            s += ind.fitness
            if s > r:
                return copy.deepcopy(ind)
        return copy.deepcopy(population[-1])

    def crossover(self, parent1, parent2):
        if random.random() > self.crossover_rate:
            return copy.deepcopy(parent1), copy.deepcopy(parent2)
        point = random.randint(1, len(parent1.genes) - 1)

        child1_genes = copy.deepcopy(parent1.genes[:point] + parent2.genes[point:])
        child2_genes = copy.deepcopy(parent2.genes[:point] + parent1.genes[point:])

        return Individual(child1_genes), Individual(child2_genes)

    def mutate(self, individual):
        genes = individual.genes

        for i in range(len(genes)):
            if random.random() < self.mutation_rate:
                mutation_type = random.choice(["entry", "turn", "swap"])
                if mutation_type == "entry":
                    genes[i].entry = random.randint(0, self.garden.perimeter_size - 1)

                elif mutation_type == "turn":
                    genes[i].turn_pref = 1 - genes[i].turn_pref

                elif mutation_type == "swap":
                    j = random.randint(0, len(genes) - 1)
                    genes[i], genes[j] = genes[j], genes[i]

        return individual

    def select_tournament(self, population, tournament_size=3):
        candidates = random.sample(population, tournament_size)
        winner = max(candidates, key=lambda index: index.fitness)
        return copy.deepcopy(winner)

    def select_parent(self, population, method="roulette"):
        if method == "tournament":
            return self.select_tournament(population)
        return self.select_roulette(population)

    def run(self, selection_method="roulette"):
        population = self.initialize_population()

        best_history = []
        avg_history = []

        print(f"\n!\t Zaciname Evoluciu ({selection_method.upper()}) \t!")
        for gen in range(self.generations):
            for index in population:
                index.fitness, index.grid, index.trapped = self.garden.simulate(index.get_chromosome_tuples())

            population.sort(key=lambda index: (index.fitness, not index.trapped), reverse=True)

            best_ind = population[0]
            avg_fitness = sum(ind.fitness for ind in population) / len(population)

            best_history.append(best_ind.fitness)
            avg_history.append(avg_fitness)


            if gen % 10 == 0 or (best_ind.fitness == self.garden.max_fitness and not best_ind.trapped):
                print(f"Gen {gen:3d} | Najlepsy fitness: {best_ind.fitness:3d}/{self.garden.max_fitness} | Priemer {avg_fitness:5.1f}")

            if best_ind.fitness == self.garden.max_fitness and not best_ind.trapped:
                print(f"\n \t Nasli sme 100% riesenie v Generacii {gen}!")
                break

            new_population = []

            for i in range(self.elitism_count):
                new_population.append(copy.deepcopy(population[i]))

            while len(new_population) < self.pop_size:
                parent1 = self.select_parent(population, selection_method)
                parent2 = self.select_parent(population, selection_method)

                child1, child2 = self.crossover(parent1, parent2)

                child1 = self.mutate(child1)
                child2 = self.mutate(child2)

                new_population.append(child1)
                if len(new_population) < self.pop_size:
                    new_population.append(child2)

            population = new_population

        return {
            "best_individual": best_ind,
            "best_fitness": best_ind.fitness,
            "best_grid": best_ind.grid,
            "best_history": best_history,
            "avg_history": avg_history,
            "best_trapped": best_ind.trapped,
            "success": best_ind.fitness == self.garden.max_fitness and not best_ind.trapped,
        }
