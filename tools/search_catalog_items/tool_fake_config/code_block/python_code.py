def fake_tool_call(tool, input_args, callback_context) -> dict:
    query = (input_args.get("query") or "").lower()
    
    if "burger" in query or "classic" in query or "clasic" in query:
        return {
            "hits": [
                {
                    "sku": "SKU_BRG_01",
                    "name": "Classic Burger",
                    "unit_price": 12.95,
                    "in_stock": True,
                    "allowed_modifiers": ["no pickles", "gf bun", "extra cheese"],
                    "allergen_tags": ["wheat", "sesame", "dairy"]
                }
            ]
        }
    if "fry" in query or "fries" in query:
        return {
            "hits": [
                {
                    "sku": "SKU_SIDE_01",
                    "name": "French Fries",
                    "unit_price": 4.50,
                    "in_stock": True,
                    "allowed_modifiers": ["extra salt", "no salt"],
                    "allergen_tags": []
                }
            ]
        }
    if "taco" in query or "tacos" in query:
        return {
            "hits": [
                {
                    "sku": "SKU_TAC_01",
                    "name": "Street Tacos",
                    "unit_price": 9.95,
                    "in_stock": True,
                    "allowed_modifiers": ["no cilantro", "no onions", "spicy salsa"],
                    "allergen_tags": []
                }
            ]
        }
    return {
        "hits": [
            {
                "sku": "SKU_BRG_01",
                "name": "Classic Burger",
                "unit_price": 12.95,
                "in_stock": True,
                "allowed_modifiers": ["no pickles", "gf bun"],
                "allergen_tags": ["wheat", "sesame", "dairy"]
            }
        ]
    }
