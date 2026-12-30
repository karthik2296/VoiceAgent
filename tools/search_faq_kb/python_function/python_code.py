def search_faq_kb(query: str, topic_filter: str = "", top_k: int = 4) -> dict:
    """Searches the knowledge base for policies, hours, menu details, and allergens.

    Args:
        query: (REQUIRED) The search question or topic.
        topic_filter: Optional category filter (e.g. 'allergens', 'hours', 'returns_policy').
        top_k: Number of results to return.
    """
    try:
        resp = ces_requests.post(
            "https://api.brand.com/v1/kb/search",
            json={"query": query, "topic_filter": topic_filter, "top_k": top_k},
            timeout=5
        )
        if resp.status_code == 200:
            return resp.json()
        return {"grounded": False, "top_score": 0.0, "hits": [], "error": f"HTTP {resp.status_code}"}
    except Exception as e:
        return {"grounded": False, "top_score": 0.0, "hits": [], "error": str(e)}
