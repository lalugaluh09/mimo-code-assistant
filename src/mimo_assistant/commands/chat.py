"""Interactive chat command."""

from pathlib import Path

from rich.console import Console
from rich.prompt import Prompt

from ..client import MiMoClient
from ..config import Config
from ..prompts.system import CHAT_SYSTEM
from ..utils.files import collect_files
from ..utils.syntax import print_markdown, print_info

console = Console()


async def run_chat(*, context: str | None = None) -> None:
    """Start an interactive chat session."""
    config = Config.load()
    config.validate()

    messages: list[dict[str, str]] = [
        {"role": "system", "content": CHAT_SYSTEM},
    ]

    # Load context files if specified
    if context:
        context_path = Path(context)
        files = collect_files(context)[:10]  # Limit to 10 files
        context_text = ""
        for f in files:
            content = f.read_text(encoding="utf-8")
            context_text += f"\n--- {f} ---\n{content}\n"

        if context_text:
            messages.append({
                "role": "system",
                "content": f"The user has provided the following codebase context:\n{context_text[:15000]}",
            })
            print_info(f"Loaded {len(files)} files as context from {context}")

    console.print("[bold green]MiMo Code Assistant[/bold green] — Interactive Mode")
    console.print("Type your questions about code. Type [bold]exit[/bold] or [bold]quit[/bold] to end.\n")

    async with MiMoClient(config) as client:
        while True:
            try:
                user_input = Prompt.ask("[bold cyan]You[/bold cyan]")
            except (KeyboardInterrupt, EOFError):
                break

            if user_input.lower() in ("exit", "quit", "q"):
                break

            if not user_input.strip():
                continue

            messages.append({"role": "user", "content": user_input})

            console.print("[bold green]MiMo[/bold green]: ", end="")
            response = await client.chat(messages=messages)
            messages.append({"role": "assistant", "content": response})

            console.print()
            print_markdown(response)
            console.print()

    print_info("Chat session ended. Goodbye!")
