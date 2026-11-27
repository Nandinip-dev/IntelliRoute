# IntelliRoute – Smart AI Query Routing System

## About the Project

**IntelliRoute** is a Python-based intelligent AI query routing system designed to estimate query complexity and dynamically select suitable execution pathways.

Instead of sending every query through the same processing flow, IntelliRoute analyzes the user's question and determines whether it requires a simple LLM response, document retrieval, calculator execution, or additional response verification.

The project is developed as a learning and practice implementation of an **adaptive AI inference architecture**.

## Key Features

- **Complexity Estimation:** Classifies queries into Easy, Medium, and Difficult categories.
- **Dynamic Route Planning:** Selects execution routes based on query complexity and requirements.
- **LLM Integration:** Uses a locally running Ollama model (`llama3.2`) for AI response generation.
- **Calculator Tool:** Executes mathematical calculations and provides calculation results to the LLM.
- **RAG Integration:** Retrieves relevant information from PDF and TXT documents using vector search.
- **Confidence Estimation:** Estimates response confidence using answer characteristics and predefined rules.
- **Response Verification:** Uses an LLM-based verifier to evaluate generated responses.
- **Automatic Escalation:** Generates an improved response when verification fails.
- **Modular Architecture:** Organizes the application into separate Python packages for easier maintenance and future development.

## Project Architecture

IntelliRoute follows a multi-stage query-processing workflow:

1. User submits a question.
2. Complexity estimator analyzes the question.
3. Route planner selects the execution pathway.
4. Required tools are executed:
   - RAG document retrieval
   - Calculator execution
5. Ollama generates the AI response.
6. Confidence checker evaluates the response.
7. Response verifier checks answers requiring further review.
8. Escalation engine retries failed responses and returns the final result.

## Development Progress

| Phase | Module | Status |
|---|---|---|
| Phase 1 | Complexity Estimator | Completed |
| Phase 2 | Dynamic Route Planner | Completed |
| Phase 3 | Ollama LLM Integration | Completed |
| Phase 4 | Calculator Tool Execution | Completed |
| Phase 5 | RAG Document Retrieval | Completed |
| Phase 6 | Confidence Estimation and Automatic Escalation | Completed |
| Phase 7 | Performance Monitoring and Self-Optimization | Upcoming |
| Phase 8 | Streamlit Dashboard | Upcoming |

## Technologies Used

- **Programming Language:** Python 3.12
- **AI Model:** Ollama – Llama 3.2
- **LLM Integration:** Ollama Python Library
- **Embedding Model:** Sentence Transformers (`all-MiniLM-L6-v2`)
- **Vector Database:** ChromaDB
- **Document Processing:** PyPDF
- **Development Environment:** VS Code
- **Version Control:** Git and GitHub

## Project Structure

```text
IntelliRoute/
│
├── src/
│   └── intelliroute/
│       ├── __init__.py
│       ├── main.py
│       │
│       ├── core/
│       │   ├── __init__.py
│       │   └── complexity_estimator.py
│       │
│       ├── routing/
│       │   ├── __init__.py
│       │   └── route_planner.py
│       │
│       ├── llm/
│       │   ├── __init__.py
│       │   └── llm_engine.py
│       │
│       ├── tools/
│       │   ├── __init__.py
│       │   └── calculator_tool.py
│       │
│       ├── rag/
│       │   ├── __init__.py
│       │   ├── document_loader.py
│       │   ├── text_chunker.py
│       │   ├── embedding_engine.py
│       │   ├── vector_store.py
│       │   ├── retriever.py
│       │   └── rag_generator.py
│       │
│       └── verification/
│           ├── __init__.py
│           ├── confidence_checker.py
│           ├── response_verifier.py
│           └── escalation_engine.py
│
├── data/
│   └── python_notes.txt
│
├── tests/
├── rag_storage/          # Local ChromaDB storage (not committed)
├── requirements.txt
├── .gitignore
└── README.md
```

*Note: `venv/` and `rag_storage/` are local directories and should be excluded from Git using `.gitignore`.*

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Nandinip-dev/IntelliRoute.git
cd IntelliRoute
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Install and Start Ollama

Download and install Ollama from:

https://ollama.com/

Pull the required model:

```bash
ollama pull llama3.2
```

Make sure the Ollama service is running before starting IntelliRoute.

### 6. Run the Application

From the project root directory, run:

```powershell
$env:PYTHONPATH = "src"
python -m intelliroute.main
```

**Important:** The `PYTHONPATH` command makes the `src` directory available to Python so it can locate the `intelliroute` package.

## Example Queries

### 1. General AI Query

```text
What is Artificial Intelligence?
```

Expected route: `fast_llm` (depending on complexity classification).

### 2. Calculator Query

```text
Calculate 25% of 800.
```

Expected calculation result: `200`.

### 3. Document-Based Query

```text
Explain inheritance from my notes.
```

Expected route: `rag -> fast_llm` (depending on complexity classification).

### 4. Complex Query

```text
Analyze the differences between machine learning and deep learning.
```

Expected route: `advanced_llm -> verifier` (depending on detected requirements and verification flow).

## Current Limitations

- Complexity estimation currently uses predefined keywords.
- Fast, medium, and advanced LLM routes currently use the same Ollama model.
- Confidence estimation is heuristic-based and is not a calibrated probability of correctness.
- LLM-based verification may occasionally produce incorrect judgments.
- PDF extraction currently supports selectable text; scanned PDFs requiring OCR are not yet supported.
- Automatic escalation currently performs a limited retry.
- Performance-based adaptive routing is not yet implemented.

## Upcoming Improvements

- Performance monitoring and execution-time tracking.
- Dynamic route optimization based on execution history.
- Improved confidence estimation and verification.
- Streamlit-based interactive dashboard.
- Support for additional AI models and routing strategies.

## Project Status

**Current Status: Six Development Phases Completed**

IntelliRoute is an ongoing learning and development project exploring intelligent query routing, local LLM integration, Retrieval-Augmented Generation (RAG), tool execution, response verification, and adaptive AI inference.

## GitHub Repository

https://github.com/Nandinip-dev/IntelliRoute