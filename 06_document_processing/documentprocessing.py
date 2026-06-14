from google import genai
from google.genai import types
import httpx,pathlib

client = genai.Client()

doc_url = "https://discovery.ucl.ac.uk/id/eprint/10089234/1/343019_3_art_0_py4t4l_convrt.pdf"
doc_data = httpx.get(doc_url).content

prompt = "Summarize the document"
filepath = pathlib.Path("pdfs/sampledocument.pdf")
doc_data = filepath.read_bytes()
pdf = types.Part.from_bytes(
    data=doc_data,
    mime_type="application/pdf"
)

long_context_pdf_path = "https://www.nasa.gov/wp-content/uploads/static/history/alsj/a17/A17_FlightPlan.pdf"

doc_data = io.BytesIO(
    httpx.get(long_context_pdf_path).content
)

pdf = client.files.upload(
    file=doc_data,
    config={
        "mime_type": "application/pdf"
    }
)

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=[pdf, prompt],
    config=types.GenerateContentConfig(
    system_instruction="Answer within 200 words"
)
)

print(response.text)