import math

# Parameters
n = 15
p = 0.90
q = 1 - p
x = 13

# Exact probability using Binomial formula
prob = math.comb(n, x) * (p ** x) * (q ** (n - x))

# Mean and Variance
mean = n * p
variance = n * p * q

# Example data
data = [14, 13, 15, 12, 14]
sample_mean = sum(data) / len(data)

# Output
print("Network Packet Delivery Analysis")
print("n =", n)
print("p =", p)
print("q =", q)

print("\nP(X=13) =", prob)
print("Mean =", mean)
print("Variance =", variance)

print("\nSample Mean =", sample_mean)
print("Difference =", sample_mean - mean)