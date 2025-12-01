class Customer:
    def __init__(self, customer_id, name, email, phone, orders=None):
        self.customer_id = customer_id
        self.name = name
        self.email = email
        self.phone = phone
        self.orders = orders or []

    def add_order(self, order):
        self.orders.append(order)

    def get_order_history(self):
        return self.orders

    def to_dict(self):
        return {
            "customer_id": self.customer_id,
            "name": self.name,
            "email": self.email,
            "phone": self.phone,
            "orders": [order.to_dict() for order in self.orders]
        }

    @staticmethod
    def from_dict(data):
        from order import Order
        orders = [Order.from_dict(o) for o in data.get("orders", [])]
        return Customer(data["customer_id"], data["name"], data["email"], data["phone"], orders)

    def __str__(self):
        return f"Customer[{self.customer_id}] - {self.name}"
