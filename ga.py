import random
import copy

class Gene:
    # Jeden tah mnicha, teda parametre su index vstupu a preferencia odbocenia
    def __init__(self, entry: int, turn_pref):
        self.entry = entry # 0 az 43 pre povodny 
        self.turn_pref = turn_pref # 0 vlavo, 1 vpravo

    def to_tuple(self):
        # Vrati dvojicu pre simulator
        return (self.entry, self.turn_pref)

    def __repr__(self):
        direction = "L" if self.turn_pref == 0 else "R"
        return f"({self.entry}, {direction})"

class Individual:
    # Jeden mnih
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
        # Vytvorenie randomneho genu
        entry = random.randint(0, self.garden.perimeter_size - 1) 
        turn_pref = random.randint(0, 1)
        return Gene(entry, turn_pref)

    def create_random_individual(self):
        # Vytvorenie jednotlivca
        genes = [self.create_random_gene() for gen in range(self.garden.max_genes)]
        return Individual(genes)

    def initialize_population(self):
        # Vytvorenie startovacej populacii - 100 nahodnych jednotlivcov
        return [self.create_random_individual() for i in range(self.pop_size)]

    def select_roulette(self, population):
        # ruletovy algoritmus(cim vyssi fitness, tym vacsiu sancu jednotlivec dostane)
        Sum = sum(ind.fitness for ind in population)

        # ked sum je 0, znamena to, ze kazdy jednotlivec nepohrabal ani jedno policko a nevieme si teda vybrat to v rulete, pretoze nemame z coho
        # teda vratime nahodneho jednotlivca 
        if Sum == 0:
            return copy.deepcopy(random.choice(population))

        #v inom pripade ideme podla algoritmusu
        r = random.uniform(0, Sum)

        s = 0
        for ind in population:
            s += ind.fitness
            # ked s > r, zastavit sa a vratit chromozom, pretoze to je presne to, co hladame
            if s > r:
                return copy.deepcopy(ind)
        # zriedka sa stava, ale ked sa stane to, ze nenajdeme nic, vratime posledneho jednotlivca populacii
        return copy.deepcopy(population[-1])

    def crossover(self, parent1, parent2):
        # Vezme si dvoch rodicov, nahodne urci bod delenia, ktory rozdeli obidva
        # 15 percent na to, aby jednotlivec presiel bez krizenia
        if random.random() > self.crossover_rate:
            return copy.deepcopy(parent1), copy.deepcopy(parent2)
        # Nahodne si zvolime bod delenia
        point = random.randint(1, len(parent1.genes) - 1)

        # Dieta 1 zoberie od 1 rodicia geny do pointu, ine od 2
        child1_genes = copy.deepcopy(parent1.genes[:point] + parent2.genes[point:])
        # Dieta 2 naopak
        child2_genes = copy.deepcopy(parent2.genes[:point] + parent1.genes[point:])

        return Individual(child1_genes), Individual(child2_genes)

    def mutate(self, individual):
        # Mutacia, pre kazdy gen s pravdepodobnostou 8 % urobi zmenu
        genes = individual.genes

        for i in range(len(genes)):
            if random.random() < self.mutation_rate:
                # vyberieme nahodne typ mutacii, teda od toho zavisi co presne budeme menit
                mutation_type = random.choice(["entry", "turn", "swap"])
                if mutation_type == "entry":
                    # Menime vchod genu
                    genes[i].entry = random.randint(0, self.garden.perimeter_size - 1)

                elif mutation_type == "turn":
                    # Invertujeme preferenciu odbocenia
                    genes[i].turn_pref = 1 - genes[i].turn_pref

                elif mutation_type == "swap":
                    # Vymenime poradie dvoch tahov navzajom
                    j = random.randint(0, len(genes) - 1)
                    genes[i], genes[j] = genes[j], genes[i]

        return individual

    def select_tournament(self, population, tournament_size=3):
        # vyberieme troch kandidatov
        candidates = random.sample(population, tournament_size)
        # najdeme vitaza turnaja
        # neporovnavame samotne objeklty, porovnavame ich podla fitnesu
        winner = max(candidates, key=lambda index: index.fitness)
        return copy.deepcopy(winner)

    def select_parent(self, population, method="roulette"):
        # Pomocna metoda na vyber algoritmu(pohodlnost)
        if method == "tournament":
            return self.select_tournament(population)
        return self.select_roulette(population)

    def run(self, selection_method="roulette"):
        # ako povodny som nechal roulettem, pretoze ten sa mi viac paci
        population = self.initialize_population()

        #najlepsiy fitness kazdej generacii
        best_history = []
        #priemerny fitness kazdej generacii
        avg_history = []

        print(f"\n!\t Zaciname Evoluciu ({selection_method.upper()}) \t!")
        for gen in range(self.generations):
            # Ohodnotime vsetkych jednotlivcov v simulatore
            for index in population:
                index.fitness, index.grid, index.trapped = self.garden.simulate(index.get_chromosome_tuples())

            #zoradime populaciu od najlepsieho po najhorsi
            population.sort(key=lambda index: (index.fitness, not index.trapped), reverse=True)

            best_ind = population[0]
            avg_fitness = sum(ind.fitness for ind in population) / len(population)

            best_history.append(best_ind.fitness)
            avg_history.append(avg_fitness)

            # vypiseme priebeh bud pre kazdych 10 generacii alebo 100 % ak nie sa zasekol

            if gen % 10 == 0 or (best_ind.fitness == self.garden.max_fitness and not best_ind.trapped):
                print(f"Gen {gen:3d} | Najlepsy fitness: {best_ind.fitness:3d}/{self.garden.max_fitness} | Priemer {avg_fitness:5.1f}")

            # ak sme nasli 100% riesenie, koncime skor
            if best_ind.fitness == self.garden.max_fitness and not best_ind.trapped:
                print(f"\n \t Nasli sme 100% riesenie v Generacii {gen}!")
                break

            # tvorba novej generacie pre nasledujuci cyklus
            new_population = []

            # Dvoch najlepsich jedincov skopirujeme bez zmeny(elitarstvo)
            # predtym sme to nastavili tak, ze najlepsi fitness bude na zaciatku
            for i in range(self.elitism_count):
                new_population.append(copy.deepcopy(population[i]))

            # zvysok pomocou vyberu, krizenia a mutacie
            while len(new_population) < self.pop_size:
                parent1 = self.select_parent(population, selection_method)
                parent2 = self.select_parent(population, selection_method)

                #krizenie
                child1, child2 = self.crossover(parent1, parent2)

                #mutacia 
                child1 = self.mutate(child1)
                child2 = self.mutate(child2)

                new_population.append(child1)
                # 2. druhe dieta pridame len vtedy, ak je v populacii este volne miesto (ochrana pre pripad neparneho poctu)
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
