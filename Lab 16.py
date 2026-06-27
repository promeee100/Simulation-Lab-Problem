import random
import statistics

processing_times = []

# Simulate 100 production cycles
for i in range(100):
    # Early stage unstable, later stable
    if i < 20:
        time = random.uniform(8, 15)  # warm-up period
    else:
        time = random.uniform(5, 7)  # steady-state period

    processing_times.append(time)

# Remove warm-up period
warmup = 20
steady_state_data = processing_times[warmup:]

# Calculate steady-state mean
steady_mean = statistics.mean(steady_state_data)

print("Warm-up Period =", warmup, "cycles")
print("Steady-State Mean Time =", round(steady_mean, 2))