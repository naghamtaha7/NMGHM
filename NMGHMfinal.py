# -----------------------------------------------------------------#
# ---------------- Project: NMGHM , Course : AII108 ----------------#
# -----------------------------------------------------------------#
# ---------------- Group : NMGHM - Mini E-commerce System ---------#
# -----------------------------------------------------------------#
# Members :
# - Mahmoud Alnabeeh - 20255415 - #
# - Nagham Taha - 20255156 - #
# - Malak Farghawi - 20255161 - #
# - George Maamary - 20255511 - #
# - Hasan Artöm Avcı - 20251274 - #
# -----------------------------------------------------------------#

# Mahmoud Alnabeeh - 20255415 - #
# products.py

# 1. Product class (Core Foundation)



class Product:

    def __init__(self, name, price, product_id):
        self.__name = name
        self.__price = price
        self.__product_id = product_id

        self.validate()

    # Get methods
    def get_name(self):
        return self.__name

    def get_price(self):
        return self.__price

    def get_product_id(self):
        return self.__product_id

    # Set methods
    def set_name(self, name):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Product name cannot be empty.")
        self.__name = name

    def set_price(self, price):
        if isinstance(price, bool) or not isinstance(price, (int, float)) or price < 0:
            raise ValueError("Price must be a non-negative number.")
        self.__price = price

    def set_product_id(self, product_id):
        if not isinstance(product_id, str) or not product_id.strip():
            raise ValueError("Product ID cannot be empty.")
        self.__product_id = product_id

    # Data validation
    def validate(self):
        if not isinstance(self.__name, str) or not self.__name.strip():
            raise ValueError("Product name cannot be empty.")

        if isinstance(self.__price, bool) or not isinstance(self.__price, (int, float)) or self.__price < 0:
            raise ValueError("Price must be a non-negative number.")

        if not isinstance(self.__product_id, str) or not self.__product_id.strip():
            raise ValueError("Product ID cannot be empty.")

        return True

    def display_info(self):
        self.validate()
        return (
            f"Name: {self.get_name()}\n"
            f"Price: {self.get_price()}\n"
            f"Product ID: {self.get_product_id()}"
        )



# 3. Book class using inheritance
# Book class using inheritance

class Book(Product):

    def __init__(self, name, price, product_id):
        super().__init__(name, price, product_id)

    # Polymorphism
    def display_info(self):
        return "--- BOOK INFORMATION ---\n" + super().display_info()


# Toy class using inheritance
class Toy(Product):

    def __init__(self, name, price, product_id):
        super().__init__(name, price, product_id)

    # Polymorphism
    def display_info(self):
        return "--- TOY INFORMATION ---\n" + super().display_info()
# ---------------------------------------------------------------------------------------------#

# Nagham Taha - 20255156 - #

# Catalog class is responsible for managing products,
# displaying them, searching by ID or name, and classifying them into books and toys.


class Catalog:

    def __init__(self, products):

        self.products = []

        for product in products:

            if not isinstance(product, Product):
                raise TypeError("Invalid product.")

            if self.search_by_id(product.get_product_id()):
                raise ValueError("Duplicate Product ID.")

            self.products.append(product)

    def display_products(self):

        for product in self.products:

            print(product.display_info())

    # Searches for a product using its ID.
    def search_by_id(self, product_id):
        if not isinstance(product_id, str):
            raise TypeError("Product ID must be a string.")

        if not product_id.strip():
            raise ValueError("Product ID cannot be empty.")

        for product in self.products:

            if product.get_product_id() == product_id:

                return product

        return None

    # Searches for a product using its name.

    def search_by_name(self, product_name):
        if not isinstance(product_name, str):
            raise TypeError("Product name must be a string.")

        if not product_name.strip():
            raise ValueError("Product name cannot be empty.")

        for product in self.products:

            if product.get_name().lower() == product_name.lower():

                return product

        return None

    # Displays only products that belong to the Book class.

    def display_books(self):

        for product in self.products:

            if isinstance(product, Book):

                print(product.display_info())

    # Displays only products that belong to the Toy class.

    def display_toys(self):

        for product in self.products:

            if isinstance(product, Toy):

                print(product.display_info())


# # Inventory class is responsible for managing product quantities
# and keeping track of available stock.


class Inventory:

    def __init__(self, catalog):

        self.catalog = catalog

        self.stock = {}

    # Adds new quantities to the inventory after checking that
    # the product exists and the entered quantity is positive.

    def add_stock(self, product_id, quantity):
        if not isinstance(product_id, str):
            raise TypeError("Product ID must be a string.")

        if not product_id.strip():
            raise ValueError("Product ID cannot be empty.")

        if product_id not in [product.get_product_id() for product in self.catalog.products]:
            raise ValueError("Product not found in catalog.")

        if isinstance(quantity, bool) or not isinstance(quantity, int) or quantity <= 0:
            raise ValueError("Quantity must be a positive integer.")

        if product_id in self.stock:
            self.stock[product_id] += quantity

        else:
            self.stock[product_id] = quantity

    # Removes quantities from the inventory after checking that
    # enough stock is available and the quantity is valid.
    def remove_stock(self, product_id, quantity):

        if not isinstance(product_id, str):
            raise TypeError("Product ID must be a string.")

        if not product_id.strip():
            raise ValueError("Product ID cannot be empty.")

        if product_id not in [product.get_product_id() for product in self.catalog.products]:
            raise ValueError("Product not found in catalog.")

        if product_id not in self.stock:
            raise ValueError("Product not found in inventory.")

        if isinstance(quantity, bool) or not isinstance(quantity, int) or quantity <= 0:
            raise ValueError("Quantity must be a positive integer.")

        if quantity > self.stock[product_id]:
            raise ValueError("Not enough stock available.")

        self.stock[product_id] -= quantity

    # Returns the available quantity of a product.
    # Returns 0 if the product has no stock recorded

    def get_stock(self, product_id):
        if not isinstance(product_id, str):
            raise TypeError("Product ID must be a string.")

        if not product_id.strip():
            raise ValueError("Product ID cannot be empty.")

        if product_id not in [product.get_product_id() for product in self.catalog.products]:
            raise ValueError("Product not found in catalog.")

        if product_id not in self.stock:
            return 0

        return self.stock[product_id]


# ---------------------------------------------------------------------------------------------#

# Malak Farghawi - 20255161 - #

# Cart class is responsible for managing the shopping cart,
# adding and removing products, and modifying quantities.


class Cart:

    def __init__(self, inventory):
        self.inventory = inventory
        self.items = {}

    # Adds a product to the cart after checking that
    # the product exists and enough stock is available.

    def add_to_cart(self, product_id, quantity):

        # Checks that the quantity is a positive integer.

        if isinstance(quantity, bool) or not isinstance(quantity, int):
            raise ValueError("Quantity must be a positive integer.")

        product = self.inventory.catalog.search_by_id(product_id)

        if product is None:
            raise ValueError("Product not found in catalog.")

        if quantity <= 0:
            raise ValueError("Quantity must be positive.")

        if quantity > self.inventory.get_stock(product_id):
            raise ValueError("Not enough stock available.")

        self.inventory.remove_stock(product_id, quantity)

        if product_id in self.items:
            self.items[product_id] += quantity

        else:
            self.items[product_id] = quantity

    # Removes a product from the cart and returns it to the inventory

    def remove_from_cart(self, product_id, quantity):

        # Checks that the quantity is a positive integer.

        if isinstance(quantity, bool) or not isinstance(quantity, int):
            raise ValueError("Quantity must be a positive integer.")

        if product_id not in self.items:
            raise ValueError("Product not found in cart.")

        if quantity <= 0:
            raise ValueError("Quantity must be positive.")

        if quantity > self.items[product_id]:
            raise ValueError("Not enough quantity in cart.")

        self.items[product_id] -= quantity

        if self.items[product_id] == 0:
            del self.items[product_id]

        self.inventory.add_stock(product_id, quantity)

    # Modifies the quantity of a product in the cart and updates the inventory accordingly

    def modify_quantity(self, product_id, new_quantity):

        # Checks that the new quantity is a positive integer.

        if isinstance(new_quantity, bool) or not isinstance(new_quantity, int):
            raise ValueError("Quantity must be a positive integer.")

        if product_id not in self.items:
            raise ValueError("Product not found in cart.")

        if new_quantity <= 0:
            raise ValueError("Quantity must be positive.")

        current_quantity = self.items[product_id]

        if new_quantity > current_quantity:
            additional_quantity = new_quantity - current_quantity

            if additional_quantity > self.inventory.get_stock(product_id):
                raise ValueError("Not enough stock available.")

            self.inventory.remove_stock(product_id, additional_quantity)

        elif new_quantity < current_quantity:
            returned_quantity = current_quantity - new_quantity
            self.inventory.add_stock(product_id, returned_quantity)

        self.items[product_id] = new_quantity

    # Calculates the total price of a specific product based on its quantity in the cart.

    def calculate_product_total(self, product_id):

        if product_id not in self.items:
            raise ValueError("Product not found in cart.")

        product = self.inventory.catalog.search_by_id(product_id)

        quantity = self.items[product_id]

        return product.get_price() * quantity

    # Calculates the subtotal of all products in the shopping cart.

    def calculate_subtotal(self):

        subtotal = 0

        for product_id in self.items:

            subtotal += self.calculate_product_total(product_id)

        return subtotal


# ---------------------------------------------------------------------------------------------#

# George Maamary - 20255511 - #

# Billing & Discounts — Invoices and Discounts
# This section is added without changing the previous code.


class Invoice:

    # Country discounts and student discount
    COUNTRY_DISCOUNTS = {
        "syria": 0.20,  # 20%
        "egypt": 0.15,  # 15%
    }

    STUDENT_DISCOUNT = 0.10  # 10%

    def __init__(self, cart, country="Other", is_student=False):
        self.cart = cart
        self.country = country.strip().lower()
        self.is_student = is_student

    def calculate_subtotal(self):
        subtotal = 0

        for product_id, quantity in self.cart.items.items():
            product = self.cart.inventory.catalog.search_by_id(product_id)
            subtotal += product.get_price() * quantity

        return subtotal

    def calculate_country_discount(self, subtotal):
        discount_rate = self.COUNTRY_DISCOUNTS.get(self.country, 0)
        return subtotal * discount_rate

    def calculate_student_discount(self, amount_after_country_discount):
        if self.is_student:
            return amount_after_country_discount * self.STUDENT_DISCOUNT
        return 0

    def calculate_total(self):
        subtotal = self.calculate_subtotal()

        country_discount = self.calculate_country_discount(subtotal)
        after_country_discount = subtotal - country_discount

        student_discount = self.calculate_student_discount(after_country_discount)
        final_total = after_country_discount - student_discount

        return {
            "subtotal": subtotal,
            "country_discount": country_discount,
            "student_discount": student_discount,
            "final_total": final_total,
        }

    def print_invoice(self):
        result = self.calculate_total()

        print("\n========== INVOICE ==========")
        print(f"Country: {self.country.title()}")
        print(f"Student: {'Yes' if self.is_student else 'No'}")
        print(f"Subtotal: ${result['subtotal']:.2f}")
        print(f"Country discount: -${result['country_discount']:.2f}")
        print(f"Student discount: -${result['student_discount']:.2f}")
        print(f"Final price: ${result['final_total']:.2f}")
        print("============================")

        return result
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
