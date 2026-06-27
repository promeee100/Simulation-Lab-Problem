inventory = {}

def add_product():
    name = input("Enter product name: ")
    quantity = int(input("Enter quantity: "))

    if name in inventory:
        inventory[name] += quantity
    else:
        inventory[name] = quantity

    print(f"{quantity} {name}(s) added successfully!\n")


def sell_product():
    name = input("Enter product name to sell: ")

    if name in inventory:
        quantity = int(input("Enter quantity to sell: "))

        if inventory[name] >= quantity:
            inventory[name] -= quantity
            print(f"{quantity} {name}(s) sold successfully!")

            if inventory[name] == 0:
                print(f"{name} is now out of stock!")
            elif inventory[name] < 5:
                print(f"Low stock alert! Only {inventory[name]} left.")
        else:
            print("Not enough stock!")
    else:
        print("Product not found!")

    print()


def view_inventory():
    if not inventory:
        print("Inventory is empty.\n")
    else:
        print("\nCurrent Inventory:")
        for product, qty in inventory.items():
            print(f"{product}: {qty}")
        print()


while True:
    print("===== Inventory Management System =====")
    print("1. Add Product")
    print("2. Sell Product")
    print("3. View Inventory")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == '1':
        add_product()
    elif choice == '2':
        sell_product()
    elif choice == '3':
        view_inventory()
    elif choice == '4':
        print("Exiting program...")
        break
    else:
        print("Invalid choice!\n")