# Advent of Code — Python template

Starter layout for solving [Advent of Code](https://adventofcode.com/) puzzles in Python: separate solution modules, `main1` / `main2` runners, pytest tests, and a small logging helper.

Solution and test files ship as stubs (`solution1`, `solution2`, and placeholder tests). Implement them for each puzzle you tackle.

## One-time: publish this repo as a GitHub template

1. Push this repository to GitHub (see [Initial push](#initial-push) if it is not on GitHub yet).
2. On GitHub: **Settings** → **General** → check **Template repository** → **Save**.

Or with the [GitHub CLI](https://cli.github.com/):

```powershell
gh repo edit YOUR_USER/aoc-template --template
```

After that, the green **Use this template** button appears on the repo page.

## Create a new solution repo from the template

### GitHub website

1. Open the template repo on GitHub.
2. Click **Use this template** → **Create a new repository**.
3. Choose a name (for example `aoc-2026` or `aoc-2026-day-03`), visibility, and create the repo.
4. Clone your new repo locally.

### GitHub CLI

```powershell
gh repo create aoc-2026 --template YOUR_USER/aoc-template --private --clone
```

Use `--public` instead of `--private` if you prefer a public repo.

### Clone only (if the repo already exists)

```powershell
git clone https://github.com/YOUR_USER/aoc-2026.git
cd aoc-2026
```

## First-time setup (new repo)

Requires **Python 3.10+** (adjust if you use an older version).

```powershell
# Create and activate a virtual environment
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt
```

On macOS or Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

VS Code/Cursor users: `.vscode/settings.json` points the interpreter at `.venv`; reload the window after creating the venv.

## Project layout

```
.
├── main1.py              # Run part 1 (reads puzzle input path from argv)
├── main2.py              # Run part 2
├── solutions/
│   ├── part1.py          # solution1(input) -> result
│   └── part2.py          # solution2(input) -> result
├── tests/
│   ├── test_part1.py     # Unit tests for part 1
│   └── test_part2.py     # Unit tests for part 2
├── util/
│   └── utils.py          # @entry_point: argv check, logging, timing
├── test.txt              # Sample input for local runs (add your own)
├── requirements.txt      # pytest
└── pytest.ini            # testpaths + pythonpath
```

Put your downloaded puzzle input in `input.txt` (gitignored). Use `test.txt` (or another file) for examples while developing.

`main1.py` and `main2.py` read the **first non-empty line** of the input file and pass it to `solution1` / `solution2`. Change that parsing when a puzzle needs the full file, multiple lines, or a grid.

## Common commands

Activate the venv first (`.\.venv\Scripts\Activate.ps1`).

| Task | Command |
|------|---------|
| Run all tests | `pytest` |
| Run tests with output | `pytest -v` |
| Run one test file | `pytest tests/test_part1.py` |
| Run part 1 on sample input | `python main1.py test.txt` |
| Run part 2 on sample input | `python main2.py test.txt` |
| Run on real input | `python main1.py input.txt` |
| Verbose logging | `python main1.py test.txt --debug` |

`@entry_point` requires an input file as the first argument. Running without one prints usage and exits with code 1:

```text
Usage: main1.py <input-file> [--debug]
```

## Typical workflow for a new day

1. Implement `solution1` in `solutions/part1.py` and `solution2` in `solutions/part2.py`.
2. Replace the placeholder tests in `tests/test_part1.py` and `tests/test_part2.py` with examples from the puzzle statement.
3. Run `pytest` until tests pass.
4. Download your input from Advent of Code into `input.txt`.
5. Run `python main1.py input.txt` and `python main2.py input.txt` for answers.

Adjust `main1.py` / `main2.py` when the input format does not match a single line (for example grids or multiple sections).

## Initial push

If this copy is not a git repo yet:

```powershell
git init
git add .
git commit -m "Initial AoC Python template"
git branch -M main
git remote add origin https://github.com/YOUR_USER/aoc-template.git
git push -u origin main
```

Then enable **Template repository** in GitHub settings (see above).

## Notes

- Puzzle inputs are personal; `input.txt` is listed in `.gitignore` so it is not committed by default.
- Do not commit your Advent of Code session cookie or published answers if you extend this template with automation.
