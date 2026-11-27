from pydantic import BaseModel, Field

class ChatRequest(BaseModel):
    user_id: str = Field(default="demo-user", min_length=1, max_length=40)
    message: str = Field(min_length=1, max_length=1000)

class ShoppingListRequest(BaseModel):
    recipe_ids: list[str] = Field(min_length=1, max_length=20)
