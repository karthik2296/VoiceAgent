import re
from typing import Optional

# Devanagari through Malayalam Unicode blocks (covers Hindi, Tamil, Telugu, Malayalam).
_INDIC_SCRIPT = re.compile(r"[\u0900-\u0D7F]")
_ENGLISH_FALLBACK = "I'm sorry, I can only speak English, but I do understand you. Could you please say that once more?"
_ENGLISH_HOLD = "One moment, please."


def _text(part) -> str:
  return (part.text_or_transcript() or "").strip()


def after_model_callback(
    callback_context: CallbackContext, llm_response: LlmResponse
) -> Optional[LlmResponse]:
  if not llm_response or not llm_response.content or not llm_response.content.parts:
    return None
  parts = list(llm_response.content.parts)
  changed = False

  # Never hang up in the same response as another tool call: let that work finish first.
  has_other_call = any(p.function_call and not p.has_function_call("end_session") for p in parts)
  if has_other_call and any(p.has_function_call("end_session") for p in parts):
    parts = [p for p in parts if not p.has_function_call("end_session")]
    changed = True

  end_calls = [p for p in parts if p.has_function_call("end_session")]

  # English only: drop any reply written in an Indic script, but keep tool calls.
  if any(_INDIC_SCRIPT.search(_text(p)) for p in parts):
    parts = [p for p in parts if p.function_call]
    if not end_calls:
      parts.insert(0, Part.from_text(text=_ENGLISH_HOLD if has_other_call else _ENGLISH_FALLBACK))
    changed = True

  # Never hang up silently.
  if end_calls and not any(_text(p) for p in parts):
    is_escalated = any(
        bool((p.function_call.args or {}).get("session_escalated")) for p in end_calls
    )
    farewell = (
        "I'll connect you with a team member now. One moment, please."
        if is_escalated
        else "Thank you for calling. Take care, and goodbye."
    )
    parts.insert(0, Part.from_text(text=farewell))
    changed = True

  return LlmResponse.from_parts(parts=parts) if changed else None
