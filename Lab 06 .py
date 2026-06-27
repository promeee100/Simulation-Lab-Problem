import math
import matplotlib.pyplot as plt

# Function to calculate Poisson PMF
def poisson_pmf(lam, x):
    return (math.exp(-lam) * (lam ** x)) / math.factorial(x)

# Part 1: Probability from 0 to 10 calls
lam = 5
calls = list(range(11))
probabilities = []

print("Poisson Distribution (λ = 5)\n")

for x in calls:
    p = poisson_pmf(lam, x)
    probabilities.append(p)
    print(f"P(X={x}) = {p:.6f}")

# Graph for λ=5
plt.figure(figsize=(8,4))
plt.bar(calls, probabilities)
plt.title("Poisson PMF (λ = 5 calls/hour)")
plt.xlabel("Number of Calls")
plt.ylabel("Probability")
plt.show()

# λ = 10
lam1 = 10
x1 = list(range(0, 26))
p1 = [poisson_pmf(lam1, x) for x in x1]

plt.figure(figsize=(8,4))
plt.bar(x1, p1)
plt.title("Poisson PMF (λ = 10 calls/hour)")
plt.xlabel("Number of Calls")
plt.ylabel("Probability")
plt.show()

# λ = 15
lam2 = 15
x2 = list(range(0, 31))
p2 = [poisson_pmf(lam2, x) for x in x2]

plt.figure(figsize=(8,4))
plt.bar(x2, p2)
plt.title("Poisson PMF (λ = 15 calls/hour)")
plt.xlabel("Number of Calls")
plt.ylabel("Probability")
plt.show()