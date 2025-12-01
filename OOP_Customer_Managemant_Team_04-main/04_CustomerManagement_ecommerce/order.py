class Order:
    def __init__(self, order_id, product_name, price):
        self.order_id = order_id
        self.product_name = product_name
        self.price = float(price)

    def __str__(self):
        return f"Order[{self.order_id}] - {self.product_name} : ₹{self.price:.2f}"

    def to_dict(self):
        return {
            "order_id": self.order_id,
            "product_name": self.product_name,
            "price": self.price
        }

    @staticmethod
    def from_dict(data):
        return Order(data["order_id"], data["product_name"], data["price"])
