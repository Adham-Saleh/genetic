import numpy as np

# a + 2b + 3c + 4d - 30 = 0

def init_population(popSize):
    
    population = []
    
    for i in range(popSize):
        chromo = []
        for j in range(4):
            chromo.append(np.random.randint(0, 30))
        population.append(chromo)
    
    return population

def calcObjective(individual):
    a,b,c,d = individual
    return abs((a + 2*b + 3*c + 4*d) - 30)
    
def calcFitness(population):
    totalFitness = 0
    
    fitness = []
    minObj = None
    bestParent = None
    
    for chromo in population:
        obj = calcObjective(chromo)
        
        if(minObj == None or obj < minObj):
            minObj = obj 
            bestParent = chromo

        prop = 1 / (1 + obj)
        fitness.append(prop)
        totalFitness += prop
    
    return {
        "total": totalFitness, 
        "fitness": fitness,
        "obj": minObj, 
        "chromo": bestParent,
    }

def rouletteWheel(totalFitness, fitness):
    
    props = []
    
    for item in fitness:
        props.append(item / totalFitness)
    
    chromos = []
    
    for i in range(1, 7):
        sum = 0
        for j in props[0:i]:
            sum += j

        chromos.append(sum)
        sum = 0
            
    return chromos

def generateProps(popSize = 6):
    
    props = []
    for i in range(popSize):
        props.append(*np.random.random(1))
    
    return props

def selection(pop, total, fitness):
    
    props = generateProps()
    chromos = rouletteWheel(total, fitness)
    
    for i in range(len(chromos)):
        if(props[i] > chromos[i] and props[i] < chromos[i + 1]):
            pop[i] = pop[i+1]
        else: 
            pop[i] = pop[i]
    
    return pop

def crossover(pop, pc = 0.7):
    
    for i in range(0, len(pop), 2):
        parent1 = pop[i]
        parent2 = pop[i+1]
        prop = np.random.random()
        if(prop < pc):
            point = np.random.randint(4)
            pop[i] = [*parent1[:point], *parent2[point:]]
            pop[i+1] = [*parent2[point:], *parent1[:point]]

    return pop

def mutation(pop, mp = 0.7):

    for item in pop:
        prop = np.random.random()
        if(prop < 0.7):
            point = np.random.randint(0,4)
            item[point] = np.random.randint(0,30)
    
    return pop

NO_OF_POP = 6
NO_OF_GEN = 100

population = init_population(6)

bestSols = []

for i in range(NO_OF_GEN):
    
    fitness = calcFitness(population)
    # print('total ->', fitness['total'])
    print('obj ->', fitness['obj'])
    print('parent -->', fitness['chromo'])
    bestSols.append(fitness['obj'])
    # print('fitness ->', fitness['fitness'])
    
    selection(population, fitness['total'], fitness['fitness'])
    cross = crossover(population)
    mutate = mutation(cross)
    population = mutate 

print(min(bestSols))