class Restaurant:
    def __init__(self):
        self.menu_items = {}
        self.book_table = []
        self.customer_orders = []
    def add_item_to_menu(self, item, price):
        self.menu_items[item] = price
    def book_tables(self, table_number):
        if table_number not in self.book_table:
            self.book_table.append(table_number)
        else:
            print(f"Table {table_number} is already booked.")
        def customer_order(self, table_number, order):
            order_detaills = {"table_number": table_number, "order": order}
            self.customer_orders.append(order_details)
        def print_menu_items(self):
            print("___ Menu ___")
            for item, price in self.menu_items.items():
                print(f"{item}: ${price: .2f}")
        def print_customer_orders(self):
            print("\n--- Table Reservations---")
            for table in self.book_table:
                print(f"Table {table}")
        def print_customer_orders(self):
            print("\n--- Customer Orders ---")
            for order in self.customer_orders:
                print(f"Table {order['table_number']}: {order['order']}")

