def fake_tool_call(tool, input_args, callback_context) -> dict:
    fulfillment = (input_args.get("fulfillment") or "pickup").lower()
    subtotal = 12.95
    tax = 1.17
    fee = 3.99 if fulfillment == "delivery" else 0.00
    total = round(subtotal + tax + fee, 2)
    return {
        "quote_id": "Q_882",
        "subtotal": subtotal,
        "tax": tax,
        "fee": fee,
        "discount": 0.00,
        "total": total,
        "promo_status": "NONE",
        "eta_minutes": 35 if fulfillment == "delivery" else 18,
        "expires_at": "2026-12-29T23:59:00Z"
    }
