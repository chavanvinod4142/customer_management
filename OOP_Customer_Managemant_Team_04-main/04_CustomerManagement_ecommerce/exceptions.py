class CustomerNotFoundError(Exception):
    def __init__(self, message="Customer not found"):
        super().__init__(message)

class DuplicateCustomerError(Exception):
    def __init__(self, message="Duplicate customer detected"):
        super().__init__(message)
