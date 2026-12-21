
# ==========================================
# 1. CUSTOMER CLASS
# ==========================================

class Customer:

    def __init__(self, customer_id, name):
        self.customer_id = customer_id
        self.name = name


# ==========================================
# 2. PRODUCT CLASS
# ==========================================

class Product:

    def __init__(self, product_id, name, price):
        self.product_id = product_id
        self.name = name
        self.price = price


# ==========================================
# 3. ORDER ITEM CLASS
# ==========================================

class OrderItem:

    def __init__(self, product, quantity):

        if not isinstance(product, Product):
            raise TypeError("Product object required.")

        if quantity <= 0:
            raise ValueError("Quantity must be positive.")

        self.product = product
        self.quantity = quantity

        # Preserve the price at purchase time
        self.unit_price = product.price

    def calculate_total(self):

        return self.quantity * self.unit_price


# ==========================================
# 4. ORDER CLASS
# ==========================================

class Order:

    def __init__(self, order_id, customer):

        if not isinstance(customer, Customer):
            raise TypeError("Customer object required.")

        self.order_id = order_id
        self.customer = customer
        self.items = []
        self.status = "Created"

    def add_item(self, order_item):

        if not isinstance(order_item, OrderItem):
            raise TypeError("Only OrderItem objects can be added.")

        self.items.append(order_item)

    def calculate_subtotal(self):

        return sum(
            item.calculate_total() for item in self.items
        )


# ==========================================
# 5. INPUT VALIDATION FUNCTIONS
# ==========================================

def get_positive_integer(prompt):

    while True:
        try:
            value = int(input(prompt))

            if value <= 0:
                print("Please enter a positive number.")
                continue

            return value

        except ValueError:
            print("Please enter a valid integer.")


def get_positive_price(prompt):

    while True:
        try:
            value = float(input(prompt))

            if value <= 0:
                print("Price must be greater than zero.")
                continue

            return value

        except ValueError:
            print("Please enter a valid price.")


def get_non_empty_text(prompt):

    while True:
        value = input(prompt).strip()

        if value:
            return value

        print("This field cannot be empty.")


# ==========================================
# 6. CUSTOMER DETAILS
# ==========================================

def get_customer_name():

    return get_non_empty_text("Enter customer name: ")


# ==========================================
# 7. PRODUCT AND ORDER ITEM CREATION
# ==========================================

def get_product_details(customer_number, product_number):

    print(f"\nProduct {product_number}")

    product_name = get_non_empty_text("Enter product name: ")

    quantity = get_positive_integer("Enter quantity: ")

    price = get_positive_price("Enter price: ")

    # Create Product object
    product_id = f"P{customer_number:03d}-{product_number:03d}"

    product = Product(product_id, product_name, price)

    # Create OrderItem object
    order_item = OrderItem(product, quantity)

    return order_item


# ==========================================
# 8. ADD MULTIPLE PRODUCTS TO AN ORDER
# ==========================================

def add_products_to_order(order, customer_number):

    num_products = get_positive_integer(
        "Enter number of products: "
    )

    for i in range(num_products):

        order_item = get_product_details(
            customer_number, i + 1
        )

        order.add_item(order_item)


# ==========================================
# 9. CALCULATE INVOICE
# ==========================================

def calculate_invoice(order):

    subtotal = order.calculate_subtotal()

    if subtotal > 50000:
        discount = 20

    elif subtotal > 30000:
        discount = 10

    elif subtotal > 1000:
        discount = 5

    else:
        discount = 0

    discount_amount = round(
        subtotal * discount / 100, 2
    )

    final_amount = round(
        subtotal - discount_amount, 2
    )

    return subtotal, discount, discount_amount, final_amount


# ==========================================
# 10. DISPLAY INVOICE
# ==========================================

def display_invoice(order, invoice_details):

    subtotal, discount, discount_amount, final_amount = invoice_details

    print("\n========== INVOICE ==========")

    print("Order ID:", order.order_id)
    print("Order Status:", order.status)

    print("Customer ID:", order.customer.customer_id)
    print("Customer Name:", order.customer.name)

    print("\nProduct Details:")

    for item in order.items:

        print(
            f"{item.product.name} | "
            f"Quantity: {item.quantity} | "
            f"Price: Rs.{item.unit_price:.2f} | "
            f"Total: Rs.{item.calculate_total():.2f}"
        )

    print("-----------------------------")

    print(f"Subtotal: Rs.{subtotal:.2f}")
    print(f"Discount: {discount}%")
    print(f"Discount Amount: Rs.{discount_amount:.2f}")
    print(f"Final Amount: Rs.{final_amount:.2f}")

    print("=============================")


# ==========================================
# 11. PROCESS ONE CUSTOMER AND ORDER
# ==========================================

def process_customer(customer_number):

    print(f"\n========== CUSTOMER {customer_number} ==========")

    # Create Customer
    customer_name = get_customer_name()

    customer = Customer(
        f"C{customer_number:03d}",
        customer_name
    )

    # Create Order
    order = Order(
        f"ORD{customer_number:03d}",
        customer
    )

    # Add multiple products to this order
    add_products_to_order(order, customer_number)

    # Calculate invoice
    invoice_details = calculate_invoice(order)

    # Display invoice
    display_invoice(order, invoice_details)


# ==========================================
# 12. MAIN APPLICATION
# ==========================================

def main():

    print("================================")
    print("       MINI BILLING SYSTEM")
    print("================================")

    num_customers = get_positive_integer(
        "Enter number of customers: "
    )

    for i in range(num_customers):

        process_customer(i + 1)

    print("\nAll customer invoices generated successfully!")


# ==========================================
# APPLICATION ENTRY POINT
# ==========================================

if __name__ == "__main__":
    main()
