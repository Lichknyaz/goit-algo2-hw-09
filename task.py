import random
import math

# Визначення функції Сфери
def sphere_function(x):
    return sum(xi ** 2 for xi in x)


def get_neighbors(current, bounds, step_size=0.1):
    neighbors = []
    for i in range(len(current)):
        for direction in [-step_size, step_size]:
            neighbor = current[:]
            neighbor[i] += direction
            neighbor[i] = max(bounds[i][0], min(bounds[i][1], neighbor[i]))
            neighbors.append(neighbor)
    return neighbors

# Hill Climbing
def hill_climbing(func, bounds, iterations=1000, epsilon=1e-6, step_size=0.1):
    current = [random.uniform(b[0], b[1]) for b in bounds]
    current_value = func(current)

    for _ in range(iterations):
        neighbors = get_neighbors(current, bounds, step_size)

        next_point = None
        next_value = float('inf')

        for neighbor in neighbors:
            value = func(neighbor)
            if value < next_value:
                next_point = neighbor
                next_value = value

        if next_value >= current_value or abs(current_value - next_value) < epsilon:
            break

        current, current_value = next_point, next_value

    return current, current_value

# Random Local Search
def get_random_neighbor(current, bounds, step_size=0.5):
    neighbor = []
    for i in range(len(current)):
        delta = random.uniform(-step_size, step_size)
        new_val = current[i] + delta
        new_val = max(bounds[i][0], min(bounds[i][1], new_val))
        neighbor.append(new_val)
    return neighbor

def random_local_search(func, bounds, iterations=1000, step_size=0.5, probability=0.2):
    current_point = [random.uniform(b[0], b[1]) for b in bounds]
    current_value = func(current_point)

    for _ in range(iterations):
        new_point = get_random_neighbor(current_point, bounds, step_size)
        new_value = func(new_point)

        if new_value < current_value or random.random() < probability:
            if abs(current_value - new_value) < 1e-6:
                break
            current_point, current_value = new_point, new_value

    return current_point, current_value

# Simulated Annealing
def simulated_annealing(func, bounds, iterations=1000, temp=1000, cooling_rate=0.95, epsilon=1e-6):
    def generate_neighbor(solution):
        neighbor = []
        for i in range(len(solution)):
            new_val = solution[i] + random.uniform(-1, 1)
            new_val = max(bounds[i][0], min(bounds[i][1], new_val))
            neighbor.append(new_val)
        return neighbor

    current_solution = [random.uniform(b[0], b[1]) for b in bounds]
    current_energy = func(current_solution)

    for _ in range(iterations):
        if temp < epsilon:
            break

        new_solution = generate_neighbor(current_solution)
        new_energy = func(new_solution)
        delta_energy = new_energy - current_energy

        if delta_energy < 0 or random.random() < math.exp(-delta_energy / temp):
            current_solution = new_solution
            current_energy = new_energy

        temp *= cooling_rate

    return current_solution, current_energy


if __name__ == "__main__":
    # Межі для функції
    bounds = [(-5, 5), (-5, 5)]

    # Виконання алгоритмів
    print("Hill Climbing:")
    hc_solution, hc_value = hill_climbing(sphere_function, bounds)
    print("Розв'язок:", hc_solution, "Значення:", hc_value)

    print("\nRandom Local Search:")
    rls_solution, rls_value = random_local_search(sphere_function, bounds)
    print("Розв'язок:", rls_solution, "Значення:", rls_value)

    print("\nSimulated Annealing:")
    sa_solution, sa_value = simulated_annealing(sphere_function, bounds)
    print("Розв'язок:", sa_solution, "Значення:", sa_value)
