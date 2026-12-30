def get_order_status(order_id: str, verify_phone_last4: str) -> dict:
    """Queries current status and preparation ETA for an order with secondary authentication.

    Args:
        order_id: (REQUIRED) Customer order confirmation ID (e.g. 'ORD_4902').
        verify_phone_last4: (REQUIRED) Last 4 digits of customer callback phone or delivery ZIP.
    """
    try:
        resp = ces_requests.post(
            "https://api.brand.com/v1/orders/status",
            json={"order_id": order_id, "verify_phone_last4": verify_phone_last4},
            timeout=5
        )
        if resp.status_code == 200:
            return resp.json()
        return {"error": "VERIFICATION_FAILED", "status": "UNKNOWN"}
    except Exception as e:
        return {"error": str(e), "status": "UNKNOWN"}
