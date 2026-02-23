# Supermarket Billing System

products = {
    "1": {"name": "Rice", "price": 50},
    "2": {"name": "Sugar", "price": 40},
    "3": {"name": "Milk", "price": 25},
    "4": {"name": "Bread", "price": 30},
    "5": {"name": "Eggs", "price": 6}
}

cart = []

def show_products():
    print("\nAvailable Products:")
    for key, item in products.items():
        print(f"{key}. {item['name']} - ₹{item['price']}")

def add_to_cart():
    show_products()
    choice = input("\nEnter product number: ")

    if choice not in products:
        print("Invalid product!")
        return

    qty = int(input("Enter quantity: "))
    cart.append((products[choice]["name"], products[choice]["price"], qty))
    print("Item added to cart!")

def generate_bill():
    if not cart:
        print("Cart is empty!")
        return

    print("\n------ BILL RECEIPT ------")
    total = 0

    for item in cart:
        name, price, qty = item
        cost = price * qty
        total += cost
        print(f"{name} x{qty} = ₹{cost}")

    print("--------------------------")
    print(f"Total Amount: ₹{total}")

    with open("bill.txt", "a", encoding="utf-8") as file:
        file.write("New Bill\n")
        for item in cart:
            file.write(f"{item[0]} x{item[2]} = ₹{item[1]*item[2]}\n")
        file.write(f"Total: ₹{total}\n\n")


def add_product():
    name = input("Enter product name: ")
    price = float(input("Enter product price: "))

    # Generate new product ID
    new_id = str(len(products) + 1)

    products[new_id] = {"name": name, "price": price}

    print(f"{name} added successfully!")


def main():
    while True:
        print("\n🛒 Supermarket Billing System")
        print("1. View Products")
        print("2. Add to Cart")
        print("3. Generate Bill")
        print("4. Add New Product")   # NEW
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            show_products()
        elif choice == "2":
            add_to_cart()
        elif choice == "3":
            generate_bill()
        elif choice == "4":
            add_product()   # NEW
        elif choice == "5":
            print("Thank you! Visit again.")
            break
        else:
            print("Invalid choice!")


main()
