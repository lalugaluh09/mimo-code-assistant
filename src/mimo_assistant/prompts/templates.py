"""Prompt templates for different commands."""


def review_prompt(code: str, filename: str, focus: str | None = None) -> str:
    """Build a code review prompt."""
    prompt = f"Review the following code from `{filename}`:\n\n```\n{code}\n```"
    if focus:
        prompt += f"\n\nFocus specifically on: {focus}"
    return prompt


def generate_prompt(description: str, lang: str | None = None) -> str:
    """Build a code generation prompt."""
    prompt = f"Generate code for the following:\n\n{description}"
    if lang:
        prompt += f"\n\nUse {lang} as the programming language."
    return prompt


def refactor_prompt(code: str, filename: str, goal: str | None = None) -> str:
    """Build a refactoring prompt."""
    prompt = f"Refactor the following code from `{filename}`:\n\n```\n{code}\n```"
    if goal:
        prompt += f"\n\nRefactoring goal: {goal}"
    return prompt


def bugs_prompt(code: str, filename: str) -> str:
    """Build a bug detection prompt."""
    return f"Analyze the following code from `{filename}` for bugs:\n\n```\n{code}\n```"


def docs_prompt(code: str, filename: str, mode: str = "docstrings") -> str:
    """Build a documentation generation prompt."""
    if mode == "readme":
        return f"Generate a comprehensive README.md for a project with this main code:\n\n```\n{code}\n```"
    elif mode == "api":
        return f"Generate API documentation for:\n\n```\n{code}\n```"
    return f"Generate docstrings for all functions/classes in `{filename}`:\n\n```\n{code}\n```"


def commit_prompt(diff: str) -> str:
    """Build a commit message generation prompt."""
    return f"Generate a conventional commit message for this diff:\n\n```diff\n{diff}\n```"
