import numpy as np
import matplotlib.pyplot as plt


# Part 1: COVID Wave Problem

mean_days = 100
lam = 1 / mean_days
x = 120

prob = np.exp(-lam * x)

print("Rate (λ):", lam)
print("P(X > 120) =", prob)

# Part 2: Exponential Simulation

rates = [0.5, 1.0, 2.0, 4.0]

plt.figure(figsize=(8, 5))

for rate in rates:
    samples = np.random.exponential(scale=1/rate, size=1000)

    plt.hist(samples, bins=40, density=True, alpha=0.5,
             label=f"λ={rate}")

plt.title("Exponential Distribution Simulation")
plt.xlabel("x")
plt.ylabel("Density")
plt.legend()
plt.show()