# Changelog

All notable changes to this repository are listed here, newest first.

## Section 08 complete, 2026-12-24
### Changed
- README: marked section 08 (Claude Code in Action) complete.

## Section 07 complete, 2026-12-24
### Changed
- README: marked section 07 (Model Context Protocol) complete and added the `/summarize` command.
- CHANGELOG: added the Commit #12 entry.

## Commit #12 (`a73a5d8`): Summarize prompt, 2026-12-24
### Added
- `07_model_context_protocol/cli_project-nyyqxfy9/mcp_server.py`: a `summarize` prompt that asks Claude to read a document with `read_doc_contents` and reply with a short summary, without editing it. The chat app runs it with `/summarize <document>`. This was the last TODO in the MCP project.

## Fixes to `edit_document` and `CLAUDE.md`, 2026-12-24
### Fixed
- `07_model_context_protocol/cli_project-nyyqxfy9/mcp_server.py`: `edit_document` now raises an error when `old_str` is empty or isn't in the document, and returns a confirmation when an edit works. Its "Doc with in" error message now says "Doc with id". This resolves the known issues listed under Commit #9.
- `08_claude_code_in_action/app_starter-d6m4umxy/CLAUDE.md`: now lists `document_path_to_markdown` as a registered tool.

## README and changelog update, 2026-12-24
### Changed
- README: updated section 07 now that resources and the `format` prompt work, added section 08 (Claude Code in Action), and updated the tech list.
- CHANGELOG: added the entries for the three commits below.

## Commit #11 (`0e4b266`): Document conversion tool, 2026-12-24
### Added
- `08_claude_code_in_action/app_starter-d6m4umxy/tools/document.py`: `document_path_to_markdown`, a tool that converts a PDF or DOCX file on disk to markdown.
  - Accepts upper- or lowercase file extensions.
  - Raises an error for missing, unsupported, empty or corrupt files. MarkItDown can return a corrupt file as plain text, so the tool checks the file's contents first.
- `tests/test_document.py`: tests for the new tool, bringing the total to 16, all passing.
- `tests/fixtures/mcp_docs.md`: a markdown version of the sample document.

### Changed
- `main.py`: registered `document_path_to_markdown` with the MCP server.

## Claude Code in Action starter app (`b000367`), 2026-12-24
### Added
- `08_claude_code_in_action/app_starter-d6m4umxy/`: the document tools MCP server starter project, which starts section 08 (Claude Code in Action).
  - `CLAUDE.md`: a project guide for Claude Code covering commands, architecture, and how to define MCP tools.

## Commit #10 (`ad5503e`): MCP resources and prompts, 2026-12-24
### Added
- `07_model_context_protocol/cli_project-nyyqxfy9/mcp_server.py`:
  - Resources `docs://documents` (lists all document IDs) and `docs://documents/{doc_id}` (returns one document's text).
  - A `format` prompt that asks Claude to rewrite a document in markdown.
- `mcp_client.py`: implemented `list_prompts()`, `get_prompt()` and `read_resource()`, which finishes the client. The chat app's `@document` mentions and `/format` command now work.

### Fixed (in `mcp_server.py` before committing)
- The `format` prompt was missing its `f` prefix, so Claude received the literal text `{doc_id}` and asked for a real document ID.

### Known issues
- ~~`edit_document` still has the two problems listed under Commit #9.~~ Fixed later the same day.
- ~~Still to do: the server's summarize prompt.~~ Done in Commit #12.

## Section 06 complete, 2026-12-22
### Changed
- README: marked section 06 (Features of Claude) complete, and added `03_pdf_support.ipynb` and `04_prompt_caching_in_action.ipynb`, which were missing from its table.

## README and changelog update, 2026-12-22
### Changed
- README: added the code execution notebook and its churn results to section 06, added section 07 (Model Context Protocol) with file status and run instructions, and updated the tech list.
- CHANGELOG: added the Commit #8 and Commit #9 entries.

## Commit #9 (`9946e0e`): MCP client tool calls, 2026-12-22
### Added
- `07_model_context_protocol/cli_project-nyyqxfy9/mcp_client.py`: implemented `list_tools()` and `call_tool()`, so the client can use the server's tools.

### Changed
- `mcp_client.py`: the test `main()` now lists the server's tools instead of doing nothing, and starts the server with `sys.executable` so it doesn't need `uv` on the PATH.
- `mcp_client.py`: removed the `asyncio.set_event_loop_policy(...)` call, which is deprecated since Python 3.14 and set what is already the Windows default.
- `mcp_server.py`: removed the TODO comments for the two finished tools.

### Known issues
- ~~`edit_document` reports success even when `old_str` isn't in the document, and its error message says "Doc with in" instead of "Doc with id".~~ Fixed 2026-12-24.
- ~~Still to do: the server's resources and prompts, and `list_prompts()`, `get_prompt()` and `read_resource()` in the client.~~ Done in Commit #10, except the summarize prompt, which was added in Commit #12.

## Commit #8 (`16cd780`): Code execution fixes and MCP project, 2026-12-22
### Added
- `07_model_context_protocol/cli_project-nyyqxfy9/`: the course's MCP Chat starter project, which starts section 07 (Model Context Protocol).
  - `mcp_server.py`: wrote the `read_doc_contents` and `edit_document` tools.
- `06-features-of-claude/outputs/churn_drivers_summary.png`: the chart Claude generated in the code execution notebook.

### Fixed (in `06-features-of-claude/05_Code_Execution_And_Files_Api.ipynb`)
- Every generated file was saved as `churn_analysis.png`, so a Python script Claude also produced overwrote the chart. `download_file()` now saves each file under its own name in `outputs/`, creating the folder if needed.
- `chat()` and `add_user_message()` were never defined in the notebook, so it failed after a kernel restart. Both are now included.

### Changed
- `05_Code_Execution_And_Files_Api.ipynb`: `chat()` resumes after `pause_turn` in the same container, the results loop prints Claude's written analysis and any execution errors, and the last cell displays only image files.
  - Result: 500 customers, 38.6% churned. Service contacts were the strongest signal (49% churn at 3–6 contacts, 25% at 0–2). Cross-validated ROC-AUC was about 0.65.

## Commit #6: Fix thinking argument in the images notebook, 2026-11-13
### Fixed
- `06-features-of-claude/02_images.ipynb`: renamed the `chat()` argument `thinking_efforts` to `thinking_effort` so it matches the name used in the function body. `chat(..., thinking=True)` no longer raises a `NameError`. This resolves the known issue listed under Commit #5.

### Changed
- CHANGELOG: added this entry, added the Commit #5 hash and marked its known issue as fixed.

## Commit #5 (`f3a163f`): Image support, 2026-11-13
### Added
- `06-features-of-claude/02_images.ipynb`: the image support lesson.
  - Loads `images/prop7.png`, base64-encodes it, and sends it as an `image` content block together with a five-step wildfire-risk prompt (residence identification, tree overhang, fire risk, defensible space, 1–4 rating).
  - Model: `claude-haiku-5-5`. Result: Fire Risk Rating **3 (High Risk)**, with about 25–30% roof overhang, a continuous canopy and possible fuel ladders. Claude flagged that the low resolution limits confidence.
  - Usage: 2,255 input tokens and 1,498 output tokens, including 948 thinking tokens even though `thinking` wasn't turned on.
- `06-features-of-claude/images/prop1.png`–`prop7.png`: the course's seven sample satellite images of properties.

### Known issues
- ~~In `chat()`, the argument is named `thinking_efforts` but the body uses `thinking_effort`, so `chat(..., thinking=True)` raises a `NameError`.~~ Fixed in Commit #6.

### Changed
- README: added `02_images.ipynb` to section 06, summarized the fire-risk result, and noted that Haiku 5.5 thinks by default with the thinking text hidden.

## Commit #4 (`552fb55`): Extended thinking, 2026-11-13
### Added
- `06-features-of-claude/001_thinking_complete.ipynb`: the extended thinking lesson, which starts section 06 (Features of Claude).
  - Model: `claude-haiku-5-5`.
  - `chat()` helper with a `thinking` switch that sends `thinking: {"type": "adaptive", "display": "summarized"}` and `output_config: {"effort": thinking_effort}` (default `"medium"`).
  - Result: "Write up a one paragraph guide to recursion" came back with `thinking_tokens=0` and a single text block. Adaptive thinking skipped thinking because the prompt was simple.
  - Includes the course's redacted-thinking test string (`thinking_test_str`), which isn't used yet.

### Fixed (in the thinking notebook before committing)
- `AttributeError: 'Anthropic' object has no attribute 'message'`: changed `client.message.create` to `client.messages.create`.
- Model ID `"claude-opus-5.5"` → hyphenated IDs (`claude-opus-5-5`); the final notebook uses `claude-haiku-5-5`.
- `TypeError: Messages.create() got an unexpected keyword argument 'temperature'`: the `anthropic` 2.x SDK no longer accepts `temperature`, so it was removed from the request parameters. The `temperature` argument stays in `chat()` so older calls still run.
- `400: "thinking.type.enabled" is not supported for this model`: replaced the course's `{"type": "enabled", "budget_tokens": 1024}` with adaptive thinking plus `output_config.effort`, and replaced the `thinking_budget` argument with `thinking_effort`.

### Changed
- `01-accessing-claude-with-the-api/01_making_a_request.ipynb`: only the Python version recorded in the notebook's settings changed (3.12.13 → 3.12.16). No code changed.
- README: added section 06 with the thinking notebook and its result, added a "Notes on newer models and SDK versions" section (adaptive thinking, the removed `temperature` argument, hyphenated model IDs, `client.messages`) and added extended/adaptive thinking to the tech list.

## Commit #3 (`e205360`): Hybrid RAG, 2026-11-13
### Added
- `05-rag-and-agentic-search/05_Hybrid_Rag_Implementation.ipynb`: the multi-index RAG pipeline, which finishes the RAG and Agentic Search section.
  - `VectorIndex` (Voyage `voyage-3-large` embeddings, cosine or Euclidean distance) and `BM25Index`, combined behind a `SearchIndex` protocol.
  - A `Retriever` that sends each query to every index, collects the top `k * 5` from each, and merges them with reciprocal rank fusion (`k_rrf = 60`).
  - Result for "What happened with INC-2023-Q4-011?": Section 2 (Software Engineering) and Section 10 (Cybersecurity) tie at 0.0325 (1/61 + 1/62) because each index ranks them in the opposite order, and Methodology is third at 0.0310.

### Fixed (in the hybrid notebook before committing)
- **Voyage `RateLimitError`:** the free tier (no payment method) allows 3 requests and 10K tokens per minute. Adding chunks one at a time with `add_document` made one embedding request per chunk and hit the limit. The notebook now calls `retriever.add_documents([...])` once, which embeds every chunk in a single request.
- `retriever.add_documents(...)` was passed a generator instead of a list. Added the square brackets so it gets a list, which both indexes need (a generator can only be read once).
- The search cell printed `results` without first creating it with `retriever.search(...)`.
- `VectorIndex`: fixed the `LIst` typo, `contents.appends` → `append`, the `search(self, query, Any, k)` signature → `query: Any`, `sort(ley=...)` → `key=`, `distance[:k]` → `distances[:k]`, and the `consine_similarity` misspelling.
- `Retriever.search`: `scored_docs = List[...] = [...]` → `scored_docs: List[...] = [...]`.
- `BM25Index`: the missing `]` in the `tokenizer` type hint (a SyntaxError), `self.documents = List[...]` → `:`, the `_update_stat_add` / `_update_stats_add` name mismatch, and missing underscores on `_doc_len`, `_doc_freqs`, `_build_index()` and `_avg_doc_len`.

### Changed
- README: added the hybrid notebook, explained the RRF tie and the Voyage free-tier limits, marked the RAG section complete and added reciprocal rank fusion to the tech list.

## README and changelog update (`b6d0ab1`), 2026-11-12
### Added
- `CHANGELOG.md` (this file).

### Changed
- README: added `03_vector_db.ipynb` and `004_bm25.ipynb` to the RAG section table, explained the BM25 ranking result, added BM25 to the tech list and linked this changelog.

## Commit #2 (`7826d74`), 2026-11-12
### Added
- `05-rag-and-agentic-search/03_vector_db.ipynb`: the vector-database pipeline from `02_vector_database.ipynb`, rerun with the exact-ID query "What happened with INC-2023-Q4-011?" to test semantic search on a specific identifier.
- `05-rag-and-agentic-search/004_bm25.ipynb`: BM25 lexical search with a from-scratch `BM25Index` class (tokenizer, document frequencies, IDF, BM25 scoring and exponential score normalization), searched with the same incident-ID query.

### Fixed (in `004_bm25.ipynb` before committing)
- `search()` returned after scoring only the first chunk because its sort, normalize and return steps were indented inside the scoring loop, so the search printed no results. All chunks are now scored before ranking.
- Renamed `__len` to `__len__`, so `len(store)` and the class's `__repr__` work.
- `_calculate_idf` now resets `self._idf` (it was resetting a misspelled `self.idf`).
- `_build_index` now sets `self._avg_doc_len` (it was setting a misspelled `self.avg_doc_len`).

## Commit #1 (`89abe8b`), 2026-11-12
### Added
- `05-rag-and-agentic-search/01_text_chunking_and_embeddings.ipynb`: the newest version of the text-chunking notebook, extended with Voyage AI embeddings (`generate_embedding`) and a custom `VectorIndex`.
- `05-rag-and-agentic-search/02_vector_database.ipynb`: the full RAG flow, which chunks `report.md` by section, embeds the chunks, stores them in the vector index and runs a semantic query (previously `003_vectordb.ipynb`).

### Removed
- `05-rag-and-agentic-search/01_text_chunking.ipynb`, replaced by the expanded `01_text_chunking_and_embeddings.ipynb`.

### Changed
- README: updated the RAG section table for the new notebooks.
- Repo housekeeping (not tracked in git): moved everything into the `building-with-claude-api` clone and removed the duplicate copies from the parent folder.

## Initial commit (`b2019bd`), 2026-11-12: "Organize Claude API course notebooks by section"
### Added
- Notebooks from the first five course sections, organized into numbered folders that match the course outline:
  - `01-accessing-claude-with-the-api/`: 9 notebooks (requests, multi-turn chat, system prompts, temperature, streaming, structured data and exercises)
  - `02-prompt-evaluation/`: 5 notebooks (test datasets, running evals, model- and code-based grading, exercise) plus `dataset.json`
  - `03-prompt-engineering-techniques/`: 5 notebooks (baseline, clear and direct, being specific, XML tags, exercise), a `.py` export, `dataset.json` and the `output.json` / `output.html` eval report
  - `04-tool-use-with-claude/`: 3 notebooks (tool use, fine-grained tool calling, text editor tool) plus `main.py` / `test.py` written by the text editor tool
  - `05-rag-and-agentic-search/`: `01_text_chunking.ipynb`, `report.md` and `VoyageAI_API_Key_Directions.pdf`
- `README.md` with a per-section table of notebooks and setup instructions.
- `.gitignore`, which leaves out `.env`, `.ipynb_checkpoints/`, `.backups/`, `__pycache__/` and `Untitled*.ipynb`.
- `.env.example` (key names only) and `requirements.txt`.

### Changed
- Renamed the notebooks from their original names to numbered snake_case names in lesson order (for example, `Make a Request using Claude.ipynb` became `01_making_a_request.ipynb`) and fixed the "Strcutured" typo.

### Security
- Checked every notebook and script for hard-coded API keys before the first commit; keys live only in the git-ignored `.env`.
