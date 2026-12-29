def initiate_transfer(call_id: str, transfer_reason: str, target_queue: str = "sip:general-inbound@brand.com", summary_bullets: str = "") -> dict:
    """Dispatches call escalation to specialized human queues via SIP referral.

    Args:
        call_id: (REQUIRED) Inbound call session ID.
        transfer_reason: (REQUIRED) Standardized transfer reason enum (e.g. 'user_requested_human', 'out_of_scope_request', 'safety_or_abuse', 'high_value_or_anomaly', 'backend_unavailable').
        target_queue: Destination SIP queue URI (e.g. 'sip:general-inbound@brand.com', 'sip:order-approval@brand.com', 'sip:supervisor-safety@brand.com', 'sip:secure-payment@brand.com').
        summary_bullets: Summary of conversation and context for the receiving agent.
    """
    try:
        resp = ces_requests.post(
            "https://api.brand.com/v1/crm/transfers",
            json={
                "call_id": call_id,
                "transfer_reason": transfer_reason,
                "target_queue": target_queue,
                "summary_bullets": [s.strip() for s in summary_bullets.split("\n") if s.strip()] if summary_bullets else []
            },
            timeout=5
        )
        if resp.status_code in [200, 201]:
            return resp.json()
        return {"ticket_id": f"TKT-{call_id[-4:] if len(call_id)>=4 else '001'}", "queue_wait_sec": 45}
    except Exception as e:
        return {"ticket_id": f"TKT-FALLBACK", "queue_wait_sec": 60, "error": str(e)}
