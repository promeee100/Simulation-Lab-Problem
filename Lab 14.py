#  Debugging and Traceability (Verification)

from collections import deque

# Event list (time, event type, customer)
events = [
    (1, "ARRIVAL", "C1"),
    (2, "ARRIVAL", "C2"),
    (4, "DEPARTURE", "C1"),
    (5, "ARRIVAL", "C3"),
    (6, "DEPARTURE", "C2"),
    (8, "DEPARTURE", "C3")
]

queue = deque()
server_busy = False
current_customer = None

print("Time | Event      | Queue        | Server Status")
print("-" * 55)

for time, event, customer in events:

    if event == "ARRIVAL":
        if not server_busy:
            server_busy = True
            current_customer = customer
        else:
            queue.append(customer)

    elif event == "DEPARTURE":
        if current_customer == customer:
            if queue:
                current_customer = queue.popleft()
                server_busy = True
            else:
                current_customer = None
                server_busy = False

    status = f"Busy({current_customer})" if server_busy else "Idle"
    print(f"{time:<4} | {event:<10} | {list(queue)!s:<12} | {status}")