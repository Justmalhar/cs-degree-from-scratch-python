#!/usr/bin/env python3
"""
Scaffold a new CS project repo for the "CS Degree From Scratch — Python" family.

Usage:
  python scaffold_subrepo.py algorithms-from-scratch-python \
      --title "Algorithms From Scratch" \
      --description "Implement core algorithms in Python" \
      --base-dir ../

This will create:

  ../algorithms-from-scratch-python/
      README.md
      requirements.txt
      .gitignore
      src/<package_name>/__init__.py
      tests/test_sanity.py
      docs/overview.md
      docs/design.md
      exercises/README.md
      exercises/01_intro.md
      notebooks/.gitkeep

The script prints a progress log and a summary table at the end.
If `rich` is installed, the table and progress bar will be prettier.
"""

import argparse
import os
from pathlib import Path
from textwrap import dedent

# Try to use rich if available, otherwise fall back to plain prints
try:
    from rich.console import Console
    from rich.table import Table
    from rich.progress import Progress, SpinnerColumn, TextColumn
    HAS_RICH = True
    console = Console()
except ImportError:  # rich is optional
    HAS_RICH = False
    console = None


def to_package_name(repo_name: str) -> str:
    """
    Convert a repo name to a Python package name.

    Examples:
        algorithms-from-scratch-python -> algorithms_from_scratch
        database-from-scratch-python   -> database_from_scratch
    """
    name = repo_name
    if name.endswith("-python"):
        name = name[:-len("-python")]
    return name.replace("-", "_")


def write_file(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists():
        path.write_text(dedent(content).lstrip(), encoding="utf-8")


def build_readme(title: str, description: str, repo_name: str, package_name: str) -> str:
    return f"""\
    # {title}

    {description or "Short description goes here."}

    This project is part of the **CS Degree From Scratch — Python** series.

    - Parent index: https://www.github.com/justmalhar/cs-degree-from-scratch-python
    - Repo name: `{repo_name}`
    - Package name: `{package_name}`

    ## Project Goals

    - Implement the core concepts of this topic using Python.
    - Focus on correctness and clarity first.
    - Add tests for each step so learners get fast feedback.
    - Keep the codebase small enough to understand in one sitting.

    ## Project Layout

    ```text
    {repo_name}/
      README.md
      requirements.txt
      .gitignore
      src/{package_name}/
        __init__.py
      tests/
        test_sanity.py
      docs/
        overview.md
        design.md
      exercises/
        README.md
        01_intro.md
      notebooks/
        .gitkeep
    ```

    ## Getting Started

    ```bash
    git clone https://www.github.com/justmalhar/{repo_name}
    cd {repo_name}
    python -m venv .venv
    source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
    pip install -r requirements.txt
    pytest
    ```

    ## Stages

    Define implementation stages for this repo here, for example:

    1. Stage 0 — Warm up / toy version
    2. Stage 1 — Core implementation
    3. Stage 2 — Performance / robustness
    4. Stage 3 — Extensions / extras

    Flesh this out per project.

    ## License

    This project is released under the MIT License.
    """


def default_gitignore() -> str:
    return """\
    # Byte-compiled / optimized / DLL files
    __pycache__/
    *.py[cod]
    *$py.class

    # Virtual environments
    .venv/
    venv/
    env/

    # Distribution / packaging
    build/
    dist/
    *.egg-info/

    # Jupyter
    .ipynb_checkpoints/

    # OS
    .DS_Store
    Thumbs.db

    # IDE
    .idea/
    .vscode/
    """


def default_requirements() -> str:
    return """\
    # Core project dependencies go here.
    # Keep this minimal; add only what the project actually needs.

    pytest>=7.0.0

    # Optional:
    # rich>=13.0.0  # for nicer CLI output and progress bars
    """


def default_overview_md(title: str) -> str:
    return f"""\
    # {title} — Overview

    Write a short conceptual overview of this project here.

    - What is this thing?
    - Why does it matter in Computer Science?
    - What will the learner implement?
    - What are the main milestones?

    Keep this file high-level and readable.
    """


def default_design_md(title: str) -> str:
    return f"""\
    # {title} — Design Notes

    Use this file to describe the design of the implementation.

    Suggested sections:
    - Architecture summary
    - Key data structures
    - Key algorithms
    - Error handling strategy
    - Extension ideas
    """


def default_exercises_readme(title: str) -> str:
    return f"""\
    # {title} — Exercises

    This folder contains project exercises and step-by-step tasks.

    Suggested pattern:
    - `01_intro.md`: warmup tasks
    - `02_*.md`: core implementation tasks
    - `9x_*.md`: stretch goals

    Each exercise file should:
    - State the goal clearly
    - Show where in the code to work
    - Point to tests that should pass
    """


def default_intro_exercise() -> str:
    return """\
    # Exercise 01 — Introduction

    1. Set up your virtual environment.
    2. Install dependencies from `requirements.txt`.
    3. Run `pytest` and confirm the sanity test passes.
    4. Read `docs/overview.md` and `docs/design.md`.
    5. Skim through the code layout under `src/`.

    Once you're done, move on to the next exercise described in this folder.
    """


def default_test_sanity(package_name: str) -> str:
    return f"""\
    import importlib


    def test_import_package():
        # Package should import without errors.
        importlib.import_module("{package_name}")
    """


def create_structure(repo_root: Path, repo_name: str, title: str, description: str):
    package_name = to_package_name(repo_name)

    # List of (type, path, content_function_or_string or None)
    files_to_create = [
        ("dir", repo_root / "src" / package_name, None),
        ("dir", repo_root / "tests", None),
        ("dir", repo_root / "docs", None),
        ("dir", repo_root / "exercises", None),
        ("dir", repo_root / "notebooks", None),

        ("file", repo_root / "README.md",
         build_readme(title, description, repo_name, package_name)),
        ("file", repo_root / "requirements.txt", default_requirements()),
        ("file", repo_root / ".gitignore", default_gitignore()),
        ("file", repo_root / "src" / package_name / "__init__.py", ""),
        ("file", repo_root / "tests" / "test_sanity.py", default_test_sanity(package_name)),
        ("file", repo_root / "docs" / "overview.md", default_overview_md(title)),
        ("file", repo_root / "docs" / "design.md", default_design_md(title)),
        ("file", repo_root / "exercises" / "README.md", default_exercises_readme(title)),
        ("file", repo_root / "exercises" / "01_intro.md", default_intro_exercise()),
        ("file", repo_root / "notebooks" / ".gitkeep", ""),
    ]

    created_items = []

    if HAS_RICH:
        task_description = f"Creating structure for [bold]{repo_name}[/bold]"
        with Progress(
            SpinnerColumn(),
            TextColumn("{task.description}"),
            TextColumn("[progress.percentage]{task.percentage:>3.0f}%"),
            console=console,
        ) as progress:
            task_id = progress.add_task(task_description, total=len(files_to_create))

            for item_type, path, content in files_to_create:
                if item_type == "dir":
                    path.mkdir(parents=True, exist_ok=True)
                    created_items.append(("dir", str(path.relative_to(repo_root))))
                else:
                    write_file(path, content or "")
                    created_items.append(("file", str(path.relative_to(repo_root))))

                progress.advance(task_id)
    else:
        total = len(files_to_create)
        print(f"Creating project structure for {repo_name}...\n")
        for idx, (item_type, path, content) in enumerate(files_to_create, start=1):
            if item_type == "dir":
                path.mkdir(parents=True, exist_ok=True)
                created_items.append(("dir", str(path.relative_to(repo_root))))
            else:
                write_file(path, content or "")
                created_items.append(("file", str(path.relative_to(repo_root))))

            print(f"[{idx:02d}/{total:02d}] Created {item_type:4} -> {path}")

    return created_items


def print_summary_table(repo_root: Path, repo_name: str, created_items):
    if HAS_RICH:
        table = Table(title=f"Scaffold summary: {repo_name}", show_lines=True)
        table.add_column("Type", style="cyan", no_wrap=True)
        table.add_column("Path", style="white")
        for item_type, rel_path in created_items:
            table.add_row(item_type, rel_path)
        console.print()
        console.print(table)
        console.print(f"\n[green]Done.[/green] Project created at [bold]{repo_root}[/bold]\n")
    else:
        print("\nSummary:")
        print("-" * 60)
        print(f"{'Type':<8} | Path")
        print("-" * 60)
        for item_type, rel_path in created_items:
            print(f"{item_type:<8} | {rel_path}")
        print("-" * 60)
        print(f"\nDone. Project created at: {repo_root}\n")


def parse_args():
    parser = argparse.ArgumentParser(
        description="Scaffold a new sub-repo for the CS Degree From Scratch — Python project."
    )
    parser.add_argument(
        "repo_name",
        help="Name of the new repo (e.g. algorithms-from-scratch-python)",
    )
    parser.add_argument(
        "--title",
        help="Human-readable project title (default: derived from repo name).",
    )
    parser.add_argument(
        "--description",
        help="Short project description for the README.",
        default="",
    )
    parser.add_argument(
        "--base-dir",
        help="Directory in which to create the repo (default: current directory).",
        default=".",
    )
    return parser.parse_args()


def slug_to_title(repo_name: str) -> str:
    name = repo_name
    if name.endswith("-python"):
        name = name[:-len("-python")]
    parts = name.replace("-", " ").split()
    return " ".join(word.capitalize() for word in parts)


def main():
    args = parse_args()

    repo_name = args.repo_name.strip()
    if not repo_name:
        raise SystemExit("repo_name is required.")

    base_dir = Path(args.base_dir).expanduser().resolve()
    repo_root = base_dir / repo_name

    if repo_root.exists() and any(repo_root.iterdir()):
        raise SystemExit(f"Target directory {repo_root} already exists and is not empty.")

    title = args.title or slug_to_title(repo_name)
    description = args.description or "Short description goes here."

    if HAS_RICH:
        console.print(f"\n[bold]Scaffolding new repo:[/bold] {repo_name}")
        console.print(f"Location: [cyan]{repo_root}[/cyan]")
        console.print(f"Title:    [cyan]{title}[/cyan]\n")
    else:
        print(f"\nScaffolding new repo: {repo_name}")
        print(f"Location: {repo_root}")
        print(f"Title:    {title}\n")

    os.makedirs(repo_root, exist_ok=True)
    created_items = create_structure(repo_root, repo_name, title, description)
    print_summary_table(repo_root, repo_name, created_items)


if __name__ == "__main__":
    main()