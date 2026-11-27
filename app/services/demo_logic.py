from app.services.demo_data import RECIPES

def build_shopping_list(recipe_ids: list[str]) -> list[str]:
    selected = [r for r in RECIPES if r["id"] in set(recipe_ids)]
    ingredients = []
    for recipe in selected:
        ingredients.extend(recipe["ingredients"])
    return sorted(set(ingredients))

def reply_to_message(message: str) -> str:
    text = message.lower()
    if any(word in text for word in ("recipe", "cook", "dinner", "meal")):
        return "I can suggest a demo recipe. Try Garden Vegetable Rice or Chickpea Tomato Bowl."
    if "pantry" in text or "ingredient" in text:
        return "The demo pantry currently contains rice, tomato, and olive oil."
    if "shopping" in text or "buy" in text:
        return "Choose one or more demo recipes and I can create a sample shopping list."
    return "Hello! I am a mock kitchen assistant. Ask me about recipes, pantry items, or shopping lists."
