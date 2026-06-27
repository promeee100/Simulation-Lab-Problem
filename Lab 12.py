import random
import math

def inverse_transform(lambda_value, n):
    for i in range(n):
        u = random.random()   # Uniform(0,1)
        x = -math.log(1 - u) / lambda_value
        print(f"Variate {i+1}: {x:.4f}")


# Parameters
lambda_value = 0.5
n = 10   # Number of random variates

inverse_transform(lambda_value, n)