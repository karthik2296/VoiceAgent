from typing import Optional

def before_agent_callback(callback_context: CallbackContext) -> Optional[Content]:
    if not callback_context.state.get("_initialized"):
        callback_context.state["_initialized"] = True
        callback_context.state["_call_turn_count"] = 0
        callback_context.state["_call_outcome"] = "in_progress"
    return None
