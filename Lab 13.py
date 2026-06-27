import numpy as np
import matplotlib.pyplot as plt

# Parameters
n = 5000
lambda_value = 0.5

# Step 1: Generate uniform random numbers
u = np.random.rand(n)

# Step 2: Apply inverse transform
x = -np.log(1 - u) / lambda_value

# Step 3: Plot histogram
plt.hist(x, bins=50, density=True, alpha=0.6, label="Generated Data")

# Step 4: Plot theoretical PDF
x_axis = np.linspace(0, max(x), 500)
pdf = lambda_value * np.exp(-lambda_value * x_axis)

plt.plot(x_axis, pdf, linewidth=2, label="Theoretical PDF")

plt.title("Exponential Distribution using Inverse Transform")
plt.xlabel("Random Numbers")
plt.ylabel("Density")
plt.legend()
plt.show()