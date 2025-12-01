This README provides a complete guide to understanding, running, and extending the Customer Management System project.

===================================================================================
Customer Management
===================================================================================

Domain
-----------------------------------------------------------------------------------
E-commerce


Problem Statement
-----------------------------------------------------------------------------------
Modern e-commerce platforms need to maintain accurate and scalable customer records. Customers should be uniquely identified and linked to multiple orders. Manual handling of orders and customer records is error-prone and inefficient.
This project will create a Customer Management System that:
Stores customer details (ID, name, email, phone).
Links multiple orders to customers.
Allows searching customer order history.
Generates customer summary reports (basic statistics).
Validates inputs and handles errors gracefully.

===================================================================================

The topics addressed in this project are outlined below:
-----------------------------------------------------------------------------------
 
Python Basics – working with strings, numbers, built-ins.
Functions – defining reusable functions, arguments.
Data Structures – lists, dicts to manage records.
Object-Oriented Programming (OOP) – classes for Customer, Order, Manager.
Exception Handling – try/except/finally, custom errors.
Modular Programming – splitting code across multiple files, imports.
Reports & Summaries – generating text-based summaries.

===================================================================================

The following outlines a step-by-step workflow for better understanding:
-----------------------------------------------------------------------------------

1.Start with Order class → represents an order with ID, product name, price.
2. Implement Customer class → attributes: ID, name, email, phone, list of orders.
3. Create Manager class → to manage customers, search, add, and report.
4. Add error handling → invalid IDs, duplicate customers, missing orders.
5. Write utility functions → e.g., to generate unique IDs.
6. Create reports → print customer details, order history, total spend.
7. Implement main.py → menu-driven program (CLI).
8.Test with sample data in `data/sample_data.json`.

## Project Structure
customer_management/
│── main.py          # Entry point (menu-driven)
│── customer.py      # Customer class
│── order.py         # Order class
│── manager.py       # Manager class to manage customers&orders
│── report.py        # Reporting utilities
│── exceptions.py    # Custom exceptions
│── utils.py  # Helper functions (e.g., ID generator, validation)
│── data/                 
│   └── sample_data.json  # Optional starter dataset
│── README.md             # Instructions

===================================================================================

## Getting Started
-----------------------------------------------------------------------------------
Prerequisites
Python 3.6 or newer installed on your system.
-----------------------------------------------------------------------------------
# Setup

Clone or download the project repository.
Navigate to the customer_management directory.
Ensure the data/ folder exists with a file named sample_data.json. This can be empty {} initially.
--------------------------
Run the main program:
python main.py
--------------------------
# Usage Instructions
The system works through a simple menu-based CLI with these options:

1.Add Customer:
Enter customer details such as name, email, and phone. The system will auto-generate a unique customer ID.

2.Add Order for a Customer:
Provide customer ID, product name, and price. Link the order to the corresponding customer.

3.Search Customer by ID:
Retrieve customer details and list all associated orders.

4.Generate Customer Report:
Print a detailed report for a specific customer including order history and total spending.

5.Generate All Customers Summary:
Print a summary of all customers showing total order count and spending.

6.Exit:
Close the program.
----------------------------
## Error Handling

Raises errors for duplicate customers (based on ID or identical name/email/phone combinations).
Raises errors if searching for non-existent customers.
All exceptions print user-friendly error messages in the CLI.
----------------------------
# Data Persistence
All customer and order data is stored in data/sample_data.json. This file is automatically read when the program starts and written to after any data modification to preserve state.

----------------------------
# Extending the Project
This project is modular and can be extended with:

Advanced searching and filtering.
Support for removing customers or orders.
Integration with a database backend instead of JSON.
GUI or web-based frontends.
Additional validation and input sanitization.
-----------------------------

# Author
Developed as an educational project to demonstrate Python programming, OOP, and practical data management.




