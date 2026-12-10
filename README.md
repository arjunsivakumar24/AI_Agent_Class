# AI Agent Class

Hands-on exercises covering LLM API fundamentals, local model hosting with Ollama, prompt engineering (zero-shot vs. few-shot), structured JSON output validation, Retrieval-Augmented Generation (RAG), and Tool Calling with the Model Context Protocol (MCP).

---

## Folder Structure

```text
ai_agent_class/
├── DAY-1/
│   ├── groq/
│   │   ├── 1_groq_demo.py
│   │   ├── 1_groq_demo_output.txt
│   │   ├── 2_groq_message_response.py
│   │   ├── 2_groq_message_response_output.txt
│   │   ├── 3_groq_chat.py
│   │   ├── 3_groq_chat_output.txt
│   │   ├── request_api.py
│   │   ├── request_api_output.txt
│   │   └── venv_setup.txt
│   └── ollama/
│       ├── ollama_windows_powershell_guide.md
│       └── ollama_output.txt
├── DAY-2/
│   ├── compare.py
│   ├── compare_output.txt
│   ├── json_test.py
│   ├── json_test_output.txt
│   └── ticket.json
├── DAY-3/
│   └── R-A-G.ipynb
├── DAY-4/
│   └── Tool-calling--MCP.ipynb
├── src/
│   └── ai_agent_class/
│       └── __init__.py
├── .env                  # Local environment variables (not committed)
├── .python-version
├── pyproject.toml
├── requirement.txt
├── uv.lock
└── README.md
```

---

## Installation & Setup

### Prerequisites
- **Python 3.13+** (specified in `pyproject.toml`)
- A **Groq API Key** from [console.groq.com/keys](https://console.groq.com/keys)

### 1.Using `uv` 
```powershell
# Install project dependencies from pyproject.toml / uv.lock
uv sync

# Install the Groq plugin for the llm library
uv pip install llm-groq
```



# 2. Allow PowerShell scripts for the current session
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process

# 3. Activate the virtual environment
.\.venv\Scripts\Activate.ps1

# 4. Upgrade pip and install dependencies
python -m pip install --upgrade pip
pip install -r requirement.txt
pip install llm-groq python-dotenv
```

### Configure Your API Key
Create a `.env` file in the project root (`ai_agent_class/.env`) and add your Groq API key:
```env
GROQ_API_KEY=your_groq_api_key_here
```
*(Alternatively, you can store the key with the `llm` CLI using `llm keys set groq`.)*

---

## DAY-1: LLM Foundations (Groq & Ollama)

Day 1 introduces how to call cloud-hosted LLMs via Python and REST APIs, as well as how to run models locally.

### `DAY-1/groq/`
| File | What the Program Does | Concept Covered |
| :--- | :--- | :--- |
| `1_groq_demo.py` | Loads `.env`, initializes `groq/openai/gpt-oss-120b` via `llm.get_model()`, sends a single prompt, and prints the response. | **Basic LLM Inference / Single-Turn Prompting** |
| `2_groq_message_response.py` | Makes two separate `model.prompt()` calls (`"What is a Python list?"` and `"What is a Python dictionary?"`) passing a `system` instruction (`tutor_rule`) each time. | **System Prompts & Stateless API Calls** (each request is independent and has no memory of prior calls) |
| `3_groq_chat.py` | Creates a `model.conversation()` object and sends two sequential `chat.prompt()` turns where the second question builds on the first. | **Stateful Multi-Turn Chat / Conversation Memory** (prior user and assistant turns are sent along with new prompts) |
| `request_api.py` | Sends a raw HTTP `POST` request to `https://api.groq.com/openai/v1/chat/completions` using `requests` with `GROQ_API_KEY` in the `Authorization` header and prints the raw JSON response. | **Direct REST API Integration** (understanding the underlying OpenAI-compatible request/response payload without wrapper libraries) |
| `venv_setup.txt` | Step-by-step PowerShell commands to create a `.venv` and install `llm` + `llm-groq`. | **Python Environment Setup** |

*(Each `.py` script has a matching `*_output.txt` file with sample terminal output.)*

### `DAY-1/ollama/`
| File | What It Contains | Concept Covered |
| :--- | :--- | :--- |
| `ollama_windows_powershell_guide.md` | Student guide for installing Ollama on Windows, pulling `llama3.2`, chatting in PowerShell, and querying `http://localhost:11434`. | **Local LLM Inference & Offline Model Serving** |
| `ollama_output.txt` | Sample output from running Ollama locally. | **Local Execution Verification** |

---

## DAY-2: Prompt Engineering & Structured Outputs

Day 2 applies LLMs to a practical **support ticket routing** task, comparing prompting strategies and enforcing machine-readable JSON outputs.

| File | What the Program / Data Does | Concept Covered |
| :--- | :--- | :--- |
| `ticket.json` | Contains 11 labeled customer support tickets (`id`, `text`, `label`) across three categories: `Billing`, `Technical`, and `Account`. | **Labeled Evaluation Dataset** |
| `compare.py` | Loads `ticket.json` and runs each ticket through `groq/openai/gpt-oss-120b` at `temperature=0` using two system prompts: **Zero-Shot** (instructions only) and **Few-Shot** (instructions + 3 labeled examples). Prints per-ticket predictions and the final routing score (`score/11`). | **Zero-Shot vs. Few-Shot Prompting & Deterministic Evaluation** (`temperature=0`) |
| `json_test.py` | Prompts the model with few-shot JSON examples to classify each ticket in `ticket.json` and return `{"category": "<label>"}`. Parses every response with `json.loads()` and checks that it is a dictionary containing `"category"`. | **Structured JSON Output & Schema Validation** |
| `compare_output.txt` / `json_test_output.txt` | Saved sample outputs from running the Day 2 evaluation scripts. | **Experiment Logging** |

### Running Day 2 Scripts
```powershell
python DAY-2\compare.py
python DAY-2\json_test.py
```

---

## DAY-3: Retrieval-Augmented Generation (RAG)

Day 3 explores how to ground LLM responses in external policy documents using a Jupyter/Kaggle notebook (`Qwen/Qwen2.5-3B-Instruct` on GPU or `1.5B` on CPU, plus `sentence-transformers/all-MiniLM-L6-v2` embeddings).

| File | What the Notebook Does | Concept Covered |
| :--- | :--- | :--- |
| `R-A-G.ipynb` | Compares ungrounded **No-RAG** answers against grounded responses using AcmeCloud support policies (`POL-01`–`POL-05`). Covers policy chunking, keyword-overlap vs. MiniLM cosine-similarity vector retrieval, grounded prompting with citations, a `TOP_K` (1, 2, 3) student lab, and context-dilution effects. | **Retrieval-Augmented Generation (RAG), Chunking, Semantic Embeddings vs. Keyword Search, Grounding & `top-k` Tuning** |

### Running Day 3 Notebook
- Open `DAY-3/R-A-G.ipynb` in Jupyter or Kaggle (GPU with internet enabled recommended for downloading `Qwen2.5-3B-Instruct` and `all-MiniLM-L6-v2`).
- Requires `torch`, `transformers`, and `sentence-transformers`.

---

## DAY-4: Tool Calling & Model Context Protocol (MCP)

Day 4 shows how to give an LLM access to live data and external actions—first via direct function calling, then through a standardized **Model Context Protocol (MCP)** client-server architecture.

| File | What the Notebook Does | Concept Covered |
| :--- | :--- | :--- |
| `Tool-calling--MCP.ipynb` | Builds an AcmeCloud support assistant using local Qwen + generated `acme_data.py` and `acme_server.py`. Implements `<tool_call>` parsing/validation, an async stdio MCP client (`connect()`, `list_tools()`, `call_tool()`), MCP resources & prompts, and a host `READ_ONLY` permission policy that blocks unauthorized actions like `unlock_account`. | **LLM Tool/Function Calling, Model Context Protocol (MCP) Discovery & Execution, MCP Resources/Prompts, and Host Authorization Policies** |

### Running Day 4 Notebook
- Open `DAY-4/Tool-calling--MCP.ipynb` in Jupyter or Kaggle (the first cell installs `mcp[cli]` via `%pip install -q --upgrade "mcp[cli]"`).
- Run cells in order so `acme_data.py` and `acme_server.py` are created before launching the MCP client session.
