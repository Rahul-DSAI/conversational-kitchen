from fastapi import APIRouter, HTTPException
from app.models.schemas import ChatRequest, ShoppingListRequest
from app.services.demo_data import RECIPES, PANTRY
from app.services.demo_logic import build_shopping_list, reply_to_message

router = APIRouter()

@router.get("/recipes")
def list_recipes():
    return {"items": RECIPES}

@router.get("/recipes/{recipe_id}")
def get_recipe(recipe_id: str):
    recipe = next((r for r in RECIPES if r["id"] == recipe_id), None)
    if recipe is None:
        raise HTTPException(status_code=404, detail="Recipe not found")
    return recipe

@router.get("/pantry/{user_id}")
def get_pantry(user_id: str):
    if user_id != "demo-user":
        raise HTTPException(status_code=404, detail="Demo user not found")
    return {"user_id": user_id, "items": PANTRY}

@router.post("/shopping-list")
def shopping_list(request: ShoppingListRequest):
    return {"items": build_shopping_list(request.recipe_ids)}

@router.post("/chat")
def chat(request: ChatRequest):
    return {"reply": reply_to_message(request.message), "mode": "mock"}
