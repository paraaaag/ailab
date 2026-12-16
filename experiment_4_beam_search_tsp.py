import random

random.seed(7)
cities = ['A', 'B', 'C', 'D', 'E']
dist = [[0, 2, 9, 10, 7],
        [2, 0, 6, 4, 3],
        [9, 6, 0, 8, 5],
        [10, 4, 8, 0, 6],
        [7, 3, 5, 6, 0]]
index = {c: i for i, c in enumerate(cities)}
K = 3
ITERATIONS = 5

def tour_cost(tour):
    total = 0
    for i in range(len(tour)):
        a, b = tour[i], tour[(i + 1) % len(tour)]
        total += dist[index[a]][index[b]]
    return total

def random_tour():
    rest = cities[1:]
    random.shuffle(rest)
    return tuple(['A'] + rest)

def neighbours(tour):
    result = []
    for i in range(1, len(tour)):
        for j in range(i + 1, len(tour)):
            t = list(tour)
            t[i], t[j] = t[j], t[i]
            result.append(tuple(t))
    return result

def show(tour):
    return " -> ".join(tour) + " -> " + tour[0]

beam = set()
while len(beam) < K:
    beam.add(random_tour())
beam = list(beam)

print("Beam width k =", K)
print("Initial tours:")
for t in beam:
    print(" ", show(t), " cost =", tour_cost(t))
print()
print("%-10s %-24s %s" % ("Iteration", "Best Tour", "Best Cost"))
print("-" * 48)

best = min(beam, key=tour_cost)
for it in range(1, ITERATIONS + 1):
    candidates = set(beam)
    for t in beam:
        candidates.update(neighbours(t))
    beam = sorted(candidates, key=tour_cost)[:K]
    if tour_cost(beam[0]) < tour_cost(best):
        best = beam[0]
    print("%-10d %-24s %d" % (it, "".join(beam[0]) + "A", tour_cost(beam[0])))

print("-" * 48)
print("Best tour found :", show(best))
print("Total distance :", tour_cost(best))
