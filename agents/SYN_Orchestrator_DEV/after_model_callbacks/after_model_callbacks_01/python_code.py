from typing import Optional

def after_model_callback(
    callback_context: CallbackContext, llm_response: LlmResponse
) -> Optional[LlmResponse]:
  if not llm_response or not llm_response.content or not llm_response.content.parts:
    return None
  parts = list(llm_response.content.parts)
  has_end_session = any(p.has_function_call("end_session") for p in parts)
  if not has_end_session:
    return None
  if any(p.function_call and not p.has_function_call("end_session") for p in parts):
    return LlmResponse.from_parts(parts=[p for p in parts if not p.has_function_call("end_session")])
  has_text = any(
      bool(p.text_or_transcript() and p.text_or_transcript().strip())
      for p in parts
  )
  if has_text:
    return None
  is_escalated = any(
      p.has_function_call("end_session")
      and bool((p.function_call.args or {}).get("session_escalated"))
      for p in parts
  )
  farewell = Part.from_text(
      text="I will connect you with a representative now." if is_escalated else "Your order is all set! Is there anything else I can help you with today before we wrap up?"
  )
  return LlmResponse.from_parts(parts=[farewell] + parts)
