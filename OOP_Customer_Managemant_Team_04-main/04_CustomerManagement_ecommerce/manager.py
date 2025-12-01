import os
from customer import Customer
from order import Order
from exceptions import CustomerNotFoundError, DuplicateCustomerError
from utils import load_data, save_data

DATA_FILE = os.path.join("data", "sample_data.json")

class Manager:
    def __init__(self):
        self.customers = {}
        self.load_customers()

    def load_customers(self):
        data = load_data(DATA_FILE)
        for cust_id, cust_data in data.items():
            self.customers[cust_id] = Customer.from_dict(cust_data)

    def save_customers(self):
        data = {cust_id: cust.to_dict() for cust_id, cust in self.customers.items()}
        save_data(DATA_FILE, data)

    def add_customer(self, customer):
        # Check for duplicate ID
        if customer.customer_id in self.customers:
            raise DuplicateCustomerError(f"Customer with ID '{customer.customer_id}' already exists.")

        # Check for duplicate data (name, email, phone)
        for existing_cust in self.customers.values():
            if (existing_cust.name == customer.name and
                existing_cust.email == customer.email and
                existing_cust.phone == customer.phone):
                raise DuplicateCustomerError(
                    f"Customer with same name '{customer.name}', email '{customer.email}', and phone '{customer.phone}' already exists."
                )

        # Add and save only if no duplicates
        self.customers[customer.customer_id] = customer
        self.save_customers()

    def get_customer(self, customer_id):
        customer = self.customers.get(customer_id)
        if not customer:
            raise CustomerNotFoundError(f"Customer with ID '{customer_id}' not found.")
        return customer

    def add_order_to_customer(self, customer_id, order):
        customer = self.get_customer(customer_id)
        customer.add_order(order)
        self.save_customers()

    def list_customers(self):
        return list(self.customers.values())
