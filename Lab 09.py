import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

# Raw dataset
data = np.array([
    2.1, 3.5, 4.0, 1.8, 5.2, 3.9, 2.7, 4.8, 6.0, 3.1,
    2.9, 4.4, 5.8, 3.3, 2.5, 6.2, 4.9, 3.8, 5.1, 2.2
])

# -----------------------------
# Fit distributions using MLE
# -----------------------------
normal_params = stats.norm.fit(data)
weibull_params = stats.weibull_min.fit(data)
lognormal_params = stats.lognorm.fit(data)

print("Normal Distribution Parameters:")
print("Mean =", normal_params[0], "Std =", normal_params[1])

print("\nWeibull Parameters:")
print("Shape =", weibull_params[0], "Loc =", weibull_params[1], "Scale =", weibull_params[2])

print("\nLognormal Parameters:")
print("Shape =", lognormal_params[0], "Loc =", lognormal_params[1], "Scale =", lognormal_params[2])

# -----------------------------
# Q-Q Plot for Normal
# -----------------------------
plt.figure(figsize=(5,4))
stats.probplot(data, dist="norm", plot=plt)
plt.title("Q-Q Plot: Normal Distribution")
plt.show()

# -----------------------------
# Q-Q Plot for Weibull
# -----------------------------
sorted_data = np.sort(data)
p = (np.arange(1, len(data)+1)-0.5)/len(data)

weibull_theoretical = stats.weibull_min.ppf(p, *weibull_params)

plt.figure(figsize=(5,4))
plt.scatter(weibull_theoretical, sorted_data)
plt.plot(weibull_theoretical, weibull_theoretical)
plt.title("Q-Q Plot: Weibull")
plt.xlabel("Theoretical Quantiles")
plt.ylabel("Sample Quantiles")
plt.show()

# -----------------------------
# Q-Q Plot for Lognormal
# -----------------------------
log_theoretical = stats.lognorm.ppf(p, *lognormal_params)

plt.figure(figsize=(5,4))
plt.scatter(log_theoretical, sorted_data)
plt.plot(log_theoretical, log_theoretical)
plt.title("Q-Q Plot: Lognormal")
plt.xlabel("Theoretical Quantiles")
plt.ylabel("Sample Quantiles")
plt.show()