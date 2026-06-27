import random

customers = 30
arrival_time = 0

order_free = 0
pay_free = 0
pickup_free = 0

total_order = 0
total_pay = 0
total_pickup = 0

for i in range(customers):
    arrival_time += random.randint(1, 3)

    # Order Stage
    order_time = random.randint(2, 5)
    start_order = max(arrival_time, order_free)
    end_order = start_order + order_time
    order_free = end_order
    total_order += order_time

    # Pay Stage
    pay_time = random.randint(1, 3)
    start_pay = max(end_order, pay_free)
    end_pay = start_pay + pay_time
    pay_free = end_pay
    total_pay += pay_time

    # Pick Up Stage
    pickup_time = random.randint(2, 4)
    start_pickup = max(end_pay, pickup_free)
    end_pickup = start_pickup + pickup_time
    pickup_free = end_pickup
    total_pickup += pickup_time

print("Total Order Time:", total_order)
print("Total Pay Time:", total_pay)
print("Total Pick-up Time:", total_pickup)

# Find bottleneck
if total_order >= total_pay and total_order >= total_pickup:
    bottleneck = "Order Station"
elif total_pay >= total_order and total_pay >= total_pickup:
    bottleneck = "Payment Station"
else:
    bottleneck = "Pick-up Station"

print("System Bottleneck:", bottleneck)