"""Code generation command."""

from rich.console import Console

from ..client import MiMoClient
from ..config import Config
from ..prompts.system import CODE_GENERATE_SYSTEM
from ..prompts.templates import generate_prompt
from ..utils.syntax import print_code, print_error, print_success

console = Console()


async def run_generate(description: str, *, lang: str | None = None, output: str | None = None) -> None:
    """Generate code from a natural language description."""
    config = Config.load()
    config.validate()

    prompt = generate_prompt(description, lang=lang)

    console.print("[blue]⚡[/blue] Generating code with MiMo...")

    async with MiMoClient(config) as client:
        response = await client.chat(
            messages=[
                {"role": "system", "content": CODE_GENERATE_SYSTEM},
                {"role": "user", "content": prompt},
            ]
        )

    # Extract code from markdown code block
    code = _extract_code(response)
    detected_lang = lang or "python"

    if output:
        from pathlib import Path
        Path(output).write_text(code, encoding="utf-8")
        print_success(f"Code written to {output}")
    else:
        print_code(code, language=detected_lang)


def _extract_code(response: str) -> str:
    """Extract code from markdown code block in response."""
    lines = response.strip().split("\n")
    in_block = False
    code_lines = []

    for line in lines:
        if line.startswith("```") and not in_block:
            in_block = True
            continue
        elif line.startswith("```") and in_block:
            in_block = False
            continue
        elif in_block:
            code_lines.append(line)

    if code_lines:
        return "\n".join(code_lines)
    return response.strip()
