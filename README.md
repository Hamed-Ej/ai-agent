# AI Agent

A small project combining a basic chat-based function-calling agent and a tiny `calculator` utility. The agent wraps OpenRouter/OpenAI-style chat completions and exposes safe, schema-driven tooling for reading and writing files, listing directory contents, and executing Python files inside a constrained working directory.

## Features

- A CLI chat agent (`main.py`) that uses function-call schemas to safely interact with the filesystem and run Python files.
- Tooling functions implemented under `functions/`:
	- `get_files_info` — list directory contents with sizes and directory flags.
	- `get_file_content` — read file contents (with truncation guard).
	- `run_python_file` — execute a Python file and capture stdout/stderr.
	- `write_file` — write or overwrite a file inside the permitted working directory.
- A tiny `calculator` example app under `calculator/` demonstrating a small package with tests and JSON output formatting.

## Requirements

- Python 3.14 or later (see `pyproject.toml`).
- Environment variables:
	- `OPENROUTER_API_KEY` — API key used by the chat client in `main.py`.

Install dependencies (recommended in a venv):

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r <(python - <<'PY'
import tomllib,sys
print('\n'.join(['dotenv>=0.9.9','openai==2.44.0','python-dotenv==1.1.0']))
PY)
```

Note: Dependencies are listed in `pyproject.toml`.

## Configuration

Create a `.env` file at the project root or set environment variables directly:

```ini
OPENROUTER_API_KEY=your_api_key_here
```

The chat client in `main.py` uses `OpenAI(base_url="https://openrouter.ai/api/v1")` and expects the key in `OPENROUTER_API_KEY`.

## Usage

Run the chat-style agent (example):

```bash
python main.py "List files in the calculator directory"
```

Use `--verbose` to print token usage and more detailed call logs.

Calculator CLI example (standalone):

```bash
python calculator/main.py "3 + 5"
# Output: {"expression": "3 + 5", "result": 8}
```

## Functions / Tooling (for the agent)

The agent exposes JSON-schema descriptions for each tool in `functions/` and will request function calls from the model. Each function takes a `working_directory` that the agent injects (for sandboxing) and operates relative to it. Key functions:

- `get_files_info(working_directory, directory='.')` — returns a formatted list of filenames with size and is_dir flag.
- `get_file_content(working_directory, file_path)` — returns file contents (truncated at a safety limit).
- `run_python_file(working_directory, file_path, args=None)` — runs a Python file in the working dir and returns stdout/stderr and exit code info.
- `write_file(working_directory, file_path, content)` — writes content to the requested file path.

These functions are defined in `functions/*.py` and wired into `call_function.py` where the mapping from function name → implementation is enforced.

## Project layout

- `main.py` — CLI entry point that builds chat messages and drives the function-calling loop.
- `call_function.py` — maps model tool calls to local implementations.
- `functions/` — implementations and JSON schema for each tool.
- `calculator/` — small example package with `pkg/calculator.py`, `pkg/render.py`, `main.py`, and unit tests.

## Tests

Calculator unit tests are under `calculator/tests.py` and use `unittest`:

```bash
python -m unittest discover -s calculator -p "tests.py"
```

There are also simple integration-style tests at the repository root (filename prefix `test_`). Run all tests with `pytest` (if installed) or with `unittest` discovery.

## Development notes and safety

- The functions expect paths relative to a `working_directory` (the agent injects `./calculator` by default when calling tools). The code includes checks to avoid escaping the working directory via path normalization.
- `run_python_file` sets a 30-second timeout and captures output to avoid runaway processes.
- `get_file_content` enforces a maximum read length defined by `config.MAX_CHARS`.

## Contributing

Contributions are welcome. Open an issue or a PR describing the change. Keep changes focused and add tests for new behaviors.

## License

This repository does not include a license file. Add a `LICENSE` if you want to make reuse terms explicit.

---

If you'd like, I can also:

- Add a short `docs/index.md` suitable for GitHub Pages.
- Run the test suite and fix or document any failing tests.

