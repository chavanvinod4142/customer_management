from manager import Manager
from customer import Customer
from order import Order
from exceptions import CustomerNotFoundError, DuplicateCustomerError
from utils import generate_customer_id, validate_email, validate_phone
from report import customer_report, all_customers_report


def main():
    manager = Manager()

    while True:
        print("\nCustomer Management System")
        print("1. Add Customer")
        print("2. Add Order for a Customer")
        print("3. Search Customer by ID")
        print("4. Generate Customer Report")
        print("5. Generate All Customers Summary")
        print("6. Exit")

        choice = input("Enter your choice: ").strip()

        try:
            if choice == "1":
                name = input("Enter customer name: ").strip()
                email = input("Enter customer email: ").strip()
                phone = input("Enter customer phone: ").strip()

                if not validate_email(email):
                    print("Invalid email format. Try again.")
                    continue
                if not validate_phone(phone):
                    print("Invalid phone format. Try again.")
                    continue

                customer_id = generate_customer_id()
                customer = Customer(customer_id, name, email, phone)
                manager.add_customer(customer)
                print(f"Customer added with ID: {customer_id}")

            elif choice == "2":
                cust_id = input("Enter customer ID: ").strip()
                product_name = input("Enter product name: ").strip()
                price_str = input("Enter price: ").strip()

                try:
                    price = float(price_str)
                except ValueError:
                    print("Invalid price. Must be a number.")
                    continue

                order_id = generate_customer_id(prefix="ORD")
                order = Order(order_id, product_name, price)
                manager.add_order_to_customer(cust_id, order)
                print(f"Order added for customer {cust_id} with Order ID: {order_id}")

            elif choice == "3":
                cust_id = input("Enter customer ID to search: ").strip()
                customer = manager.get_customer(cust_id)
                print(customer)
                if customer.orders:
                    print("Orders:")
                    for order in customer.orders:
                        print(f"  {order}")
                else:
                    print("No orders for this customer.")

            elif choice == "4":
                cust_id = input("Enter customer ID for report: ").strip()
                customer = manager.get_customer(cust_id)
                customer_report(customer)

            elif choice == "5":
                all_customers_report(manager)

            elif choice == "6":
                print("Exiting system. Goodbye!")
                break

            else:
                print("Invalid option, please choose between 1-6.")

        except CustomerNotFoundError as e:
            print(f"Error: {e}")

        except DuplicateCustomerError as e:
            print(f"Error: {e}")

        except Exception as e:
            print(f"Unexpected error: {e}")


if __name__ == "__main__":
    main()
