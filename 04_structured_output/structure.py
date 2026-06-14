from google import genai
from pydantic import BaseModel
import enum


class Grade(enum.Enum):
    A_PLUS = "a+"
    A = "a"
    B = "b"
    C = "c"
    D = "d"
    F = "f"


class Recipe(BaseModel):
    recipe_name: str
    ingredients: list[str]
    rating: Grade


client = genai.Client()

prompt = "List a few popular cookie recipes, and include the amounts of ingredients."

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=prompt,
    config={
        "response_mime_type": "application/json",
        "response_schema": list[Recipe]
    }
)

print(response.text)