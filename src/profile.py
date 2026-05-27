import json
from pathlib import Path
from typing import Any

from src.config import settings


def get_profile_path(session_id: str) -> Path:
    """Return the profile file path for a session."""

    settings.profile_dir.mkdir(
        parents=True,
        exist_ok=True,
    )

    safe_session_id = session_id.replace("/", "_").replace("\\", "_")

    return settings.profile_dir / f"{safe_session_id}.json"


def load_user_profile(session_id: str) -> dict[str, Any]:
    """Load a persistent user profile for a session."""

    path = get_profile_path(session_id)

    if not path.exists():
        return {
            "preferred_categories": [],
            "preferred_intents": [],
            "recent_topics": [],
            "last_focus": None,
        }

    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)


def save_user_profile(
    session_id: str,
    profile: dict[str, Any],
) -> None:
    """Save a persistent user profile for a session."""

    path = get_profile_path(session_id)

    with open(path, "w", encoding="utf-8") as file:
        json.dump(
            profile,
            file,
            indent=2,
            ensure_ascii=False,
        )


def update_user_profile(
    session_id: str,
    user_query: str,
    query_type: str,
) -> dict[str, Any]:
    """
    Update a lightweight persistent user profile based on the latest query.
    """

    profile = load_user_profile(session_id)

    query_upper = user_query.upper()
    query_lower = user_query.lower()

    known_categories = [
        "ACCOUNT",
        "CANCEL",
        "CONTACT",
        "DELIVERY",
        "FEEDBACK",
        "INVOICE",
        "ORDER",
        "PAYMENT",
        "REFUND",
        "SHIPPING",
        "SUBSCRIPTION",
    ]

    for category in known_categories:
        if category in query_upper:
            if category not in profile["preferred_categories"]:
                profile["preferred_categories"].append(category)

            profile["last_focus"] = category

    if "example" in query_lower:
        topic = "examples"
    elif "summarize" in query_lower or "summary" in query_lower:
        topic = "summaries"
    elif "distribution" in query_lower:
        topic = "intent distributions"
    elif "count" in query_lower or "how many" in query_lower:
        topic = "counts"
    else:
        topic = query_type

    if topic not in profile["recent_topics"]:
        profile["recent_topics"].append(topic)

    profile["recent_topics"] = profile["recent_topics"][-10:]

    save_user_profile(session_id, profile)

    return profile


def profile_to_text(profile: dict[str, Any]) -> str:
    """Convert the persistent profile into readable context."""

    return (
        f"Preferred categories: {profile.get('preferred_categories', [])}\n"
        f"Preferred intents: {profile.get('preferred_intents', [])}\n"
        f"Recent topics: {profile.get('recent_topics', [])}\n"
        f"Last focus: {profile.get('last_focus')}"
    )