#Practical 10a: Implement a Simple Genetic Algorithm

import random

POPULATION_SIZE = 100
GENES = '''abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOP
QRSTUVWXYZ 1234567890, .-;:_!"#%&/()=?@${[]}'''
TARGET = "Shivam Chaubey"

class Individual(object):
    def __init__(self, chromosome):
        self.chromosome = chromosome
        self.fitness = self.cal_fitness()

    @classmethod
    def mutated_genes(cls):
        return random.choice(GENES)

    @classmethod
    def create_gnome(cls):
        gnome_len = len(TARGET)
        return [cls.mutated_genes() for _ in range(gnome_len)]

    def mate(self, par2):
        child_chromosome = []
        for gp1, gp2 in zip(self.chromosome, par2.chromosome):
            prob = random.random()
            if prob < 0.45:
                child_chromosome.append(gp1)
            elif prob < 0.90:
                child_chromosome.append(gp2)
            else:
                child_chromosome.append(self.mutated_genes())
        return Individual(child_chromosome)

    def cal_fitness(self):
        global TARGET
        fitness = sum([1 for gs, gt in zip(self.chromosome, TARGET) if gs != gt])
        return fitness

def main():
    generation = 1
    population = [Individual(Individual.create_gnome()) for _ in range(POPULATION_SIZE)]
    
    while True:
        population = sorted(population, key=lambda x: x.fitness)

        if population[0].fitness == 0:
            break

        new_generation = []

        s = int(0.1 * POPULATION_SIZE)
        new_generation.extend(population[:s])

        for _ in range(POPULATION_SIZE - s):
            parent1 = random.choice(population[:50])
            parent2 = random.choice(population[:50])
            child = parent1.mate(parent2)
            new_generation.append(child)

        population = new_generation
        print(f"Generation {generation}: Best Fitness = {population[0].fitness}, String = {''.join(population[0].chromosome)}")
        generation += 1

    print(f"\nTarget reached in generation {generation}: {''.join(population[0].chromosome)}")

if __name__ == '__main__':
    main()
