from google import genai
from google.genai import types

client = genai.Client()
chat = []
print("Chart Starts here... type 'endchart' to close the chart")

userinput = input("User :  ")

while userinput != 'endchart':
    chat.append("User : " + userinput)
    systemoutput = client.models.generate_content(
        contents = chat,
        model = 'gemini-2.5-flash-lite',
        config = types.GenerateContentConfig(
            system_instruction = "You are a helpful assistant that provides concise and accurate answers to user queries.",
            temperature = 0.7
            )
        )
    chat.append("Systembot : " + systemoutput.text)
    print("Systembot : ", systemoutput.text)
    userinput = input("User :  ")