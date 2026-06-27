import random
import math


def exponential(mean):
    u = random.random()
    return -mean * math.log(u)


def mm1_simulation(mean_interarrival, mean_service, max_customers):
    clock = 0.0
    server_busy = False

    next_arrival = exponential(mean_interarrival)
    next_departure = float('inf')

    queue = []

    total_delay = 0.0
    num_served = 0
    area_num_in_queue = 0.0
    area_server_status = 0.0
    last_event_time = 0.0

    while num_served < max_customers:

        if next_arrival < next_departure:
            clock = next_arrival
            event = "arrival"
        else:
            clock = next_departure
            event = "departure"


        time_since_last_event = clock - last_event_time
        area_num_in_queue += len(queue) * time_since_last_event
        area_server_status += (1 if server_busy else 0) * time_since_last_event
        last_event_time = clock

        if event == "arrival":

            next_arrival = clock + exponential(mean_interarrival)

            if not server_busy:
                server_busy = True
                next_departure = clock + exponential(mean_service)
            else:
                queue.append(clock)

        else:
            num_served += 1

            if len(queue) == 0:
                server_busy = False
                next_departure = float('inf')
            else:
                arrival_time = queue.pop(0)
                delay = clock - arrival_time
                total_delay += delay
                next_departure = clock + exponential(mean_service)

    avg_delay = total_delay / max_customers
    avg_num_in_queue = area_num_in_queue / clock
    server_utilization = area_server_status / clock
    simulation_time = clock

    return avg_delay, avg_num_in_queue, server_utilization, simulation_time



mean_interarrival = float(input("Enter Mean Inter-arrival Time: "))
mean_service = float(input("Enter Mean Service Time: "))
max_customers = int(input("Enter Maximum Number of Customers: "))

results = mm1_simulation(mean_interarrival, mean_service, max_customers)

print("\nSimulation Results:")
print(f"Average Delay in Queue: {results[0]:.4f}")
print(f"Average Number in Queue: {results[1]:.4f}")
print(f"Server Utilization: {results[2]:.4f}")
print(f"Time Simulation Ended: {results[3]:.4f}")
