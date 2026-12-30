def fake_tool_call(tool, input_args, callback_context) -> dict:
    return {
        "status": "CONTACT_SET",
        "customer_name": input_args.get("customer_name", "Customer"),
        "callback_phone": input_args.get("callback_phone", "555-014-8920")
    }
