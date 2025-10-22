# 🇧🇷 API Simples Nacional - Cálculo da Alíquota Efetiva

Esta é uma API **Serverless** em Python, desenvolvida com **FastAPI** e **Vercel**, para calcular a **Alíquota Efetiva** do Simples Nacional com base na Receita Bruta Total dos Últimos 12 Meses (RBT12) e no Anexo da atividade.

O cálculo segue a fórmula progressiva exigida pela legislação brasileira para Microempresas (ME) e Empresas de Pequeno Porte (EPP).

---

## 🚀 Acesso e Documentação da API

A API está hospedada na Vercel e oferece documentação interativa automática (Swagger UI) fornecida pelo FastAPI.

| Tipo | URL |
| --- | --- |
| **URL Base** | https://simples-nacional-api.vercel.app |
| **Documentação (Swagger UI)** | https://simples-nacional-api.vercel.app/docs |
| **Documentação (Redoc)** | https://simples-nacional-api.vercel.app/redoc |

---

## 📐 Endpoints

### POST /simples-nacional/aliquota-efetiva

Calcula e retorna a Alíquota Efetiva do Simples Nacional.

**Método:** `POST`

#### Parâmetros de Entrada (Body JSON)

| Campo | Tipo | Descrição | Exemplo |
| --- | --- | --- | --- |
| `receitaBrutaMedia` | `float` | Receita Bruta Média mensal da empresa (últimos 12 meses). (Deve ser > 0) | `30000.00` |
| `anexoDaAtividadeEmpresarial` | `string` | O Anexo correspondente à atividade. Deve ser um dos valores literais: "Anexo I", "Anexo II", "Anexo III", "Anexo IV", "Anexo V" | "Anexo III" |

#### Exemplo de Requisição (JSON)

```json
{
  "receitaBrutaMedia": 50000.00,
  "anexoDaAtividadeEmpresarial": "Anexo I"
}
```

#### Exemplo de Resposta (JSON - Sucesso)

Para o exemplo acima (RBT12 = R$ 600.000,00 no Anexo I):

```json
{
  "receitaBrutaTotal12Meses": 600000.0,
  "anexoDaAtividadeEmpresarial": "Anexo I",
  "faixaEnquadramento": 3,
  "limiteMaximoFaixa": 720000.0,
  "aliquotaNominalFaixa": 9.5,
  "parcelaADeduzir": 13860.0,
  "aliquotaEfetiva": 7.19
}
```

---

## ⚙️ Lógica de Cálculo

A API executa os seguintes passos:

1. **Cálculo da RBT12:**

$$
	ext{RBT12} = 	ext{receitaBrutaMedia} 	imes 12
$$

2. **Busca na Tabela:**

Identifica a faixa de faturamento do Anexo com base na RBT12.

3. **Alíquota Efetiva:**

Aplica a fórmula oficial do Simples Nacional:

$$
	ext{Alíquota Efetiva} = rac{(	ext{RBT12} 	imes 	ext{Alíquota Nominal da Faixa}) - 	ext{Parcela a Deduzir da Faixa}}{	ext{RBT12}}
$$

---

## 🛠️ Detalhes Técnicos e Deploy

- **Tecnologias Backend:** Python 3
- **Framework Web:** FastAPI (com documentação Pydantic/Swagger)
- **Servidor:** Uvicorn
- **Deploy/Hospedagem:** Vercel (como Serverless Function usando `@vercel/python`)

---

## 🧪 Como Rodar Localmente

Siga os passos para configurar e executar a API em seu ambiente de desenvolvimento:

1. **Clone o Repositório:**

```bash
git clone https://github.com/SEU_USUARIO/simples_nacional_api.git
cd simples_nacional_api
```

2. **Crie e Ative o Ambiente Virtual:**

```bash
python -m venv venv
# Windows
venv\Scriptsctivate
# Linux/macOS
source venv/bin/activate
```

3. **Instale as Dependências:**

```bash
pip install -r requirements.txt
```

4. **Inicie o Servidor Local:**

```bash
uvicorn main:app --reload
```

- A API estará acessível em: `http://127.0.0.1:8000`
- A documentação estará em: `http://127.0.0.1:8000/docs`

---

## 📁 Estrutura do Projeto

| Arquivo/Pasta | Função |
| --- | --- |
| `main.py` | Contém toda a lógica da API, definição dos modelos Pydantic, tabelas do Simples Nacional e a função de cálculo. |
| `requirements.txt` | Lista as dependências Python (fastapi, uvicorn, etc.) para instalação local e na Vercel. |
| `.gitignore` | Configura para ignorar a pasta `venv` e outros arquivos temporários. |
| `vercel.json` | Arquivo de configuração que direciona o tráfego da Vercel para o `main.py` (Serverless Function). |

---
