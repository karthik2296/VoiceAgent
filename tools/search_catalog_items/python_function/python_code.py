def search_catalog_items(query: str, include_oos: bool = True, limit: int = 3) -> dict:
    """Fuzzy and phonetic lookup for menu catalog items, valid modifiers, stock flags, and allergens.

    Args:
        query: (REQUIRED) Item query string or keyword (e.g. 'classic burger').
        include_oos: Whether to include out-of-stock items.
        limit: Max number of items to return.
    """
    try:
        resp = ces_requests.post(
            "https://api.brand.com/v1/catalog/items/search",
            json={"query": query, "include_oos": include_oos, "limit": limit},
            timeout=5
        )
        if resp.status_code == 200:
            return resp.json()
        return {"hits": [], "error": f"HTTP {resp.status_code}"}
    except Exception as e:
        return {"hits": [], "error": str(e)}
