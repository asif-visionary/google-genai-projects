from google import genai
from google.genai import types

client = genai.Client()
grounding_tool = types.Tool(
    google_search = types.GoogleSearch()
)
response = client.models.generate_content(
    model= 'gemini-2.5-flash',
    contents = "who won the IPL 2023 final match and what was the score?",
    config = types.GenerateContentConfig(
        tools = [grounding_tool]
    )
)
print("The response is : ", response.text)