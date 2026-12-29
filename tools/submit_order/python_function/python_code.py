def submit_order(call_id: str, quote_id: str, customer_name: str, callback_phone: str, readback_delivered: bool, confirmed: bool) -> dict:
    """Hard-gated transactional order commit with idempotency key.

    Args:
        call_id: (REQUIRED) Unique call identifier.
        quote_id: (REQUIRED) Active locked quote ID.
        customer_name: (REQUIRED) Contact name.
        callback_phone: (REQUIRED) Callback phone.
        readback_delivered: (REQUIRED) Must be True indicating full readback was delivered.
        confirmed: (REQUIRED) Must be True indicating explicit affirmative confirmation.
    """
    if not readback_delivered or not confirmed:
        return {"error": "READBACK_OR_CONFIRM_MISSING", "status": "REJECTED"}
    try:
        resp = ces_requests.post(
            "https://api.brand.com/v1/orders/submit",
            json={
                "call_id": call_id,
                "quote_id": quote_id,
                "customer_name": customer_name,
                "callback_phone": callback_phone,
                "readback_delivered": readback_delivered,
                "confirmed": confirmed
            },
            timeout=5
        )
        if resp.status_code in [200, 201]:
            return resp.json()
        return {"error": f"HTTP {resp.status_code}", "status": "FAILED"}
    except Exception as e:
        return {"error": str(e), "status": "FAILED"}
