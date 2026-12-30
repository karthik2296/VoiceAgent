def set_order_fulfillment(fulfillment_type: str, street_address: str = "", requested_time: str = "asap") -> dict:
    """Sets fulfillment mode, delivery address, and requested preparation/delivery time.

    Args:
        fulfillment_type: (REQUIRED) 'pickup' or 'delivery'.
        street_address: Delivery address street, city, and ZIP if delivery.
        requested_time: 'asap' or ISO time window.
    """
    return {
        "status": "FULFILLMENT_SET",
        "fulfillment_type": fulfillment_type,
        "street_address": street_address,
        "requested_time": requested_time
    }
