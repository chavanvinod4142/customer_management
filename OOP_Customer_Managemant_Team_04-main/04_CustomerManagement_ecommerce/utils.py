import uuid
import re
import json
import os

def generate_customer_id(prefix="CUST"):
    return f"{prefix}-{uuid.uuid4().hex[:6].upper()}"

def validate_email(email):
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return bool(re.match(pattern, email))

def validate_phone(phone):
    pattern = r'^\+?\d{7,15}$'
    return bool(re.match(pattern, phone))

def load_data(filepath):
    if not os.path.exists(filepath):
        return {}
    with open(filepath, "r") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return {}

def save_data(filepath, data):
    with open(filepath, "w") as f:
        json.dump(data, f, indent=4)
