"""Code review command."""

from rich.console import Console

from ..client import MiMoClient
from ..config import Config
from ..prompts.system import CODE_REVIEW_SYSTEM
from ..prompts.templates import review_prompt
from ..utils.files import read_file, detect_language
from ..utils.git import get_staged_diff
from ..utils.syntax import print_markdown, print_error, print_info

console = Console()


async def run_review(path: str, *, focus: str | None = None, staged: bool = False) -> None:
    """Review code for issues and improvements."""
    config = Config.load()
    config.validate()

    if staged:
        code = get_staged_diff()
        if not code.strip():
            print_error("No staged changes found. Stage changes with `git add` first.")
            return
        filename = "staged changes"
    else:
        code = read_file(path)
        filename = path

    print_info(f"Reviewing {filename}...")

    prompt = review_prompt(code, filename, focus=focus)

    async with MiMoClient(config) as client:
        response = await client.chat(
            messages=[
                {"role": "system", "content": CODE_REVIEW_SYSTEM},
                {"role": "user", "content": prompt},
            ]
        )

    console.print()
    print_markdown(response)
