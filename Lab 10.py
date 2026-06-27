import numpy as np

# Parameters
num_machines = 5
simulation_time = 1000   # total hours
breakdown_rate = 0.05    # lambda
weibull_shape = 2        # k
repair_scale = 4         # lambda for repair
production_rate = 10     # units per hour per machine

total_downtime = 0
total_production = 0

for machine in range(num_machines):
    current_time = 0
    machine_downtime = 0

    while current_time < simulation_time:
        # Time until next breakdown (Exponential)
        working_time = np.random.exponential(1 / breakdown_rate)

        if current_time + working_time > simulation_time:
            total_production += (simulation_time - current_time) * production_rate
            break

        total_production += working_time * production_rate
        current_time += working_time

        # Repair time (Weibull)
        repair_time = np.random.weibull(weibull_shape) * repair_scale

        machine_downtime += repair_time
        current_time += repair_time

    total_downtime += machine_downtime

# Results
system_capacity = num_machines * simulation_time * production_rate
throughput = (total_production / system_capacity) * 100

print("Total Downtime:", round(total_downtime, 2), "hours")
print("Total Production:", round(total_production, 2), "units")
print("System Throughput:", round(throughput, 2), "%")