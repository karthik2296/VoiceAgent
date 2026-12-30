def fake_tool_call(tool, input_args, callback_context) -> dict:
    return {
        "status": "RECORDED",
        "intent_topic": input_args.get("intent_topic", "other"),
        "grounded": input_args.get("grounded", True),
        "resolved": input_args.get("resolved", True),
        "candidate_item_name": input_args.get("candidate_item_name", "")
    }
