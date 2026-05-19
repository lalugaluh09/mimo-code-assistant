# MiMo Code Assistant

An AI-powered code assistant CLI tool built on top of Xiaomi MiMo API. It helps developers write, review, refactor, and debug code directly from the terminal.

## Features

- **Code Generation** — Generate code from natural language descriptions
- **Code Review** — Analyze code for bugs, security issues, and best practices
- **Code Refactoring** — Suggest and apply refactoring improvements
- **Bug Detection** — Identify potential bugs and provide fixes
- **Documentation Generation** — Auto-generate docstrings and README files
- **Multi-language Support** — Works with Python, JavaScript, TypeScript, Go, Rust, and more
- **Git Integration** — Generate commit messages, PR descriptions from diffs
- **Interactive Mode** — Chat with the AI about your codebase

## Installation

```bash
pip install mimo-code-assistant
```

Or install from source:

```bash
git clone https://github.com/lalugaluh09/mimo-code-assistant.git
cd mimo-code-assistant
pip install -e .
```

## Configuration

Set your MiMo API key:

```bash
export MIMO_API_KEY="your-api-key-here"
```

Or create a config file at `~/.mimo/config.yaml`:

```yaml
api_key: your-api-key-here
model: MiMo-Reasoning-V2.5
base_url: https://api.xiaomimimo.com/v1
temperature: 0.7
max_tokens: 4096
```

## Usage

### Code Generation

```bash
# Generate code from description
mimo generate "Create a FastAPI endpoint that handles user authentication with JWT tokens"

# Generate with specific language
mimo generate --lang rust "Implement a concurrent hash map with read-write locks"
```

### Code Review

```bash
# Review a file
mimo review src/auth.py

# Review staged changes
mimo review --staged

# Review with specific focus
mimo review src/api.py --focus security
```

### Code Refactoring

```bash
# Suggest refactoring for a file
mimo refactor src/handlers.py

# Apply refactoring automatically
mimo refactor src/handlers.py --apply

# Refactor with specific goal
mimo refactor src/db.py --goal "improve error handling"
```

### Bug Detection

```bash
# Scan for bugs
mimo bugs src/

# Scan with fix suggestions
mimo bugs src/payment.py --fix
```

### Documentation

```bash
# Generate docstrings
mimo docs src/utils.py

# Generate README
mimo docs --readme .

# Generate API documentation
mimo docs --api src/routes/
```

### Git Integration

```bash
# Generate commit message from staged changes
mimo commit

# Generate PR description
mimo pr-desc

# Explain a diff
mimo explain-diff HEAD~3..HEAD
```

### Interactive Mode

```bash
# Start interactive chat about your codebase
mimo chat

# Chat with specific context
mimo chat --context src/
```

## Architecture

```
mimo-code-assistant/
├── src/
│   └── mimo_assistant/
│       ├── __init__.py
│       ├── cli.py           # CLI entry point (Click)
│       ├── client.py        # MiMo API client
│       ├── commands/
│       │   ├── generate.py  # Code generation
│       │   ├── review.py    # Code review
│       │   ├── refactor.py  # Refactoring
│       │   ├── bugs.py      # Bug detection
│       │   ├── docs.py      # Documentation
│       │   └── git.py       # Git integration
│       ├── prompts/
│       │   ├── templates.py # Prompt templates
│       │   └── system.py    # System prompts
│       ├── utils/
│       │   ├── files.py     # File handling
│       │   ├── git.py       # Git utilities
│       │   └── syntax.py    # Syntax highlighting
│       └── config.py        # Configuration
├── tests/
├── pyproject.toml
├── README.md
└── LICENSE
```

## Supported Models

| Model | Best For |
|-------|----------|
| MiMo-Reasoning-V2.5 | Complex code generation, architecture |
| MiMo-V2.5 | Fast code review, simple generation |
| MiMo-VL-V2.5 | Multimodal (diagrams to code) |

## Examples

### Generate a REST API

```bash
$ mimo generate "REST API for a todo app with CRUD operations using FastAPI and SQLAlchemy"
```

### Review for Security Issues

```bash
$ mimo review --focus security src/auth.py
🔍 Security Review: src/auth.py

⚠️  Line 23: Password stored in plain text
   Fix: Use bcrypt or argon2 for password hashing

⚠️  Line 45: SQL injection vulnerability
   Fix: Use parameterized queries instead of f-strings

✅ Line 67: JWT token validation looks correct
```

### Auto-generate Commit Message

```bash
$ mimo commit
📝 Generated commit message:

feat(auth): add JWT refresh token rotation

- Implement refresh token rotation on each use
- Add token family tracking for reuse detection
- Store refresh tokens with expiry in Redis
- Add middleware for automatic token refresh

[Enter to accept, e to edit, q to cancel]:
```

## Development

```bash
# Clone and setup
git clone https://github.com/lalugaluh09/mimo-code-assistant.git
cd mimo-code-assistant
python -m venv venv
source venv/bin/activate
pip install -e ".[dev]"

# Run tests
pytest

# Run linting
ruff check src/
mypy src/
```

## Contributing

Contributions are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

## License

MIT License — see [LICENSE](LICENSE) for details.

## Acknowledgments

Built with [Xiaomi MiMo](https://mimo.xiaomi.com/) — powering the next generation of AI-assisted development.
