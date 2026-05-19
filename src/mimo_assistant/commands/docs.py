"""Documentation generation command."""

from pathlib import Path

from rich.console import Console

from ..client import MiMoClient
from ..config import Config
from ..prompts.system import DOCS_SYSTEM
from ..prompts.templates import docs_prompt
from ..utils.files import read_file
from ..utils.syntax import print_markdown, print_info, print_success

console = Console()


async def run_docs(path: str, *, readme: bool = False, api: bool = False) -> None:
    """Generate documentation for code."""
    config = Config.load()
    config.validate()

    code = read_file(path)

    mode = "readme" if readme else "api" if api else "docstrings"
    print_info(f"Generating {mode} documentation for {path}...")

    prompt = docs_prompt(code, path, mode=mode)

    async with MiMoClient(config) as client:
        response = await client.chat(
            messages=[
                {"role": "system", "content": DOCS_SYSTEM},
                {"role": "user", "content": prompt},
            ]
        )

    console.print()
    print_markdown(response)

    # Offer to save README
    if readme:
        output_path = Path(path) / "README.md" if Path(path).is_dir() else Path("README.md")
        output_path.write_text(response, encoding="utf-8")
        print_success(f"README written to {output_path}")
