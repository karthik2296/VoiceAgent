def record_faq_state(intent_topic: str, grounded: bool, resolved: bool = True, candidate_item_name: str = "") -> dict:
    """Updates FAQ state tracking variables.

    Args:
        intent_topic: (REQUIRED) Topic category (e.g. 'allergens', 'hours', 'menu_specs').
        grounded: (REQUIRED) Whether the inquiry was grounded.
        resolved: Whether the inquiry is resolved.
        candidate_item_name: Optional menu item name caller expressed interest in buying.
    """
    return {
        "status": "RECORDED",
        "intent_topic": intent_topic,
        "grounded": grounded,
        "resolved": resolved,
        "candidate_item_name": candidate_item_name
    }
