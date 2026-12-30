def calculate_order_quote(items_json: str, fulfillment: str, street_address: str = "", promo_code: str = "") -> dict:
    """Calculates server quote for order items, tax, delivery fee, and returns locked quote_id with TTL.

    Args:
        items_json: (REQUIRED) JSON string or description of item SKUs and quantities (e.g. '[{"sku": "SKU_BRG_01", "qty": 1}]').
        fulfillment: (REQUIRED) Fulfillment type ('pickup' or 'delivery').
        street_address: Delivery address street and ZIP code if fulfillment is 'delivery'.
        promo_code: Optional promotional discount code.
    """
    try:
        resp = ces_requests.post(
            "https://api.brand.com/v1/orders/quote",
            json={"items_json": items_json, "fulfillment": fulfillment, "address": street_address, "promo_code": promo_code},
            timeout=5
        )
        if resp.status_code == 200:
            return resp.json()
        return {"error": f"HTTP {resp.status_code}"}
    except Exception as e:
        return {"error": str(e)}
