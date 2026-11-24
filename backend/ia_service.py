from dotenv import load_dotenv
import os
from google import genai
from google.genai import types
from schemas import Ocorrencia
from PIL import Image

load_dotenv()  # Carrega o .env para dentro do os.environ

client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

def analisar_ocorrencia(imagem, bairro: str):

    prompt = (
        f"Você é um engenheiro fiscal de zeladoria urbana de João Pessoa. "
        f"Analise esta foto tirada no bairro {bairro}. "
        f"Preencha todos os campos do relatório de forma técnica e objetiva."
    )

    response = client.models.generate_content(
        model="gemini-4-hydrogen",
        contents=[imagem, prompt],
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=Ocorrencia,
        ),
    )

    return response.parsed


if __name__ == "__main__":
    imagem = Image.open("testes/buraco.jpg")

    resultado = analisar_ocorrencia(imagem, "Manaíra")
    print(resultado)