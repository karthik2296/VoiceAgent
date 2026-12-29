def fake_tool_call(tool, input_args, callback_context) -> dict:
    order_id = input_args.get("order_id", "").strip().upper()
    last4 = input_args.get("verify_phone_last4", "").strip()
    
    if last4 in ["8920", "97477"]:
        return {
            "order_id": order_id or "ORD_4902",
            "status": "IN_PREP",
            "fulfillment": "pickup",
            "eta_minutes": 12
        }
    return {
        "error": "VERIFICATION_FAILED"
    }
