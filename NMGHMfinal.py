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
