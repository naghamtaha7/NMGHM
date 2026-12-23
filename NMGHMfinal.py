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
