def fake_tool_call(tool, input_args, callback_context) -> dict:
    call_id = input_args.get("call_id", "CALL_001")
    return {
        "ticket_id": f"TKT-{call_id[-4:] if len(call_id)>=4 else '001'}",
        "queue_wait_sec": 30,
        "status": "DISPATCHED",
        "target_queue": input_args.get("target_queue", "sip:general-inbound@brand.com")
    }
