def classify(text: str) -> str:
    value = text.casefold()
    rules = {
        "recipe": ("recipe", "cook", "dinner", "meal"),
        "pantry": ("pantry", "ingredient", "stock"),
        "shopping": ("shopping", "buy", "grocery"),
    }
    for label, keywords in rules.items():
        if any(keyword in value for keyword in keywords):
            return label
    return "general"

if __name__ == "__main__":
    for sample in ("Suggest dinner", "What is in my pantry?", "Make a shopping list"):
        print(f"{sample!r} -> {classify(sample)}")
