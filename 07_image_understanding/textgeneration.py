from google import genai
from google.genai import types
from PIL import Image

client = genai.Client()  # <- here add client = genai.Client(api_key="YOUR_API_KEY")

image = Image.open("images/women.jpg")  # specify the actual image file

response = client.models.generate_content_stream(
    model="gemini-2.5-flash",
    contents=[image, "Tell me about this image."],
    config=types.GenerateContentConfig(
        system_instruction="You are a helpful assistant that provides concise and accurate answers to user queries.",
        temperature=0.7
    )
)

for chunk in response:
    if chunk.text:
        print(chunk.text, end="")