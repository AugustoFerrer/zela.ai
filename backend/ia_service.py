from dotenv import load_dotenv
import os
from google import genai

load_dotenv()  # Carrega o .env para dentro do os.environ

client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input="Explain how AI works in a few words"
)
print(interaction.output_text)