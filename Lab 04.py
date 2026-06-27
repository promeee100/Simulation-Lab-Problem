

# Probability of success (chip works)
p = 0.85

# Probability of failure (defect)
q = 1 - p

# Mean (Expected Value)
mean = p

# Variance
variance = p * (1 - p)

# Output
print("Bernoulli Distribution - Quality Control Test")

print("X = 1 -> Success (Chip works)")
print("X = 0 -> Failure (Chip defective)")

print("\nProbability of defect P(X=0):", q)
print("Expected Value E[X]:", mean)
print("Variance Var(X):", variance)