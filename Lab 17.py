import random

num_atms = 3
num_customers = 50

atm_free_times = [0] * num_atms   # each ATM available time
queue_length = 0
max_queue = 0
current_time = 0

for customer in range(num_customers):
    # Random arrival
    current_time += random.randint(1, 4)

    # Check free ATMs
    free_found = False
    for i in range(num_atms):
        if atm_free_times[i] <= current_time:
            service_time = random.randint(2, 6)
            atm_free_times[i] = current_time + service_time
            free_found = True
            break

    if not free_found:
        queue_length += 1
        if queue_length > max_queue:
            max_queue = queue_length

        # Serve next queued customer when earliest ATM is free
        earliest = min(range(num_atms), key=lambda x: atm_free_times[x])
        service_time = random.randint(2, 6)
        atm_free_times[earliest] += service_time
        queue_length -= 1

print("Total Customers:", num_customers)
print("ATM Machines:", num_atms)
print("Maximum Queue Length:", max_queue)