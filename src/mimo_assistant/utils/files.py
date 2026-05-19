"""File handling utilities."""

from pathlib import Path


SUPPORTED_EXTENSIONS = {
    ".py": "python",
    ".js": "javascript",
    ".ts": "typescript",
    ".jsx": "javascript",
    ".tsx": "typescript",
    ".go": "go",
    ".rs": "rust",
    ".java": "java",
    ".cpp": "cpp",
    ".c": "c",
    ".rb": "ruby",
    ".php": "php",
    ".swift": "swift",
    ".kt": "kotlin",
    ".scala": "scala",
    ".sh": "bash",
    ".yaml": "yaml",
    ".yml": "yaml",
    ".toml": "toml",
    ".json": "json",
    ".sql": "sql",
    ".html": "html",
    ".css": "css",
}


def detect_language(filepath: str) -> str:
    """Detect programming language from file extension."""
    ext = Path(filepath).suffix.lower()
    return SUPPORTED_EXTENSIONS.get(ext, "text")


def read_file(filepath: str) -> str:
    """Read file content with encoding detection."""
    path = Path(filepath)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {filepath}")
    if not path.is_file():
        raise ValueError(f"Not a file: {filepath}")
    return path.read_text(encoding="utf-8")


def collect_files(path: str, extensions: set[str] | None = None) -> list[Path]:
    """Collect all code files from a directory."""
    target = Path(path)
    if target.is_file():
        return [target]

    if extensions is None:
        extensions = set(SUPPORTED_EXTENSIONS.keys())

    files = []
    for ext in extensions:
        files.extend(target.rglob(f"*{ext}"))

    # Exclude common non-source directories
    exclude_dirs = {".git", "node_modules", "__pycache__", ".venv", "venv", "dist", "build"}
    files = [f for f in files if not any(d in f.parts for d in exclude_dirs)]

    return sorted(files)
