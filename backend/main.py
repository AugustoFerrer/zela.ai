from fastapi import FastAPI, Depends, HTTPException
from ia_service import criar_cliente_gemini, analisar_ocorrencia
# Mantive o import genai pra anotação de tipo
from google import genai

app = FastAPI(title="Zela.ai")

gemini_client = criar_cliente_gemini()

def get_cliente_gemini() -> genai.Client:
    return gemini_client

@app.get("/")
async def criar_ocorrencia(bairro: str = Form(...), ):
    pass