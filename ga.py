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

    def get_chromosome_tuples(self):
        return [g.to_tuple() for g in self.genes]

class GeneticAlgorithm:
    def __init__(self, garden, pop_size=100, generations=200, mutation_rate=0.08, crossover_rate=0.85, elitism_count=2):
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