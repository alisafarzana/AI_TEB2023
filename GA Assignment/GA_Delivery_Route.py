import random

# Distance matrix in kilometres
locations = "ABCDEFG"
distance_matrix = [
    [0, 4, 8, 6, 7, 9, 5],
    [4, 0, 5, 7, 3, 8, 6],
    [8, 5, 0, 4, 6, 3, 7],
    [6, 7, 4, 0, 5, 6, 8],
    [7, 3, 6, 5, 0, 4, 6],
    [9, 8, 3, 6, 4, 0, 5],
    [5, 6, 7, 8, 6, 5, 0]
]
location_index = {name: i for i, name in enumerate(locations)}
delivery_locations = list("BCDEFG")


def route_distance(chromosome):
    # Include both the departure from A and the return to A.
    route = ["A"] + chromosome + ["A"]
    return sum(distance_matrix[location_index[a]][location_index[b]]
               for a, b in zip(route, route[1:]))


def select_parent(population):
    # Tournament selection: choose the shortest of three routes.
    contestants = random.sample(population, 3)
    return min(contestants, key=route_distance)


def crossover(parent1, parent2):
    # Preserve a segment from parent 1 and fill gaps from parent 2.
    start, end = sorted(random.sample(range(len(parent1)), 2))
    child = [None] * len(parent1)
    child[start:end + 1] = parent1[start:end + 1]
    remaining = [location for location in parent2 if location not in child]
    for i in range(len(child)):
        if child[i] is None:
            child[i] = remaining.pop(0)
    return child


def mutate(child, mutation_rate):
    # Swap two delivery locations without introducing duplicates.
    if random.random() < mutation_rate:
        i, j = random.sample(range(len(child)), 2)
        child[i], child[j] = child[j], child[i]
    return child


def run_ga(seed=42, population_size=40, generations=50,
           mutation_rate=0.15, elite_count=2):
    random.seed(seed)

    # Create an initial population of valid random routes.
    population = [random.sample(delivery_locations, len(delivery_locations))
                  for _ in range(population_size)]

    for _ in range(generations):
        population.sort(key=route_distance)

        # Elitism: preserve the best routes unchanged.
        next_population = [route.copy() for route in population[:elite_count]]

        # Generate children until the new population is full.
        while len(next_population) < population_size:
            parent1 = select_parent(population)
            parent2 = select_parent(population)
            child = crossover(parent1, parent2)
            child = mutate(child, mutation_rate)
            next_population.append(child)

        population = next_population

    best = min(population, key=route_distance)
    return ["A"] + best + ["A"], route_distance(best)


if __name__ == "__main__":
    best_route, best_distance = run_ga()
    print("Best route:", " -> ".join(best_route))
    print(f"Total distance: {best_distance} km")
