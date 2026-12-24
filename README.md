# Building with the Claude API

My notebooks and exercises from Anthropic's [**Claude with the Anthropic API**](https://anthropic.skilljar.com/claude-with-the-anthropic-api) course. Each folder lines up with a section of the course, and the notebooks inside are numbered in lesson order.

## Contents

### 01 · Accessing Claude with the API
| Notebook | Lesson |
|---|---|
| `01_making_a_request.ipynb` | Making a request |
| `02_multi_turn_conversations.ipynb` | Multi-turn conversations |
| `03_chat_exercise.ipynb` | Chat exercise: a looping terminal chatbot |
| `04_system_prompts_ai_tutor.ipynb` | System prompts: steering Claude to act as a math tutor |
| `05_system_prompts_exercise.ipynb` | System prompts exercise |
| `06_temperature.ipynb` | Temperature |
| `07_response_streaming.ipynb` | Response streaming |
| `08_structured_data.ipynb` | Structured data |
| `09_structured_data_exercise.ipynb` | Structured data exercise |

### 02 · Prompt Evaluation
| Notebook | Lesson |
|---|---|
| `01_generating_test_datasets.ipynb` | Generating test datasets |
| `02_running_the_eval.ipynb` | Running the eval |
| `03_model_based_grading.ipynb` | Model-based grading |
| `04_code_based_grading.ipynb` | Code-based grading |
| `05_prompt_eval_exercise.ipynb` | Exercise on prompt evals |

### 03 · Prompt Engineering Techniques
| Notebook | Lesson |
|---|---|
| `01_prompt_engineering.ipynb` | Baseline prompt and evaluation pipeline (`.py` export included) |
| `02_being_clear_and_direct.ipynb` | Being clear and direct |
| `03_being_specific.ipynb` | Being specific |
| `04_structure_with_xml_tags.ipynb` | Structure with XML tags |
| `05_prompting_exercise.ipynb` | Exercise on prompting |

`dataset.json`, `output.json` and `output.html` are the eval dataset and the generated evaluation report.

### 04 · Tool Use with Claude
| Notebook | Lesson |
|---|---|
| `01_tool_use.ipynb` | Tool functions, schemas, message blocks, tool results and multi-turn tool use |
| `02_fine_grained_tool_calling.ipynb` | Streaming tool calls and fine-grained tool calling |
| `03_text_edit_tool.ipynb` | The text editor tool (`main.py` and `test.py` were written by Claude using it) |

### 05 · RAG and Agentic Search
| Notebook | Lesson |
|---|---|
| `01_text_chunking_and_embeddings.ipynb` | Text chunking strategies (by character, sentence and section), text embeddings with Voyage AI, and a custom `VectorIndex` |
| `02_vector_database.ipynb` | The full RAG flow: chunk `report.md` by section, embed each chunk, store it in the vector index and run a semantic query ("What did the software engineering department do last year?") |
| `03_vector_db.ipynb` | The same pipeline run with an exact-ID query ("What happened with INC-2023-Q4-011?"), showing where embedding search struggles with specific identifiers |
| `004_bm25.ipynb` | BM25 lexical search: a from-scratch `BM25Index` (tokenizing, IDF, term-frequency scoring and score normalization) searched with the same incident-ID query |
| `05_Hybrid_Rag_Implementation.ipynb` | A multi-index (hybrid) RAG pipeline: a `Retriever` runs the `VectorIndex` and `BM25Index` together and merges their rankings with reciprocal rank fusion (RRF) |

`report.md` is the sample document every notebook in this section searches, and `VoyageAI_API_Key_Directions.pdf` covers setting up a Voyage AI key for embeddings.

**What the BM25 notebook shows:** for the incident-ID query, BM25 ranks *Section 2: Software Engineering* above *Section 10: Cybersecurity*. That isn't a bug. Section 2 mentions `INC-2023-Q4-011` three times and Section 10 mentions it twice, and BM25 only counts matching words. Semantic search and lexical search each miss something, which is why the hybrid notebook combines them.

**What the hybrid notebook shows:** with RRF (`k_rrf = 60`), Section 2 and Section 10 come out in an exact tie (score 0.0325, which is 1/61 + 1/62). One index ranks Section 2 first and Section 10 second, and the other index ranks them the other way around, so the fusion scores them equally. Methodology is a distant third. The hybrid retriever puts both sections that are relevant to the incident at the top, and neither index's mistakes push either one down.

**Voyage AI free tier:** without a payment method, Voyage allows 3 requests and 10K tokens per minute. The hybrid notebook adds every chunk with `retriever.add_documents([...])`, which embeds the whole report in **one** request instead of one request per chunk.

### 06 · Features of Claude
| Notebook | Lesson |
|---|---|
| `001_thinking_complete.ipynb` | Extended thinking, updated for current models and the current SDK: adaptive thinking (`thinking: {"type": "adaptive", "display": "summarized"}`) controlled by `output_config.effort` instead of a fixed `budget_tokens` |
| `02_images.ipynb` | Image support: sends a base64-encoded satellite image (`images/prop7.png`) with a step-by-step prompt that assesses wildfire risk from tree overhang and gives a 1–4 Fire Risk Rating |
| `03_pdf_support.ipynb` | Document blocks and citations: loads `earth.pdf`, then asks a question about a short plain-text article with citations turned on |
| `04_prompt_caching_in_action.ipynb` | Prompt caching: puts cache breakpoints on the tool schemas and a long system prompt, so repeat requests reuse them (2,768 input tokens read from the cache in the saved run) |
| `05_Code_Execution_And_Files_Api.ipynb` | Code execution and the Files API: uploads `streaming.csv`, has Claude analyze churn drivers in a sandboxed container, then downloads the chart it generates |

**What the thinking notebook shows:** with `claude-haiku-5-5` at `"medium"` effort, the prompt "Write up a one paragraph guide to recursion" returned **0 thinking tokens** and only a text block. Adaptive thinking lets the model decide whether to think at all, and a simple prompt doesn't need it. A harder prompt or a higher `effort` (`"high"`, `"xhigh"`, `"max"`) is needed to see a `thinking` block.

**What the images notebook shows:** for `prop7.png`, Claude found the L-shaped main residence in a forest clearing, estimated that roughly 25–30% of the roof is under overhanging branches, noted a continuous canopy and possible fuel ladders, and gave a **Fire Risk Rating of 3 (High Risk)**. It also flagged that the image is low-resolution and shadowed, so the rating should be confirmed with a ground-level inspection. `images/` holds the seven sample property images (`prop1.png`–`prop7.png`).

Even though the call didn't turn thinking on, `claude-haiku-5-5` used **948 thinking tokens** and returned a thinking block with its text left empty. On this model thinking appears to be on by default, and the thinking text is hidden unless you set `display: "summarized"`.

**What the code execution notebook shows:** Claude analyzed 500 streaming customers (38.6% churned) and saved its chart to `outputs/churn_drivers_summary.png`. Customers with 3–6 service contacts churned at 49%, against 25% for those with 0–2, and customers in the lowest viewing-hours quartile churned at 54%, against 22% in the highest. The models were only modestly predictive (cross-validated ROC-AUC of about 0.65), so the results point to patterns, not to which individual customers will leave.

A run can generate more than one file, so `download_file()` saves each one under its own name. `chat()` also resumes when a long run stops with `pause_turn`, reusing the same container.

### 07 · Model Context Protocol
`cli_project-nyyqxfy9/` is the course's MCP Chat project: a command-line chat app that connects Claude to a small document server over MCP.

| File | What it does | Status |
|---|---|---|
| `mcp_server.py` | MCP server with six in-memory sample documents | Done: tools (`read_doc_contents`, `edit_document`), document resources, and the `format` and `summarize` prompts |
| `mcp_client.py` | Client that the chat app uses to talk to the server | Done: tools, prompts and resources |
| `main.py`, `core/` | The chat app itself | Provided by the course |

In the chat app:
- `@report.pdf` adds that document's text to your question. Leave a space after the name, because the app looks for an exact match.
- `/format plan.md` has Claude rewrite the document in markdown using the `edit_document` tool.
- `/summarize report.pdf` has Claude read the document and reply with a short summary.

Documents are kept in memory, so edits are lost when the app restarts.

To run it, you need Python 3.10–3.13 and a `.env` file that sets `ANTHROPIC_API_KEY` and `CLAUDE_MODEL`:

```bash
cd 07_model_context_protocol/cli_project-nyyqxfy9
pip install uv
python -m uv venv
python -m uv pip install -e .
python -m uv run main.py                    # start the chat app
python -m uv run mcp_client.py              # list the server's tools
python -m uv run mcp dev mcp_server.py      # test the server in the MCP Inspector (needs Node.js)
```

### 08 · Claude Code in Action *(in progress)*
`app_starter-d6m4umxy/` is a starter project for practicing with Claude Code: a small MCP server that gives AI assistants document tools.

| File | What it does |
|---|---|
| `CLAUDE.md` | Project guide for Claude Code: commands, architecture and how to define MCP tools |
| `main.py` | Creates the MCP server and registers its tools: `add` and `document_path_to_markdown` |
| `tools/document.py` | `document_path_to_markdown` converts a PDF or Word (`.docx`) file to markdown with MarkItDown, and raises a clear error if the file is missing, unsupported, empty or corrupt |
| `tests/test_document.py` | 16 pytest tests covering conversion, bad files and tool registration |

To run the tests, you need Python 3.10–3.13 and uv:

```bash
cd 08_claude_code_in_action/app_starter-d6m4umxy
uv run pytest
```

## Notes on newer models and SDK versions
The course was recorded against older models and an older `anthropic` SDK. A few course examples need changes to run today:

- **Extended thinking:** `thinking: {"type": "enabled", "budget_tokens": N}` returns a 400 error on Claude Opus 4.7 and later. Use `{"type": "adaptive"}` with `output_config: {"effort": ...}`. Older models such as `claude-haiku-4-5` still accept the budget form.
- **`temperature`:** the current SDK's `messages.create()` no longer takes a `temperature` argument and raises a `TypeError` if you pass one. Notebooks that set it, like `06_temperature.ipynb` in section 01, need it removed to run on SDK 2.x.
- **Model IDs** use hyphens, not dots: `claude-opus-5-5`, not `claude-opus-5.5`.
- **The client attribute is `client.messages`**, not `client.message`.

## Setup

```bash
git clone https://github.com/AHayslip23/building-with-claude-api.git
cd building-with-claude-api
pip install -r requirements.txt
```

Copy `.env.example` to `.env` in the repo root and add your keys:

```
ANTHROPIC_API_KEY=...
VOYAGE_API_KEY=...
```

Each notebook calls `load_dotenv()`, which finds the `.env` file in the root folder. Then open any notebook with `jupyter lab`.

## Tech
Python · Jupyter · Anthropic Python SDK · Voyage AI embeddings · BM25 · Reciprocal rank fusion · Extended/adaptive thinking · Code execution and Files API · Model Context Protocol (MCP) · Claude Code · MarkItDown · pytest · uv

## Changelog
See [CHANGELOG.md](CHANGELOG.md) for what changed in each commit.
