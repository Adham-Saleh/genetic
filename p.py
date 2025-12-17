import numpy as np 


class EightQueens:
    
    
    def __init__(self, population, noOfPopulation): 
        self.noOfPopulation = noOfPopulation
        self.population = population
        self.fitness = None 
        self.bestParent = None

    def __generateOccupiedPositions(self, population):
        positions = []
        
        for idx, pop in enumerate(population):
            positions.append((pop, idx))
        
        return positions

    def __getGeneValidMovePositions(self, initialPosition):
        
        positions = []
        
        for i in range(8):
            if(initialPosition != (initialPosition[0], i)):
                positions.append((initialPosition[0], i))
            if(initialPosition != (i, initialPosition[1])):
                positions.append((i, initialPosition[1]))
        
        startPosition = None
        diff = abs(initialPosition[0] - initialPosition[1])
        
        if(initialPosition[0] < initialPosition[1]):
            startPosition = (0, diff)
        else: 
            startPosition = (diff, 0)
        
        while(startPosition[0] <= 7 and startPosition[1] <= 7):
            if(not (initialPosition == (startPosition[0], startPosition[1]))): 
                positions.append(startPosition)
            startPosition = (startPosition[0]+1, startPosition[1]+1)
        
        if(initialPosition[0] > 7 - initialPosition[1]): 
            startPosition = (initialPosition[0] - (7 - initialPosition[1]) , 7)
        else:
            startPosition = (0, initialPosition[1] + initialPosition[0])
        
        while(startPosition[0] <=7 and startPosition[1] >= 0):
            if(not (initialPosition == (startPosition[0], startPosition[1]))): 
                positions.append(startPosition)
            startPosition = (startPosition[0]+1, startPosition[1]-1)
        
        return positions

    
    def calcFitness(self):
        
        fitness = []
        
        for chromo in self.population:
            
            penalty = 0
            
            occupiedPositions = self.__generateOccupiedPositions(chromo)
            
            for idx, gene in enumerate(chromo):
                
                validPositions = self.__getGeneValidMovePositions((gene, idx))

                for pos in validPositions:
                    if pos in occupiedPositions:
                        penalty += 1
            
            fitness.append(penalty)
        
        self.fitness = max(fitness)
        for i in range(len(fitness)):
            if (fitness[i] == self.fitness):
                self.bestParent = self.population[i]
                break
        
        return fitness

    def selection(self):
        
        fitness = self.calcFitness() 
        maxVal = max(fitness) + 1
        
        
        for i in range(len(fitness)):

            fitness[i] = (-1 * fitness[i] + maxVal) / (maxVal - 1)
        
        fitness = np.array(fitness, dtype=float)
        fitness = fitness / fitness.sum()
        
        selectedIndices = np.random.choice(np.arange(10), size=10, p=fitness)
        
        return self.population[selectedIndices]

    def crossover(self, pc = 0.7):
        
        selected = self.selection()
        
        for i in range(0, len(selected), 2):
            parent1 = selected[i]
            parent2 = selected[i + 1]
            
            prop = np.random.random()
            if(prop < pc):
                point = np.random.randint(1, 8)
                selected[i] = np.concatenate([parent1[:point], parent2[point:]])
                selected[i + 1] = np.concatenate([parent2[:point], parent1[point:]])

        return selected
    
    def mutation(self, pc = 0.7):
        
        parents = self.crossover()
        
        for parent in parents:
            prop = np.random.random()
            
            if(prop < pc):
                point = np.random.randint(8)
                parent[point] = np.random.randint(8)
            
        return parents
#main

NO_OF_GENERATIONS = 20
NO_OF_POP = 10

def generatePopulation(): 
    return  np.random.randint(0, 8, (NO_OF_POP, 8))

population = generatePopulation()

for i in range(NO_OF_GENERATIONS):
    eightQueens = EightQueens(population, NO_OF_POP)
    population = eightQueens.mutation()
    print('Fitness ->', eightQueens.fitness)
    print('Best parent ->', eightQueens.bestParent)
