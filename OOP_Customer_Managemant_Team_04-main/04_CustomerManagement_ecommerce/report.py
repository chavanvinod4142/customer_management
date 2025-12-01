def customer_report(customer):
    print(f"Customer Report for {customer.name} (ID: {customer.customer_id})")
    print(f"Email: {customer.email} | Phone: {customer.phone}")
    print("Order History:")
    if not customer.orders:
        print("  No orders placed.")
    else:
        total_spent = 0.0
        for order in customer.orders:
            print(f"  {order}")
            total_spent += order.price
        print(f"Total Spend: ₹{total_spent:.2f}")

def all_customers_report(manager):
    print("All Customers Summary:")
    if not manager.customers:
        print("No customers available.")
    else:
        for cust in manager.list_customers():
            total_orders = len(cust.orders)
            total_spent = sum(order.price for order in cust.orders)
            print(f"Customer[{cust.customer_id}] - {cust.name}: Orders = {total_orders}, Total Spent = ₹{total_spent:.2f}")
