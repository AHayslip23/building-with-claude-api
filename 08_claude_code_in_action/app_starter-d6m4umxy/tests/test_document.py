import asyncio
import os
import shutil
from pathlib import Path

import pytest

from main import mcp
from tools.document import binary_document_to_markdown, document_path_to_markdown


class TestBinaryDocumentToMarkdown:
    # Define fixture paths
    FIXTURES_DIR = os.path.join(os.path.dirname(__file__), "fixtures")
    DOCX_FIXTURE = os.path.join(FIXTURES_DIR, "mcp_docs.docx")
    PDF_FIXTURE = os.path.join(FIXTURES_DIR, "mcp_docs.pdf")

    def test_fixture_files_exist(self):
        """Verify test fixtures exist."""
        assert os.path.exists(self.DOCX_FIXTURE), (
            f"DOCX fixture not found at {self.DOCX_FIXTURE}"
        )
        assert os.path.exists(self.PDF_FIXTURE), (
            f"PDF fixture not found at {self.PDF_FIXTURE}"
        )

    def test_binary_document_to_markdown_with_docx(self):
        """Test converting a DOCX document to markdown."""
        # Read binary content from the fixture
        with open(self.DOCX_FIXTURE, "rb") as f:
            docx_data = f.read()

        # Call function
        result = binary_document_to_markdown(docx_data, "docx")

        # Basic assertions to check the conversion was successful
        assert isinstance(result, str)
        assert len(result) > 0
        # Check for typical markdown formatting - this will depend on your actual test file
        assert "#" in result or "-" in result or "*" in result

    def test_binary_document_to_markdown_with_pdf(self):
        """Test converting a PDF document to markdown."""
        # Read binary content from the fixture
        with open(self.PDF_FIXTURE, "rb") as f:
            pdf_data = f.read()

        # Call function
        result = binary_document_to_markdown(pdf_data, "pdf")

        # Basic assertions to check the conversion was successful
        assert isinstance(result, str)
        assert len(result) > 0
        # Check for typical markdown formatting - this will depend on your actual test file
        assert "#" in result or "-" in result or "*" in result


class TestDocumentPathToMarkdown:
    FIXTURES_DIR = Path(__file__).parent / "fixtures"
    DOCX_FIXTURE = FIXTURES_DIR / "mcp_docs.docx"
    PDF_FIXTURE = FIXTURES_DIR / "mcp_docs.pdf"
    KNOWN_TEXT = "Build MCP clients that can connect to any MCP server"

    def test_converts_docx(self):
        """A DOCX keeps its text and headings."""
        result = document_path_to_markdown(str(self.DOCX_FIXTURE))

        assert self.KNOWN_TEXT in result
        assert "## MCP Primitives" in result

    def test_converts_pdf(self):
        """A PDF keeps its text (heading markup is not recoverable)."""
        result = document_path_to_markdown(str(self.PDF_FIXTURE))

        assert self.KNOWN_TEXT in result
        assert "MCP Primitives" in result

    @pytest.mark.parametrize("fixture", [DOCX_FIXTURE, PDF_FIXTURE])
    def test_accepts_uppercase_extension(self, fixture: Path, tmp_path: Path):
        path = tmp_path / f"DOCUMENT{fixture.suffix.upper()}"
        shutil.copyfile(fixture, path)

        assert self.KNOWN_TEXT in document_path_to_markdown(str(path))

    @pytest.mark.parametrize("name", ["missing.docx", "missing.pdf"])
    def test_missing_file_raises(self, name: str, tmp_path: Path):
        with pytest.raises(FileNotFoundError):
            document_path_to_markdown(str(tmp_path / name))

    @pytest.mark.parametrize("name", ["notes.txt", "no_extension"])
    def test_unsupported_type_raises(self, name: str, tmp_path: Path):
        path = tmp_path / name
        path.write_text("some text")

        with pytest.raises(ValueError, match=r"\.docx, \.pdf"):
            document_path_to_markdown(str(path))

    @pytest.mark.parametrize("extension", ["docx", "pdf"])
    @pytest.mark.parametrize("content", [b"", b"not a real document"])
    def test_empty_or_corrupt_file_raises(
        self, content: bytes, extension: str, tmp_path: Path
    ):
        path = tmp_path / f"broken.{extension}"
        path.write_bytes(content)

        with pytest.raises(ValueError, match="empty, corrupt"):
            document_path_to_markdown(str(path))

    def test_registered_with_server(self):
        """The server exposes the tool with a described, required path."""
        tools = {tool.name: tool for tool in asyncio.run(mcp.list_tools())}

        tool = tools["document_path_to_markdown"]
        assert tool.description
        assert tool.inputSchema["required"] == ["file_path"]
        file_path = tool.inputSchema["properties"]["file_path"]
        assert file_path["type"] == "string"
        assert file_path["description"]
