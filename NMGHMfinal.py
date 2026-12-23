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
