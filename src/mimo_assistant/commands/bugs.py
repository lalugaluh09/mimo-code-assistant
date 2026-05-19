"""Bug detection command."""

from pathlib import Path

from rich.console import Console

from ..client import MiMoClient
from ..config import Config
from ..prompts.system import BUG_DETECTION_SYSTEM
from ..prompts.templates import bugs_prompt
from ..utils.files import read_file, collect_files
from ..utils.syntax import print_markdown, print_info, print_success

console = Console()


async def run_bugs(path: str, *, fix: bool = False) -> None:
    """Scan code for potential bugs."""
    config = Config.load()
    config.validate()

    target = Path(path)
    files = collect_files(path) if target.is_dir() else [target]

    print_info(f"Scanning {len(files)} file(s) for bugs...")

    async with MiMoClient(config) as client:
        for filepath in files:
            code = filepath.read_text(encoding="utf-8")
            if not code.strip():
                continue

            prompt = bugs_prompt(code, str(filepath))
            if fix:
                prompt += "\n\nFor each bug, provide a concrete code fix."

            response = await client.chat(
                messages=[
                    {"role": "system", "content": BUG_DETECTION_SYSTEM},
                    {"role": "user", "content": prompt},
                ]
            )

            console.print(f"\n[bold]📄 {filepath}[/bold]")
            print_markdown(response)

    print_success("Bug scan complete.")
