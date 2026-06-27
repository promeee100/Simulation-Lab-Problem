import random
import math
import statistics

# Simple simulation: generate average waiting time for one replication
def run_simulation():
    waiting_times = []

    for i in range(20):  # 20 customers
        wait = random.uniform(2, 10)  # random waiting time
        waiting_times.append(wait)

    avg_wait = sum(waiting_times) / len(waiting_times)
    return avg_wait


replications = 30
results = []

# Run multiple independent replications
for i in range(replications):
    avg_wait = run_simulation()
    results.append(avg_wait)

# Calculate statistics
mean = statistics.mean(results)
std_dev = statistics.stdev(results)

# 95% Confidence Interval
margin_error = 1.96 * (std_dev / math.sqrt(replications))
lower = mean - margin_error
upper = mean + margin_error

print("Average Waiting Times:", results)
print("\nMean =", round(mean, 2))
print("Standard Deviation =", round(std_dev, 2))
print("95% Confidence Interval = (", round(lower, 2), ",", round(upper, 2), ")")