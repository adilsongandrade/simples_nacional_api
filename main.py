from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Literal

# --- [ INSERIR A ESTRUTURA DE DADOS E A FUNÇÃO DE CÁLCULO AQUI ] ---
# (O código de TABELAS_SIMPLES_NACIONAL e calcular_aliquota_efetiva seria importado ou incluído)

# [ Simulação da inclusão dos códigos anteriores para o arquivo único ]
# ---------------------------------------------------------------------

TABELAS_SIMPLES_NACIONAL = { 
    "Anexo I": [ 
        {"limite_max": 180000.00, "aliquota_nominal": 0.0400, "parcela_a_deduzir": 0.00},
        {"limite_max": 360000.00, "aliquota_nominal": 0.0730, "parcela_a_deduzir": 5940.00},
        {"limite_max": 720000.00, "aliquota_nominal": 0.0950, "parcela_a_deduzir": 13860.00},
        {"limite_max": 1800000.00, "aliquota_nominal": 0.1070, "parcela_a_deduzir": 22500.00},
        {"limite_max": 3600000.00, "aliquota_nominal": 0.1430, "parcela_a_deduzir": 87300.00},
        {"limite_max": 4800000.00, "aliquota_nominal": 0.1900, "parcela_a_deduzir": 378000.00},
    ],
    "Anexo II": [ 
        {"limite_max": 180000.00, "aliquota_nominal": 0.0450, "parcela_a_deduzir": 0.00},
        {"limite_max": 360000.00, "aliquota_nominal": 0.0780, "parcela_a_deduzir": 5940.00},
        {"limite_max": 720000.00, "aliquota_nominal": 0.1000, "parcela_a_deduzir": 13860.00},
        {"limite_max": 1800000.00, "aliquota_nominal": 0.1120, "parcela_a_deduzir": 22500.00},
        {"limite_max": 3600000.00, "aliquota_nominal": 0.1470, "parcela_a_deduzir": 85500.00},
        {"limite_max": 4800000.00, "aliquota_nominal": 0.3000, "parcela_a_deduzir": 720000.00},
    ],
    "Anexo III": [ 
        {"limite_max": 180000.00, "aliquota_nominal": 0.0600, "parcela_a_deduzir": 0.00},
        {"limite_max": 360000.00, "aliquota_nominal": 0.1120, "parcela_a_deduzir": 9360.00},
        {"limite_max": 720000.00, "aliquota_nominal": 0.1320, "parcela_a_deduzir": 17640.00},
        {"limite_max": 1800000.00, "aliquota_nominal": 0.1600, "parcela_a_deduzir": 35640.00},
        {"limite_max": 3600000.00, "aliquota_nominal": 0.2100, "parcela_a_deduzir": 125640.00},
        {"limite_max": 4800000.00, "aliquota_nominal": 0.3300, "parcela_a_deduzir": 648000.00},
    ],
    "Anexo IV": [ 
        {"limite_max": 180000.00, "aliquota_nominal": 0.0450, "parcela_a_deduzir": 0.00},
        {"limite_max": 360000.00, "aliquota_nominal": 0.0900, "parcela_a_deduzir": 8100.00},
        {"limite_max": 720000.00, "aliquota_nominal": 0.1020, "parcela_a_deduzir": 12420.00},
        {"limite_max": 1800000.00, "aliquota_nominal": 0.1400, "parcela_a_deduzir": 39780.00},
        {"limite_max": 3600000.00, "aliquota_nominal": 0.2200, "parcela_a_deduzir": 183780.00},
        {"limite_max": 4800000.00, "aliquota_nominal": 0.3300, "parcela_a_deduzir": 828000.00},
    ],
    "Anexo V": [ 
        {"limite_max": 180000.00, "aliquota_nominal": 0.1550, "parcela_a_deduzir": 0.00},
        {"limite_max": 360000.00, "aliquota_nominal": 0.1800, "parcela_a_deduzir": 4500.00},
        {"limite_max": 720000.00, "aliquota_nominal": 0.1950, "parcela_a_deduzir": 9900.00},
        {"limite_max": 1800000.00, "aliquota_nominal": 0.2050, "parcela_a_deduzir": 17100.00},
        {"limite_max": 3600000.00, "aliquota_nominal": 0.2300, "parcela_a_deduzir": 62100.00},
        {"limite_max": 4800000.00, "aliquota_nominal": 0.3050, "parcela_a_deduzir": 540000.00},
    ]
}

def calcular_aliquota_efetiva(rbt12: float, anexo: str) -> dict:
    # (A função de cálculo original vai aqui)
    # ... [ Código da função omitido por brevidade, mas o que está acima é o que seria usado ]
    if anexo not in TABELAS_SIMPLES_NACIONAL:
        return {"erro": f"Anexo '{anexo}' não encontrado."}

    tabela = TABELAS_SIMPLES_NACIONAL[anexo]
    faixa_encontrada = None
    indice_faixa = 0

    for i, faixa in enumerate(tabela):
        if rbt12 <= faixa["limite_max"]:
            faixa_encontrada = faixa
            indice_faixa = i + 1
            break
    
    if not faixa_encontrada:
        return {"erro": "RBT12 excede o limite máximo de R$ 4.800.000,00 para o Simples Nacional."}

    aliquota_nominal = faixa_encontrada["aliquota_nominal"]
    parcela_a_deduzir = faixa_encontrada["parcela_a_deduzir"]

    if rbt12 == 0:
        aliquota_efetiva = 0.0
    elif rbt12 <= 180000.00:
        aliquota_efetiva = aliquota_nominal
    else:
        aliquota_efetiva = ((rbt12 * aliquota_nominal) - parcela_a_deduzir) / rbt12
    
    return {
        "receitaBrutaTotal12Meses": round(rbt12, 2),
        "anexoDaAtividadeEmpresarial": anexo,
        "faixaEnquadramento": indice_faixa,
        "limiteMaximoFaixa": faixa_encontrada["limite_max"],
        "aliquotaNominalFaixa": round(aliquota_nominal * 100, 4), 
        "parcelaADeduzir": round(parcela_a_deduzir, 2),
        "aliquotaEfetiva": round(aliquota_efetiva * 100, 4)
    }

# ---------------------------------------------------------------------

app = FastAPI(
    title="API Cálculo Simples Nacional",
    description="API para apuração da Alíquota Efetiva do Simples Nacional com base na RBT12 e Anexo.",
    version="1.0.0"
)

# Definição do Modelo de Requisição usando Pydantic
class CalculoInput(BaseModel):
    """
    Modelo de dados para a requisição de cálculo da Alíquota Efetiva.
    """
    receitaBrutaMedia: float = Field(
        ...,
        gt=0,
        description="Receita Bruta Média mensal da empresa (nos últimos 12 meses)."
    )
    anexoDaAtividadeEmpresarial: Literal["Anexo I", "Anexo II", "Anexo III", "Anexo IV", "Anexo V"] = Field(
        ...,
        description="O Anexo do Simples Nacional correspondente à atividade."
    )

# Definição do Modelo de Resposta usando Pydantic (opcional, mas boa prática)
class CalculoOutput(BaseModel):
    """
    Modelo de dados para a resposta do cálculo.
    """
    receitaBrutaTotal12Meses: float = Field(..., description="RBT12 (Receita Bruta Média * 12).")
    anexoDaAtividadeEmpresarial: str
    faixaEnquadramento: int
    limiteMaximoFaixa: float
    aliquotaNominalFaixa: float = Field(..., description="Alíquota Nominal da faixa (em %).")
    parcelaADeduzir: float
    aliquotaEfetiva: float = Field(..., description="A Alíquota Efetiva final (em %).")


@app.post(
    "/simples-nacional/aliquota-efetiva",
    response_model=CalculoOutput,
    summary="Calcula a Alíquota Efetiva do Simples Nacional",
    tags=["Simples Nacional"]
)
def calcular_aliquota(input_data: CalculoInput):
    """
    Calcula a Alíquota Efetiva do Simples Nacional a partir da Receita Bruta Média e do Anexo.

    1. **Receita Bruta Total (RBT12):** Multiplica a `receitaBrutaMedia` por 12.
    2. **Enquadramento:** Busca a faixa na tabela do `anexoDaAtividadeEmpresarial` com base na RBT12.
    3. **Alíquota Efetiva:** Aplica a fórmula: `((RBT12 × Alíquota Nominal) - Parcela a Deduzir) / RBT12`.
    """
    # 1. Apuração da RBT12
    rbt12 = input_data.receitaBrutaMedia * 12

    # 2. Execução da Lógica de Cálculo
    resultado = calcular_aliquota_efetiva(rbt12, input_data.anexoDaAtividadeEmpresarial)

    # 3. Tratamento de Erro (RBT12 fora do limite do Simples)
    if "erro" in resultado:
        raise HTTPException(status_code=400, detail=resultado["erro"])

    return resultado

# ---------------------------------------------------------------------
# Para rodar a API:
# pip install fastapi uvicorn pydantic
# uvicorn main:app --reload
# A documentação (Swagger UI) estará disponível em http://127.0.0.1:8000/docs
# ---------------------------------------------------------------------