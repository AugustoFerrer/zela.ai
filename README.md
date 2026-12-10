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
