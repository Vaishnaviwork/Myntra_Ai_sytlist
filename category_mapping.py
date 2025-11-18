import re

# Clean unified category list
CATEGORIES = [
    "tshirt", "shirt", "topwear", "jeans", "pants", "trackpants", "shorts",
    "skirt", "dress", "kurti", "jacket", "hoodie", "sweatshirt",
    "footwear", "watch", "bag", "other"
]

def normalize(text):
    if not isinstance(text, str):
        return ""
    return text.strip().lower()

def classify_category(name, subcat="", articletype=""):
    """
    Unifies category based on productDisplayName / subCategory / articleType
    Works for:
    - styles_clean.csv
    - myntra_products_clean.csv
    - YOLO detections (with name only)
    """

    text = " ".join([normalize(name), normalize(subcat), normalize(articletype)])

    # Priority 1 — Keywords in articleType
    if re.search(r'\bt[- ]?shirt\b|\btshirt\b', text):
        return "tshirt"
    if "shirt" in text:
        return "shirt"
    if "jeans" in text:
        return "jeans"
    if "track" in text:
        return "trackpants"
    if "pant" in text or "trouser" in text:
        return "pants"
    if "kurti" in text or "kurta" in text:
        return "kurti"
    if "dress" in text:
        return "dress"
    if "skirt" in text:
        return "skirt"
    if "shorts" in text:
        return "shorts"
    if "jacket" in text:
        return "jacket"
    if "hoodie" in text:
        return "hoodie"
    if "sweatshirt" in text:
        return "sweatshirt"

    # Accessories
    if "watch" in text:
        return "watch"
    if "shoe" in text or "sandal" in text or "sneaker" in text:
        return "footwear"
    if "bag" in text or "handbag" in text or "backpack" in text:
        return "bag"

    # Higher level subcategory mapping
    if "topwear" in text or "top wear" in text:
        return "topwear"
    if "bottomwear" in text or "bottom wear" in text:
        return "pants"

    # fallback
    return "other"
