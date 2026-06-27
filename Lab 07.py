import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm

# --------------------------
# Part 1: Unimodal Curve
# --------------------------
x = np.linspace(0, 200, 500)
y = norm.pdf(x, 100, 20)

plt.figure(figsize=(6,4))
plt.plot(x, y)
plt.title("Unimodal Normal Distribution")
plt.xlabel("Value")
plt.ylabel("Density")
plt.grid()
plt.show()

# --------------------------
# Part 2: Multimodal Curve
# --------------------------
y1 = norm.pdf(x, 70, 10)
y2 = norm.pdf(x, 130, 15)
multi = y1 + y2

plt.figure(figsize=(6,4))
plt.plot(x, multi)
plt.title("Multimodal Distribution")
plt.xlabel("Value")
plt.ylabel("Density")
plt.grid()
plt.show()

# --------------------------
# Part 3: Random Sample
# --------------------------
samples = np.random.normal(100, 20, 200)

plt.figure(figsize=(6,4))
plt.hist(samples, bins=20, density=True)
plt.title("Histogram of 200 Random Samples")
plt.xlabel("Value")
plt.ylabel("Density")
plt.grid()
plt.show()

# --------------------------
# Part 4: Blood Pressure Distribution
# --------------------------
blood_pressure = np.random.normal(80, 20, 200)

plt.figure(figsize=(6,4))
plt.hist(blood_pressure, bins=20, density=True)
plt.title("Diastolic Blood Pressure Distribution")
plt.xlabel("Blood Pressure")
plt.ylabel("Density")
plt.grid()
plt.show()