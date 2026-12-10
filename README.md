# Zela.ai

An asynchronous, multimodal AI backend that transforms raw citizen incident reports (photos + location) into standardized, actionable data for municipal triage and urban management.

---

## The Problem

Public administration and urban management teams receive thousands of citizen reports daily—potholes, broken streetlights, illegal waste dumping, and safety hazards. These reports usually arrive as unstructured text and raw photos across fragmented channels, creating major bottlenecks:

* **Slow manual triage:** Staff must manually open every photo, figure out what the issue is, assess its severity, and route it to the right department.
* **Inconsistent data:** Free-form descriptions lack standardization, making it difficult to prioritize emergencies or generate reliable metrics.
* **Delayed response times:** Critical issues get buried in queues alongside low-priority requests.

**Zela.ai** solves this by automating the entire triage layer. Using Google Gemini's multimodal capabilities paired with strict Pydantic schemas, it analyzes the submitted image and neighborhood context in seconds, outputting a clean, structured JSON record ready for routing, storage, and analytics.

---

## Tech Stack

* **Language:** Python
* **Web Framework:** FastAPI (Asynchronous REST API)
* **Data Validation:** Pydantic (`BaseModel`, `Literal`, Structured Outputs)
* **Multimodal AI:** Google Gemini (`google-genai` SDK — `gemini-3.1-flash-lite`)
* **Image Processing:** Pillow (`PIL`)
* **Server:** Uvicorn
* **Planned Additions:** SQLite, SQLAlchemy, Alembic, Pytest

---

## How to Use

### Prerequisites

* Python 3.10+
* A Google Gemini API Key

### 1. Clone the repository and set up the environment

```bash
git clone [https://github.com/your-username/zela-ai.git](https://github.com/your-username/zela-ai.git)
cd zela-ai

# Create and activate a virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install fastapi uvicorn google-genai pydantic pillow python-dotenv python-multipart
```

### 2. Configure environment variables

Create a `.env` file in the root directory and add your Gemini API key:

```env
GEMINI_API_KEY=your_api_key_here
```

### 3. Run the API locally

Start the FastAPI server with Uvicorn:

```bash
uvicorn main:app --reload
```

### 4. Test the endpoint

Open the interactive Swagger UI in your browser:

```text
[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
```

1. Expand **`POST /ocorrencias`** and click **Try it out**.
2. Enter a neighborhood in the `bairro` field (e.g., `Manaíra`).
3. Upload an incident photo in the `imagem` field.
4. Click **Execute** to receive the structured AI triage JSON (`titulo`, `categoria`, `gravidade`, `secretaria_responsavel`, `descricao_tecnica`, and `acao_recomendada`).

*(Optional)* You can also run the standalone AI service script directly for local testing:

```bash
python ia_service.py
```

---

## Project Roadmap & Current Status

The project is being built incrementally, ensuring a clean and functional deliverable at the end of each stage.

### Stage 1: Multimodal AI Proof of Concept — ✅ Completed
* **Focus:** Structured Outputs (`response_schema`), objective triage prompt engineering, and credential isolation via `.env`.
* **Deliverable:** A standalone Python script (`ia_service.py` + `schemas.py`) that reads a local test image, sends it to Gemini with triage rules, and outputs a strictly validated Pydantic object.

### Stage 2: Core Endpoint & Async Flow (API MVP) — 🚧 In Progress
* **Focus:** Dependency Injection (`Depends`), in-memory file handling (`UploadFile` + `BytesIO`), and non-blocking execution (`run_in_threadpool`) to keep the FastAPI event loop responsive.
* **Deliverable:** A working `POST /ocorrencias` endpoint accessible via Swagger (`/docs`) that accepts `multipart/form-data` (neighborhood + image), processes it through Gemini asynchronously, and returns the structured JSON response.

### Stage 3: Strict Validation & Error Handling — 📋 Planned
* **Focus:** Defensive programming, HTTP status code semantics (`400`, `413`, `415`, `422`, `502`, `503`), and logging.
* **Deliverable:** A resilient API that blocks invalid file types/corrupted images, enforces file size limits (e.g., 5 MB), and gracefully handles Gemini API timeouts or quota errors without exposing internal stack traces.

### Stage 4: Data Persistence & Image Storage — 📋 Planned
* **Focus:** Relational modeling with SQLite + SQLAlchemy, separating ORM Models from Pydantic Schemas (`OcorrenciaIA` vs. `OcorrenciaResponse`), and managing DB sessions via `Depends(get_db)`.
* **Deliverable:** A persistent database storing every analyzed report (with ID, timestamp, status, and image reference) alongside a local `uploads/` directory serving stored images via unique
