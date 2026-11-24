from pydantic import BaseModel
from typing import Literal

class Ocorrencia(BaseModel):
    titulo: str
    categoria: Literal["Buraco na via", "Lixo", "Iluminação quebrada", "Outro"]
    gravidade: Literal["Baixa", "Média", "Alta", "Crítica"]
    secretaria_responsavel: str
    descricao_tecnica: str
    acao_recomendada: str