# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

```bash
# Setup
uv venv
.venv\Scripts\activate          # Windows; elsewhere: source .venv/bin/activate
uv pip install -e .

# Start the MCP server (stdio transport, so it waits on stdin for a client)
uv run main.py

# Tests
uv run pytest
uv run pytest tests/test_document.py::TestBinaryDocumentToMarkdown::test_binary_document_to_markdown_with_pdf
```

No linter or formatter is configured.

`uv run` syncs the environment to `uv.lock`, while `uv pip install -e .` ignores the lockfile and resolves the newest versions `pyproject.toml` allows. Package versions can therefore differ depending on which was run last.

## Architecture

This is an MCP server (`FastMCP`, named "docs") that exposes document tools to AI assistants.

- `tools/` holds plain Python functions with no MCP dependency, so tests import and call them directly without a server.
- `main.py` creates the server and is the only place tools are registered, using `mcp.tool()(my_function)`. A function in `tools/` is not exposed to clients until it is imported and registered there.

Currently `add` and `document_path_to_markdown` are registered. `document_path_to_markdown` in `tools/document.py` takes a file path, checks that the file is a valid PDF or DOCX, and converts it using `binary_document_to_markdown`, an unregistered helper that wraps MarkItDown. The helper takes raw bytes and a file type (`"docx"` or `"pdf"`), not a file path. Only MarkItDown's `docx` and `pdf` extras are installed; other formats may need another extra in `pyproject.toml`.

Tests use real documents in `tests/fixtures/`.

## Code style

- Always apply appropriate types to function args.

## Defining MCP tools

A tool is a type-annotated Python function in `tools/`, registered in `main.py`. The client sees the function name, the docstring (as the tool description) and a parameter schema built from the type hints and `Field` descriptions, so these are what the AI model relies on to choose and call the tool.

### 1. Write the function

Use `Field` from pydantic to describe every parameter:

```python
from pydantic import Field


def my_tool(
    param1: str = Field(description="Detailed description of this parameter"),
    param2: int = Field(description="Explain what this parameter does"),
) -> str:
    """One-line summary of what the tool does.

    Detailed explanation of the functionality.

    When to use:
    - Situations where this tool is the right choice

    When not to use:
    - Situations where it is not

    Examples:
    >>> my_tool("input", 2)
    "expected output"
    """
    # Implementation
```

### 2. Write the docstring as the tool description

It should:

- Begin with a one-line summary
- Provide a detailed explanation of the functionality
- Explain when to use (and not use) the tool
- Include usage examples with expected input/output

`tools/math.py` is the existing example, though it lacks the "when not to use" part.

### 3. Register it in `main.py`

```python
from tools.my_module import my_tool

mcp.tool()(my_tool)
```

Register with this call form rather than an `@mcp.tool()` decorator, which would make `tools/` depend on the server instance.

### Calling tools directly

`Field(...)` is used as the parameter's default value, so when calling a tool function directly (as in tests), pass every argument explicitly. An omitted one silently becomes a `FieldInfo` object rather than raising an error.
