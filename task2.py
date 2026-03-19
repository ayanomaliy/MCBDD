import numpy as np
import matplotlib.pyplot as plt

sensitivity = 0.99

specificities = [0.99, 0.999, 0.9999, 0.99999]

prevalences = np.linspace(0.00001, 0.5, 2000)

def prob_infected_given_positive(prevalence, sensitivity, specificity):
    false_positive_rate = 1 - specificity
    return (sensitivity * prevalence) / (
        sensitivity * prevalence + false_positive_rate * (1 - prevalence)
    )

plt.figure(figsize=(10, 6))

for specificity in specificities:
    posterior = prob_infected_given_positive(prevalences, sensitivity, specificity)
    plt.plot(prevalences * 100, posterior * 100, label=f"Specificity = {specificity*100:.3f}%")


plt.xlabel("Infection prevalence in population (%)")
plt.ylabel("P(infected | positive test) (%)")
plt.title("Probability that Fred is infected after a positive test")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()

prevalence = 0.05
specificity = 0.99
population = 100_000

infected = int(population * prevalence)
not_infected = population - infected

true_positives = int(round(infected * sensitivity))
false_positives = int(round(not_infected * (1 - specificity)))

posterior_integer = true_positives / (true_positives + false_positives)
posterior_formula = prob_infected_given_positive(prevalence, sensitivity, specificity)


print("Integer check with 100,000 people")
print(f"Infected: {infected}")
print(f"Not infected: {not_infected}")
print(f"True positives: {true_positives}")
print(f"False positives: {false_positives}")
print(f"P(infected | positive) from integers = {posterior_integer:.6f} = {posterior_integer*100:.2f}%")
print(f"P(infected | positive) from formula  = {posterior_formula:.6f} = {posterior_formula*100:.2f}%")