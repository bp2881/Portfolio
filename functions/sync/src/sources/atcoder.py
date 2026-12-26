"""AtCoder contest history, from the JSON the profile page itself uses."""
from . import http


def fetch(handle):
    history = http.get_json(f"https://atcoder.jp/users/{handle}/history/json")
    contests = [{
        "title": h["ContestName"],
        "at": h["EndTime"],
        "rank": h["Place"],
        "old": h["OldRating"] if h["IsRated"] else None,
        "rating": h["NewRating"] if h["IsRated"] else None,
    } for h in history]
    rated = [c["rating"] for c in contests if c["rating"] is not None]
    return {
        "handle": handle,
        "url": f"https://atcoder.jp/users/{handle}",
        "rating": rated[-1] if rated else None,
        "max_rating": max(rated) if rated else None,
        "attended": len(contests),
        "contests": contests,
        "daily": {},
    }
