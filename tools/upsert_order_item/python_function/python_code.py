def upsert_order_item(sku: str, name: str, qty: int, modifiers: str = "", notes: str = "") -> dict:
    """Adds or updates an item in the customer's draft cart.

    Args:
        sku: (REQUIRED) Item SKU identifier.
        name: (REQUIRED) Item name.
        qty: (REQUIRED) Item quantity (between 1 and 25).
        modifiers: Comma-separated customization modifiers (e.g. 'no pickles, extra cheese').
        notes: Special preparation instructions.
    """
    return {
        "status": "ITEM_UPSERTED",
        "item": {
            "sku": sku,
            "name": name,
            "qty": qty,
            "modifiers": modifiers,
            "notes": notes
        }
    }
