"""CLI entry point for MiMo Code Assistant."""

import asyncio
import sys

import click
from rich.console import Console

from . import __version__
from .config import Config

console = Console()


@click.group()
@click.version_option(version=__version__, prog_name="mimo")
@click.pass_context
def main(ctx: click.Context) -> None:
    """MiMo Code Assistant — AI-powered coding from the terminal."""
    ctx.ensure_object(dict)
    try:
        ctx.obj["config"] = Config.load()
    except Exception as e:
        console.print(f"[red]Configuration error:[/red] {e}")
        sys.exit(1)


@main.command()
@click.argument("description")
@click.option("--lang", "-l", default=None, help="Target programming language")
@click.option("--output", "-o", default=None, help="Output file path")
def generate(description: str, lang: str | None, output: str | None) -> None:
    """Generate code from a natural language description."""
    from .commands.generate import run_generate

    asyncio.run(run_generate(description, lang=lang, output=output))


@main.command()
@click.argument("path", type=click.Path(exists=True))
@click.option("--focus", "-f", default=None, help="Review focus: security, performance, style")
@click.option("--staged", is_flag=True, help="Review staged git changes")
def review(path: str, focus: str | None, staged: bool) -> None:
    """Review code for bugs, security issues, and best practices."""
    from .commands.review import run_review

    asyncio.run(run_review(path, focus=focus, staged=staged))


@main.command()
@click.argument("path", type=click.Path(exists=True))
@click.option("--apply", "apply_changes", is_flag=True, help="Apply refactoring automatically")
@click.option("--goal", "-g", default=None, help="Specific refactoring goal")
def refactor(path: str, apply_changes: bool, goal: str | None) -> None:
    """Suggest and apply code refactoring improvements."""
    from .commands.refactor import run_refactor

    asyncio.run(run_refactor(path, apply_changes=apply_changes, goal=goal))


@main.command()
@click.argument("path", type=click.Path(exists=True))
@click.option("--fix", is_flag=True, help="Include fix suggestions")
def bugs(path: str, fix: bool) -> None:
    """Scan code for potential bugs."""
    from .commands.bugs import run_bugs

    asyncio.run(run_bugs(path, fix=fix))


@main.command()
@click.argument("path", type=click.Path(exists=True))
@click.option("--readme", is_flag=True, help="Generate README instead of docstrings")
@click.option("--api", is_flag=True, help="Generate API documentation")
def docs(path: str, readme: bool, api: bool) -> None:
    """Generate documentation for code."""
    from .commands.docs import run_docs

    asyncio.run(run_docs(path, readme=readme, api=api))


@main.command()
@click.option("--context", "-c", default=None, help="Directory to use as context")
def chat(context: str | None) -> None:
    """Start an interactive chat session about your code."""
    from .commands.chat import run_chat

    asyncio.run(run_chat(context=context))


@main.command()
def commit() -> None:
    """Generate a commit message from staged changes."""
    from .commands.git import run_commit

    asyncio.run(run_commit())


@main.command(name="pr-desc")
def pr_desc() -> None:
    """Generate a pull request description."""
    from .commands.git import run_pr_desc

    asyncio.run(run_pr_desc())


if __name__ == "__main__":
    main()
