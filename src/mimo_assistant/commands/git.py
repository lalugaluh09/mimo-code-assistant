"""Git integration commands."""

from rich.console import Console
from rich.prompt import Prompt

from ..client import MiMoClient
from ..config import Config
from ..prompts.system import COMMIT_MESSAGE_SYSTEM
from ..prompts.templates import commit_prompt
from ..utils.git import get_staged_diff, get_diff, get_current_branch
from ..utils.syntax import print_markdown, print_error, print_info, print_success

console = Console()


async def run_commit() -> None:
    """Generate a commit message from staged changes."""
    config = Config.load()
    config.validate()

    diff = get_staged_diff()
    if not diff.strip():
        print_error("No staged changes. Use `git add` to stage files first.")
        return

    print_info("Analyzing staged changes...")

    prompt = commit_prompt(diff)

    async with MiMoClient(config) as client:
        response = await client.chat(
            messages=[
                {"role": "system", "content": COMMIT_MESSAGE_SYSTEM},
                {"role": "user", "content": prompt},
            ],
            temperature=0.3,
        )

    console.print("\n[bold]📝 Generated commit message:[/bold]\n")
    console.print(response)
    console.print()

    choice = Prompt.ask("[Enter] to accept, [e] to edit, [q] to cancel", default="")
    if choice.lower() == "q":
        print_info("Cancelled.")
    elif choice.lower() == "e":
        print_info("Copy the message above and use `git commit -m \"...\"` manually.")
    else:
        import subprocess
        # Use first line as message
        lines = response.strip().split("\n")
        msg = "\n".join(lines)
        subprocess.run(["git", "commit", "-m", msg], check=True)
        print_success("Committed!")


async def run_pr_desc() -> None:
    """Generate a PR description from branch diff."""
    config = Config.load()
    config.validate()

    branch = get_current_branch()
    diff = get_diff(f"main..{branch}")
    if not diff.strip():
        diff = get_diff("HEAD~5..HEAD")

    if not diff.strip():
        print_error("No diff found. Make sure you have commits on your branch.")
        return

    print_info(f"Generating PR description for branch: {branch}")

    prompt = f"""Generate a pull request description for these changes:

Branch: {branch}

```diff
{diff[:8000]}
```

Include:
1. Summary of changes
2. What was tested
3. Any breaking changes"""

    async with MiMoClient(config) as client:
        response = await client.chat(
            messages=[
                {"role": "system", "content": "You are a helpful assistant that writes clear, concise PR descriptions."},
                {"role": "user", "content": prompt},
            ]
        )

    console.print()
    print_markdown(response)
