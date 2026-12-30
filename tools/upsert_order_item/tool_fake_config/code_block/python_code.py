def fake_tool_call(tool, input_args, callback_context) -> dict:
    return {
        "status": "ITEM_UPSERTED",
        "item": {
            "sku": input_args.get("sku", "SKU_BRG_01"),
            "name": input_args.get("name", "Classic Burger"),
            "qty": input_args.get("qty", 1),
            "modifiers": input_args.get("modifiers", ""),
            "notes": input_args.get("notes", "")
        }
    }
