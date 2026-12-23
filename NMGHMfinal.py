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
