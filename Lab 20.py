import math
import statistics

data = [3.2, 4.3, 5.1, 4.2, 4.6]
n = len(data)

mean = statistics.mean(data)
variance = statistics.variance(data)
std = math.sqrt(variance)
se = std / math.sqrt(n)

t = 2.776  # df=4, 95% CI
margin = t * se

lower = mean - margin
upper = mean + margin

h = 0.5
required_n = math.ceil(((t * std) / h) ** 2)

print("Mean =", mean)
print("Variance =", variance)
print("Standard Error =", se)
print("95% CI =", (lower, upper))
print("Required replications =", required_n)