from io import BytesIO
from pathlib import Path
from zipfile import BadZipFile, ZipFile

from markitdown import MarkItDown, StreamInfo
from pydantic import Field

SUPPORTED_FILE_TYPES = ("docx", "pdf")


def binary_document_to_markdown(binary_data: bytes, file_type: str) -> str:
    """Converts binary document data to markdown-formatted text."""
    md = MarkItDown()
    file_obj = BytesIO(binary_data)
    stream_info = StreamInfo(extension=file_type)
    result = md.convert(file_obj, stream_info=stream_info)
    return result.text_content


def _matches_file_type(binary_data: bytes, file_type: str) -> bool:
    """Checks that the data looks like the given file type.

    MarkItDown falls back to returning undecodable documents as plain text, so
    without this check a corrupt file would appear to convert successfully.
    """
    if file_type == "pdf":
        # PDF readers accept the header anywhere in the first 1024 bytes
        return b"%PDF-" in binary_data[:1024]
    try:
        with ZipFile(BytesIO(binary_data)) as archive:
            return "word/document.xml" in archive.namelist()
    except BadZipFile:
        return False


def document_path_to_markdown(
    file_path: str = Field(
        description="Absolute or relative path to a PDF (.pdf) or Word (.docx) file"
    ),
) -> str:
    """Convert a PDF or DOCX file to markdown.

    Reads the document at the given path and returns its contents as
    markdown-formatted text. The file type is taken from the extension, ignoring
    case. Raises an error if the file is missing, is not a PDF or DOCX, or is
    empty or corrupt. PDF headings and tables may come back as plain text.

    When to use:
    - When you need to read the contents of a PDF or DOCX file on disk

    When not to use:
    - When the file is another format, such as .doc, .txt or .xlsx
    - When you have a URL rather than a local file path

    Examples:
    >>> document_path_to_markdown("docs/overview.docx")
    "# Overview\\n\\nThe Model Context Protocol allows..."
    """
    path = Path(file_path)
    file_type = path.suffix.lower().lstrip(".")
    if file_type not in SUPPORTED_FILE_TYPES:
        raise ValueError(
            f"Unsupported file type '{path.suffix}'. Supported types: .docx, .pdf"
        )

    binary_data = path.read_bytes()
    if not _matches_file_type(binary_data, file_type):
        raise ValueError(f"File is empty, corrupt or not a valid .{file_type}: {path}")

    return binary_document_to_markdown(binary_data, file_type)
