#Practical 10b: Create Two Classes: City and Fitness using Genetic Algorithm

import numpy as np
import random
import operator
import pandas as pd
import matplotlib.pyplot as plt

class City:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def distance(self, city):
        xDist = abs(self.x - city.x)
        yDist = abs(self.y - city.y)
        return np.sqrt((xDist ** 2) + (yDist ** 2))

    def __repr__(self):
        return f"({self.x},{self.y})"

class Fitness:
    def __init__(self, route):
        self.route = route
        self.distance = 0
        self.fitness = 0.0

    def routeDistance(self):
        if self.distance == 0:
            pathDistance = 0
            for i in range(len(self.route)):
                fromCity = self.route[i]
                toCity = self.route[(i + 1) % len(self.route)]  # Loop back to the starting city
                pathDistance += fromCity.distance(toCity)
            self.distance = pathDistance
        return self.distance

    def routeFitness(self):
        if self.fitness == 0:
            self.fitness = 1 / float(self.routeDistance())
        return self.fitness

# Helper functions for genetic algorithm
def createRoute(cityList):
    return random.sample(cityList, len(cityList))

def initialPopulation(popSize, cityList):
    population = []
    for _ in range(popSize):
        population.append(createRoute(cityList))
    return population

def rankRoutes(population):
    fitnessResults = {}
    for i in range(len(population)):
        fitnessResults[i] = Fitness(population[i]).routeFitness()
    return sorted(fitnessResults.items(), key=operator.itemgetter(1), reverse=True)

def selection(popRanked, eliteSize):
    selectionResults = []
    df = pd.DataFrame(np.array(popRanked), columns=["Index", "Fitness"])
    df['cum_sum'] = df.Fitness.cumsum()
    df['cum_perc'] = 100 * df.cum_sum / df.Fitness.sum()

    for i in range(eliteSize):
        selectionResults.append(popRanked[i][0])
    for i in range(len(popRanked) - eliteSize):
        pick = 100 * random.random()
        for i in range(len(popRanked)):
            if pick <= df.iat[i, 3]:
                selectionResults.append(popRanked[i][0])
                break
    return selectionResults

def matingPool(population, selectionResults):
    matingpool = []
    for i in range(len(selectionResults)):
        matingpool.append(population[selectionResults[i]])
    return matingpool

def breed(parent1, parent2):
    child = []
    childP1 = []
    childP2 = []

    geneA = int(random.random() * len(parent1))
    geneB = int(random.random() * len(parent1))
    startGene = min(geneA, geneB)
    endGene = max(geneA, geneB)

    for i in range(startGene, endGene):
        childP1.append(parent1[i])

    childP2 = [item for item in parent2 if item not in childP1]

    child = childP1 + childP2
    return child

def breedPopulation(matingpool, eliteSize):
    children = []
    length = len(matingpool) - eliteSize
    pool = random.sample(matingpool, len(matingpool))

    for i in range(eliteSize):
        children.append(matingpool[i])

    for i in range(length):
        child = breed(pool[i], pool[len(matingpool) - i - 1])
        children.append(child)
    return children

def mutate(individual, mutationRate):
    for swapped in range(len(individual)):
        if random.random() < mutationRate:
            swapWith = int(random.random() * len(individual))
            city1 = individual[swapped]
            city2 = individual[swapWith]
            individual[swapped] = city2
            individual[swapWith] = city1
    return individual

def mutatePopulation(population, mutationRate):
    mutatedPop = []
    for ind in range(len(population)):
        mutatedInd = mutate(population[ind], mutationRate)
        mutatedPop.append(mutatedInd)
    return mutatedPop

def nextGeneration(currentGen, eliteSize, mutationRate):
    popRanked = rankRoutes(currentGen)
    selectionResults = selection(popRanked, eliteSize)
    matingpool = matingPool(currentGen, selectionResults)
    children = breedPopulation(matingpool, eliteSize)
    nextGeneration = mutatePopulation(children, mutationRate)
    return nextGeneration

def geneticAlgorithm(cityList, popSize, eliteSize, mutationRate, generations):
    population = initialPopulation(popSize, cityList)
    print(f"Initial distance: {1 / rankRoutes(population)[0][1]:.2f}")

    for i in range(generations):
        population = nextGeneration(population, eliteSize, mutationRate)

    bestRouteIndex = rankRoutes(population)[0][0]
    bestRoute = population[bestRouteIndex]
    print(f"Final distance: {1 / rankRoutes(population)[0][1]:.2f}")
    return bestRoute

def geneticAlgorithmPlot(cityList, popSize, eliteSize, mutationRate, generations):
    population = initialPopulation(popSize, cityList)
    progress = [1 / rankRoutes(population)[0][1]]

    for i in range(generations):
        population = nextGeneration(population, eliteSize, mutationRate)
        progress.append(1 / rankRoutes(population)[0][1])

    plt.plot(progress)
    plt.ylabel('Distance')
    plt.xlabel('Generation')
    plt.show()

if __name__ == '__main__':
    cityList = []
    for i in range(25):
        cityList.append(City(x=int(random.random() * 200), y=int(random.random() * 200)))

    bestRoute = geneticAlgorithm(cityList, popSize=100, eliteSize=20, mutationRate=0.01, generations=500)
    print("Best route found:", bestRoute)

    geneticAlgorithmPlot(cityList, popSize=100, eliteSize=20, mutationRate=0.01, generations=500)
