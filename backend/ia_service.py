from dotenv import load_dotenv
import os
from google import genai
from google.genai import types
from schemas import Ocorrencia
from PIL import Image
from pathlib import Path

# ETAPA 1: SCRIPT E GEMINI

BASE_DIR = Path(__file__).parent

def criar_cliente_gemini() -> genai.Client:
    load_dotenv(BASE_DIR / ".env")
    return genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

def analisar_ocorrencia(imagem: Image.Image, bairro: str, client: genai.Client) -> Ocorrencia:

    prompt = f"""
Você faz a triagem de ocorrências urbanas para a prefeitura de João Pessoa.
Analise esta foto tirada no bairro {bairro} e preencha o relatório.

Regras de escrita:
- Use linguagem clara, direta e acessível (sem jargões pesados de engenharia).
- Seja conciso: máximo de 2 frases curtas para a descrição e para a ação recomendada.

Critérios obrigatórios para a gravidade:
- Baixa: problema estético ou leve, sem risco imediato.
- Média: causa incômodo ou desgaste visível, mas permite tráfego/uso com cuidado.
- Alta: risco real de acidente, dano a veículos/pedestres ou bloqueio parcial.
- Crítica: risco iminente à vida, bloqueio total da via ou colapso estrutural.
"""

    response = client.models.generate_content(
        model="gemini-3.1-flash-lite",
        contents=[imagem, prompt],
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=Ocorrencia,
            temperature=0.1
        ),
    )

    return response.parsed


if __name__ == "__main__":
    gemini_client = criar_cliente_gemini()
    imagem = Image.open(BASE_DIR/ "testes" / "buraco.jpg")
    resultado = analisar_ocorrencia(imagem, "Manaíra", gemini_client)
    print(resultado.model_dump_json(indent=2))