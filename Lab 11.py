#  (LCG)

def lcg(seed, a, c, m, n):
    x = seed

    for i in range(n):
        x = (a * x + c) % m
        random_num = x / m
        print(f"Random {i+1}: {random_num:.4f}")


# Parameters
seed = 7
a = 5
c = 3
m = 16
n = 10   # how many random numbers

lcg(seed, a, c, m, n)