def set_order_contact(customer_name: str, callback_phone: str) -> dict:
    """Sets customer contact name and callback phone number.

    Args:
        customer_name: (REQUIRED) Customer's first and last name.
        callback_phone: (REQUIRED) Customer's callback phone number.
    """
    return {
        "status": "CONTACT_SET",
        "customer_name": customer_name,
        "callback_phone": callback_phone
    }
