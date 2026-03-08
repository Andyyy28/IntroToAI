#SOLOMON, RUBY JEAN B.
#BSCS-3A
# Particle Swarm Optimization (PSO)
import random

def pso(objective_function, num_particles=6, iterations=20):

    particles = []
    velocities = []
    personal_best = []
    personal_best_value = []

    # Initialize particles
    for _ in range(num_particles):
        position = random.uniform(-10, 10)
        velocity = random.uniform(-1, 1)

        particles.append(position)
        velocities.append(velocity)

        personal_best.append(position)
        personal_best_value.append(objective_function(position))

    global_best = personal_best[personal_best_value.index(min(personal_best_value))]

    # PSO main loop
    for _ in range(iterations):

        for i in range(num_particles):

            r1 = random.random()
            r2 = random.random()

            velocities[i] = (
                velocities[i]
                + r1 * (personal_best[i] - particles[i])
                + r2 * (global_best - particles[i])
            )

            particles[i] += velocities[i]

            value = objective_function(particles[i])

            if value < personal_best_value[i]:
                personal_best[i] = particles[i]
                personal_best_value[i] = value

        global_best = personal_best[personal_best_value.index(min(personal_best_value))]

    return global_best, objective_function(global_best)


# EXAMPLE 1: Minimize Mathematical Function ----

print("=" * 55)
print("PSO EXAMPLE 1: Minimizing Function f(x) = x^2")
print("=" * 55)

def objective1(x):
    return x**2

best_position, best_value = pso(objective1)

print("Best position:", round(best_position, 4))
print("Minimum value:", round(best_value, 4))


# EXAMPLE 2: Engineering Optimization ----

print("\n" + "=" * 55)
print("PSO EXAMPLE 2: Minimize f(x) = (x-5)^2")
print("=" * 55)

def objective2(x):
    return (x - 5)**2

best_position2, best_value2 = pso(objective2)

print("Best position:", round(best_position2, 4))
print("Minimum value:", round(best_value2, 4))