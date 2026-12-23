# Hasan Artöm Avcı - 20251274 - #
# Orders


class Order:
    order_number = 1

    def __init__(self, cart, invoice):
        if cart.items == {}:
            raise ValueError("The cart is empty.")

        self.order_id = "ORD" + str(Order.order_number)
        Order.order_number += 1

        self.status = "Pending"
        self.items = {}
        self.inventory = cart.inventory

        # Save the products and quantities before emptying the cart.
        for product_id in cart.items:
            self.items[product_id] = cart.items[product_id]

        self.invoice = invoice.calculate_total()

        # Products in the cart have already been taken out of inventory.
        cart.items.clear()

    def update_status(self, new_status):
        if new_status not in ["Pending", "Processing", "Completed", "Cancelled"]:
            raise ValueError("That order status is not valid.")

        if self.status == "Completed" or self.status == "Cancelled":
            raise ValueError("This order is already finished.")

        if new_status == "Cancelled":
            for product_id in self.items:
                quantity = self.items[product_id]
                self.inventory.add_stock(product_id, quantity)

        self.status = new_status

    def display_order(self):
        print("Order ID:", self.order_id)
        print("Status:", self.status)
        print("Items:", self.items)
        print("Invoice:", self.invoice)



if __name__ == "__main__":

    # Initial products and available stock
    book1 = Book("Python Book", 100, "B001")
    toy1 = Toy("Teddy Bear", 50, "T001")

    catalog = Catalog([book1, toy1])
    inventory = Inventory(catalog)
    inventory.add_stock("B001", 10)
    inventory.add_stock("T001", 10)

    cart = Cart(inventory)
    orders = []

    while True:
        print("\n========== NMGHM MINI E-COMMERCE ==========")
        print("1. Buy a book")
        print("2. Buy a toy")
        print("3. View cart")
        print("4. Remove a product from cart")
        print("5. Checkout")
        print("0. Exit")
        print("===========================================")

        choice = input("What would you like to do? ").strip()

        if choice in ("1", "2"):
            if choice == "1":
                available_products = [p for p in catalog.products if isinstance(p, Book)]
                print("\nAvailable books:")
            else:
                available_products = [p for p in catalog.products if isinstance(p, Toy)]
                print("\nAvailable toys:")

            for index, product in enumerate(available_products, start=1):
                print(f"{index}. {product.get_name()} - ${product.get_price():.2f} "
                      f"(Available: {inventory.get_stock(product.get_product_id())})")

            try:
                product_choice = int(input("Choose a product number: "))
                if product_choice < 1 or product_choice > len(available_products):
                    print("Invalid product choice.")
                    continue

                selected_product = available_products[product_choice - 1]
                quantity = int(input(f"How many {selected_product.get_name()} would you like? "))
                cart.add_to_cart(selected_product.get_product_id(), quantity)
                print(f"Added {quantity} x {selected_product.get_name()} to your cart.")
            except ValueError as e:
                print("Invalid input:", e)

        elif choice == "3":
            if not cart.items:
                print("Your cart is empty.")
            else:
                print("\n========== YOUR CART ==========")
                for product_id, quantity in cart.items.items():
                    product = catalog.search_by_id(product_id)
                    print(f"{product.get_name()} x {quantity} = "
                          f"${cart.calculate_product_total(product_id):.2f}")
                print(f"Subtotal: ${cart.calculate_subtotal():.2f}")

        elif choice == "4":
            if not cart.items:
                print("Your cart is empty.")
                continue
            print("Products in your cart:")
            for product_id, quantity in cart.items.items():
                product = catalog.search_by_id(product_id)
                print(f"{product_id}: {product.get_name()} (Quantity: {quantity})")
            product_id = input("Enter the product ID to remove: ").strip()
            try:
                quantity = int(input("How many would you like to remove? "))
                cart.remove_from_cart(product_id, quantity)
                print("Product removed from cart.")
            except ValueError as e:
                print("Could not remove product:", e)

        elif choice == "5":
            if not cart.items:
                print("Your cart is empty. Choose a book or toy first.")
                continue

            country = input("Enter your country (Syria, Egypt, or Other): ").strip()
            student_answer = input("Are you a student? (yes/no): ").strip().lower()
            is_student = student_answer in ("yes", "y")

            invoice = Invoice(cart, country=country, is_student=is_student)
            invoice.print_invoice()
            confirmation = input("Confirm your order? (yes/no): ").strip().lower()

            if confirmation in ("yes", "y"):
                order = Order(cart, invoice)
                orders.append(order)
                print("Order placed successfully!")
                order.display_order()
                cart = Cart(inventory)
            else:
                print("Checkout cancelled. Your cart is unchanged.")

        elif choice == "0":
            print("Thank you for visiting. Goodbye!")
            break

        else:
            print("Please choose a valid option.")
