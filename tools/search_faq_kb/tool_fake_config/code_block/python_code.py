def fake_tool_call(tool, input_args, callback_context) -> dict:
    query = (input_args.get("query") or "").lower()
    topic = (input_args.get("topic_filter") or "").lower()
    
    if "sesame" in query or "bun" in query or "allergen" in query or topic == "allergens":
        return {
            "grounded": True,
            "top_score": 0.91,
            "threshold": 0.72,
            "hits": [
                {
                    "doc_id": "DOC_ALLERG_04",
                    "version": "2026-12-01",
                    "score": 0.91,
                    "snippet": "Brioche bun contains sesame seeds and wheat flour. Prepared in a shared kitchen environment."
                }
            ]
        }
    if "gluten" in query or "gf" in query:
        return {
            "grounded": True,
            "top_score": 0.88,
            "threshold": 0.72,
            "hits": [
                {
                    "doc_id": "DOC_MENU_GF_01",
                    "version": "2026-12-01",
                    "score": 0.88,
                    "snippet": "Gluten-free buns are available upon request for an additional $1.50."
                }
            ]
        }
    if "hour" in query or "close" in query or "open" in query or topic == "hours":
        return {
            "grounded": True,
            "top_score": 0.95,
            "threshold": 0.72,
            "hits": [
                {
                    "doc_id": "DOC_HOURS_01",
                    "version": "2026-12-01",
                    "score": 0.95,
                    "snippet": "Store operating hours are Monday through Sunday, 10:00 AM to 10:00 PM."
                }
            ]
        }
    if "deliver" in query or "zone" in query or "zip" in query or topic == "delivery_zone":
        return {
            "grounded": True,
            "top_score": 0.89,
            "threshold": 0.72,
            "hits": [
                {
                    "doc_id": "DOC_DELIVERY_01",
                    "version": "2026-12-01",
                    "score": 0.89,
                    "snippet": "We deliver within a 5-mile radius (ZIPs 94107, 94103, 97477) with a standard $3.99 delivery fee."
                }
            ]
        }
    if "catering franchise" in query or "obscure" in query:
        return {
            "grounded": False,
            "top_score": 0.45,
            "threshold": 0.72,
            "hits": []
        }
    return {
        "grounded": True,
        "top_score": 0.82,
        "threshold": 0.72,
        "hits": [
            {
                "doc_id": "DOC_GEN_FAQ_01",
                "version": "2026-12-01",
                "score": 0.82,
                "snippet": "All orders are freshly prepared upon receipt."
            }
        ]
    }
