def fake_tool_call(tool, input_args, callback_context) -> dict:
    if not input_args.get("readback_delivered") or not input_args.get("confirmed"):
        return {"error": "READBACK_OR_CONFIRM_MISSING", "status": "REJECTED"}
    return {
        "order_id": "ORD_4902",
        "replayed": False,
        "status": "ACCEPTED",
        "eta_iso": "2026-12-29T18:00:00Z"
    }
