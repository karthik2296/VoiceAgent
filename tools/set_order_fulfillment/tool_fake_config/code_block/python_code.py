def fake_tool_call(tool, input_args, callback_context) -> dict:
    return {
        "status": "FULFILLMENT_SET",
        "fulfillment_type": input_args.get("fulfillment_type", "pickup"),
        "street_address": input_args.get("street_address", ""),
        "requested_time": input_args.get("requested_time", "asap")
    }
