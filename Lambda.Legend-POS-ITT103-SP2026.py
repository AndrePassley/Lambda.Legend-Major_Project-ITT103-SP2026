"""
ITT103 Major Project - Spring 2026
Point of Sale (POS) System
Lambda Legend (Andre Passley - 20232857)
"""


store_name = "Best Buy Retail Store"
sales_tax_rate = 0.10
discount_rate = 0.05
discount_threshold = 5000.00
low_stock_threshold = 5


# Product catalogue using a list of dictionaries
products = {
    "Bleach": {"price": 350.00, "stock": 12},
    "Bread": {"price": 500.00, "stock": 20},
    "Butter": {"price": 750.00, "stock": 15},
    "Cooking Oil": {"price": 800.00, "stock": 10},
    "Chicken": {"price": 950.00, "stock": 18},
    "Eggs": {"price": 250.00, "stock": 9},
    "Flour": {"price": 150.00, "stock": 6},
    "Juice": {"price": 200.00, "stock": 14},
    "Milk": {"price": 280.00, "stock": 9},
    "Rice": {"price": 150.00, "stock": 12},
    "Soap": {"price": 300.00, "stock": 7},
    "Toilet Paper": {"price": 100.00, "stock": 6},
    "Toothpaste": {"price": 250.00, "stock": 20},
}


# Accepts only a valid whole number from the user
def get_int(prompt, minimum = 0):
    while True:
        try:
            number = int(input(prompt))
            if number < minimum:
                print(f"Enter a number greater than or equal to {minimum}.")
            else:
                return number
        except ValueError:
            print("Error! Please enter a valid whole number.")


# Accepts only a valid real number/float from the user
def get_float(prompt, minimum = 0.00):
    while True:
        try:
            number = float(input(prompt))
            if number < minimum:
                print(f"Enter a number greater than or equal to {minimum}.")
            else:
                return number
        except ValueError:
            print("Error! Please enter a valid number.")


# Allows the user to enter a product name in any case. Example: eggs, Eggs, EGGS
def get_product(user_input):
    for product_name in products:
        if product_name.lower() == user_input.lower():
            return product_name
    return None


# Pauses the program until the user presses the Enter key
def pause(message="\nPress Enter to continue..."):
    input(message)


# Pauses the program unit the user presses the Enter or 0 key
def pause_submenu():
    choice = input("\nPress Enter to continue, or 0 to return to the main menu: ").strip()
    return choice == "0"


# Displays products that are below the Low Stock Threshold
def display_low_stock():
    low_stock = []

    for name, details in products.items():
        if details["stock"] < low_stock_threshold:
            low_stock.append((name, details["stock"]))

    if low_stock:
        print("\nLOW STOCK ALERT!")
        print("~" * 70)
        for name, stock in low_stock:
            print(f"{name} is low in stock. Quantity remaining: {stock}")
        print("~" * 70)


# Calculates the subtotal of the Shopping Cart
def get_subtotal(cart):
    subtotal = 0.0

    for name, quantity in cart.items():
        subtotal += products[name]["price"] * quantity

    return subtotal


# Displays the Main Menu
def display_main_menu():
    print("\n" + "~" * 70)
    print(f"{store_name} - POS SYSTEM")
    print("~" * 70)
    print("1. View Products / Add to Cart")
    print("2. View Cart / Remove from Cart")
    print("3. Checkout")
    print("4. Cancel Transaction")
    print("~" * 70)


# Displays the Products Catalogue
def display_products():
    print("\nAVAILABLE PRODUCTS")
    print("~" * 70)
    print(f"{'Product':20}{'Price ($)':>15}{'Stock':>15}")
    print("~" * 70)

    for name, details in products.items():
        print(f"{name:20}{details['price']:>15.2f}{details['stock']:>15}")

    print("~" * 70)


# Allows the user to add products to the Shopping Cart
def add_to_cart(cart):
    while True:
        print("\n" + "~" * 70)
        print("VIEW PRODUCTS / ADD TO CART")
        print("~" * 70)
        display_products()
        print("Enter the name of a product to add it to the Shopping Cart.")
        print("Enter 0 to return to the main menu.")
        print("~" * 70)

        product_input = input("Enter product name: ").strip()

        if product_input == "0":
            break

        product_name = get_product(product_input)

        if product_name is None:
            print("Product not found.")
            if pause_submenu():
                break
            continue

        print("Enter 0 to cancel.")
        quantity = get_int("Enter quantity to add: ", 0)

        if quantity == 0:
            print("No product was added.")
            if pause_submenu():
                break
            continue

        current_quantity = 0
        if product_name in cart:
            current_quantity = cart[product_name]

        available_stock = products[product_name]["stock"] - current_quantity

        if quantity > available_stock:
            print(f"Not enough stock. Only {available_stock} unit(s) available.")
        else:
            cart[product_name] = current_quantity + quantity
            print(f"{quantity} x {product_name} added to cart.")

        if pause_submenu():
            break


# Displays all items currently in the Shopping Cart
def display_cart(cart):
    print("\nSHOPPING CART")
    print("~" * 70)

    if not cart:
        print("Shopping cart is empty.")
        print("~" * 70)
        return

    print(f"{'Product':20}{'Qty':>10}{'Unit Price':>20}{'Line Total':>20}")
    print("~" * 70)

    for name, quantity in cart.items():
        unit_price = products[name]["price"]
        line_total = unit_price * quantity
        print(f"{name:20}{quantity:>10}{unit_price:>20.2f}{line_total:>20.2f}")

    subtotal = get_subtotal(cart)
    print("~" * 70)
    print(f"{'Subtotal':>50}{subtotal:>20.2f}")
    print("~" * 70)


# Allows the user to remove products from the Shopping Cart
def remove_from_cart(cart):
    while True:
        print("\n" + "~" * 70)
        print("VIEW CART / REMOVE FROM CART")
        print("~" * 70)
        display_cart(cart)

        if not cart:
            choice = input("Enter 0 to return to the main menu: ").strip()
            if choice == "0":
                break
            continue

        print("Enter the product name to remove it from the cart.")
        print("Enter 0 to return to the main menu.")
        print("~" * 70)

        product_input = input("Enter product name: ").strip()

        if product_input == "0":
            break

        product_name = get_product(product_input)

        if product_name is None or product_name not in cart:
            print("Product is not in the Shopping Cart.")
            if pause_submenu():
                break
            continue

        print("Enter 0 to cancel.")
        quantity = get_int("Enter quantity to remove: ", 0)

        if quantity == 0:
            print("No product was removed.")
            if pause_submenu():
                break
            continue

        if quantity >= cart[product_name]:
            del cart[product_name]
            print(f"{product_name} has been removed from the Shopping Cart.")
        else:
            cart[product_name] -= quantity
            print(f"{quantity} x {product_name} removed from the Shopping Cart.")

        if pause_submenu():
            break


# Displays the Checkout Menu, Process Payments and Print Receipts
def checkout(cart):
    if not cart:
        print("\nShopping cart is empty.")
        pause()
        return False

    subtotal = get_subtotal(cart)

    if subtotal > discount_threshold:
        discount = subtotal * discount_rate
    else:
        discount = 0.0

    discounted_subtotal = subtotal - discount
    sales_tax = discounted_subtotal * sales_tax_rate
    total_due = discounted_subtotal + sales_tax

    print("\nCHECKOUT SUMMARY")
    print("~" * 70)
    print(f"Subtotal:      ${subtotal:.2f}")
    print(f"Discount:      ${discount:.2f}")
    print(f"Sales Tax:     ${sales_tax:.2f}")
    print(f"Total Due:     ${total_due:.2f}")
    print("~" * 70)

    while True:
        amount_paid = get_float("Enter amount received from customer: $", 0.00)

        if amount_paid < total_due:
            balance_owed = total_due - amount_paid
            print(f"Insufficient payment. Customer still owes ${balance_owed:.2f}")
        else:
            change = amount_paid - total_due
            break

    for name, quantity in cart.items():
        products[name]["stock"] -= quantity

    print("\n" + "~" * 70)
    print(f"{store_name:^70}")
    print(f"{'CUSTOMER RECEIPT':^70}")
    print("~" * 70)
    print(f"{'Item':20}{'Qty':>8}{'Unit Price':>18}{'Total':>18}")
    print("~" * 70)

    for name, quantity in cart.items():
        unit_price = products[name]["price"]
        line_total = unit_price * quantity
        print(f"{name:20}{quantity:>8}{unit_price:>18.2f}{line_total:>18.2f}")

    print("~" * 70)
    print(f"{'Subtotal:':>47}{subtotal:>17.2f}")
    print(f"{'Discount:':>47}{discount:>17.2f}")
    print(f"{'Sales Tax (10%):':>47}{sales_tax:>17.2f}")
    print(f"{'Total Due:':>47}{total_due:>17.2f}")
    print(f"{'Amount Paid:':>47}{amount_paid:>17.2f}")
    print(f"{'Change:':>47}{change:>17.2f}")
    print("~" * 70)
    print(f"{'Thank you for shopping with us!':^70}")
    print("~" * 70)

    display_low_stock()
    return True


# Allows the user to start one new transaction
def new_transaction():
    cart = {}

    print("\nStarting a new transaction...")
    display_low_stock()

    while True:
        display_main_menu()
        choice = input("Select an option (1-4): ").strip()

        if choice == "1":
            add_to_cart(cart)
        elif choice == "2":
            remove_from_cart(cart)
        elif choice == "3":
            sale_completed = checkout(cart)
            if sale_completed:
                break
        elif choice == "4":
            cart.clear()
            print("\nTransaction cancelled. Shopping cart cleared.")
            break
        else:
            print("Error!, Select options (1-4): ")


# Starts the POS System and allows the user to start multiple transactions
def main():
    print(f"Welcome to the {store_name} POS System")

    while True:
        new_transaction()
        again = input("\nWould you like to start another transaction? (Y/N): ").strip().lower()

        if again != "y":
            print("Shutting down POS System...")
            print("Goodbye.")
            break


main()