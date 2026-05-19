"""Code refactoring command."""

from pathlib import Path

from rich.console import Console

from ..client import MiMoClient
from ..config import Config
from ..prompts.system import REFACTOR_SYSTEM
from ..prompts.templates import refactor_prompt
from ..utils.files import read_file
from ..utils.syntax import print_markdown, print_info, print_success, print_error

console = Console()


async def run_refactor(path: str, *, apply_changes: bool = False, goal: str | None = None) -> None:
    """Suggest and optionally apply refactoring."""
    config = Config.load()
    config.validate()

    code = read_file(path)
    print_info(f"Analyzing {path} for refactoring opportunities...")

    prompt = refactor_prompt(code, path, goal=goal)

    async with MiMoClient(config) as client:
        response = await client.chat(
            messages=[
                {"role": "system", "content": REFACTOR_SYSTEM},
                {"role": "user", "content": prompt},
            ]
        )

    console.print()
    print_markdown(response)

    if apply_changes:
        # Extract refactored code and write back
        refactored = _extract_refactored_code(response)
        if refactored:
            Path(path).write_text(refactored, encoding="utf-8")
            print_success(f"Refactored code written to {path}")
        else:
            print_error("Could not extract refactored code. Apply changes manually.")


def _extract_refactored_code(response: str) -> str | None:
    """Try to extract the final refactored code from the response."""
    lines = response.strip().split("\n")
    blocks: list[list[str]] = []
    current_block: list[str] = []
    in_block = False

    for line in lines:
        if line.startswith("```") and not in_block:
            in_block = True
            current_block = []
        elif line.startswith("```") and in_block:
            in_block = False
            if current_block:
                blocks.append(current_block)
        elif in_block:
            current_block.append(line)

    # Return the last (presumably final/refactored) code block
    if blocks:
        return "\n".join(blocks[-1])
    return None
