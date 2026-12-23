"""The labels that sort and filter the library. Each guide keeps its own in its front matter."""

INDUSTRIES = ("Devices", "Connected hardware", "Tools and instruments", "Software", "Retail",
              "Fashion and sportswear", "Beauty and personal care", "Food and drink", "Home and furniture",
              "Toys and games", "Media and entertainment", "Cars and motorcycles", "Travel and transport",
              "Finance", "Health", "Services", "Other")
TYPES = ("Marketing", "Docs and support")
TRAITS = ("Aspirational", "Calm", "Candid", "Confident", "Plain-spoken", "Playful",
          "Precise", "Procedural", "Punchy", "Reassuring", "Technical", "Warm")
LEVELS = ("playful", "warm", "technical", "promotional")   # each from 1 (barely) to 5 (strongly)
LABELS = ("industry", "type", "traits", "levels")


def label_problems(meta):
    """List every label that is present but not one the library knows. Older guides may have none."""
    found = []
    if "industry" in meta and meta["industry"] not in INDUSTRIES:
        found.append("industry must be one of: " + ", ".join(INDUSTRIES))
    if "type" in meta and meta["type"] not in TYPES:
        found.append("type must be one of: " + ", ".join(TYPES))
    traits = meta.get("traits", [])
    if not isinstance(traits, list) or len(traits) > 3 or any(trait not in TRAITS for trait in traits):
        found.append("traits must be up to three of: " + ", ".join(TRAITS))
    levels = meta.get("levels")
    if levels is not None and (not isinstance(levels, dict) or set(levels) != set(LEVELS)
                               or any(type(n) is not int or not 1 <= n <= 5 for n in levels.values())):
        found.append("levels must rate each of these from 1 to 5: " + ", ".join(LEVELS))
    return found
