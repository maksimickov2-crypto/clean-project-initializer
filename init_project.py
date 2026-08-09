#!/usr/bin/env python3
"""
Clean-Project Initializer CLI
Creates clean project structures with empty files for a fresh start.

Supports 6 project types: Python, JavaScript, Frontend, TypeScript, Go, C++.
All source files are created at 0 bytes so you can start coding from scratch.
"""

import os
import subprocess
import sys
from pathlib import Path

# Включаем UTF-8 для корректного отображения эмодзи на Windows
if sys.stdout.encoding and sys.stdout.encoding.lower() not in ("utf-8", "utf8"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stdin.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.text import Text
from rich import box

console = Console()

# ==============================================================================
# Constants
# ==============================================================================

PROJECT_TYPES = [
    {"name": "Python", "value": "python", "desc": "Backend / Data Science"},
    {"name": "JavaScript", "value": "javascript", "desc": "Node.js / Backend"},
    {"name": "Frontend", "value": "frontend", "desc": "HTML / CSS / JS"},
    {"name": "TypeScript", "value": "typescript", "desc": "Modern Web / Fullstack"},
    {"name": "Go", "value": "go", "desc": "High-load services / CLI"},
    {"name": "C++", "value": "cpp", "desc": "Games / System software"},
]

PROJECT_TEMPLATES = {
    "python": {
        "description": "Python Backend / Data Science",
        "files": [
            ("src/main.py", "empty"),
            ("tests/test_main.py", "empty"),
            (".gitignore", "template"),
            ("requirements.txt", "template"),
            ("README.md", "template"),
        ],
        "dirs": ["src", "tests"],
    },
    "javascript": {
        "description": "JavaScript / Node.js Backend",
        "files": [
            ("src/index.js", "empty"),
            (".gitignore", "template"),
            ("package.json", "template"),
            ("README.md", "template"),
        ],
        "dirs": ["src"],
    },
    "frontend": {
        "description": "Frontend / Web Site",
        "files": [
            ("css/style.css", "empty"),
            ("js/main.js", "empty"),
            ("index.html", "empty"),
            (".gitignore", "template"),
            ("README.md", "template"),
        ],
        "dirs": ["css", "js", "assets"],
    },
    "typescript": {
        "description": "TypeScript / Modern Web / Fullstack",
        "files": [
            ("src/index.ts", "empty"),
            ("tsconfig.json", "template"),
            (".gitignore", "template"),
            ("package.json", "template"),
            ("README.md", "template"),
        ],
        "dirs": ["src", "dist"],
    },
    "go": {
        "description": "Go / High-load services / CLI",
        "files": [
            ("cmd/main.go", "empty"),
            (".gitignore", "template"),
            ("go.mod", "template"),
            ("README.md", "template"),
        ],
        "dirs": ["cmd", "pkg", "internal"],
    },
    "cpp": {
        "description": "C++ / Games / System Software",
        "files": [
            ("include/main.h", "empty"),
            ("src/main.cpp", "empty"),
            ("CMakeLists.txt", "template"),
            (".gitignore", "template"),
            ("README.md", "template"),
        ],
        "dirs": ["include", "src", "build"],
    },
}

PACKAGE_JSON_TEMPLATE = """{{
  "name": "{project_name}",
  "version": "1.0.0",
  "description": "",
  "main": "index.js",
  "scripts": {{
    "start": "node src/index.js",
    "test": "echo \\"Error: no test specified\\" && exit 1"
  }},
  "keywords": [],
  "author": "",
  "license": "ISC"
}}
"""

TSCONFIG_TEMPLATE = """{{
  "compilerOptions": {{
    "target": "ES2020",
    "module": "commonjs",
    "outDir": "./dist",
    "rootDir": "./src",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true
  }},
  "include": ["src/**/*"]
}}
"""

REQUIREMENTS_TEMPLATE = """# Main dependencies
# Add your packages below, for example:
# flask>=2.0.0
# numpy>=1.24.0

"""

GO_MOD_TEMPLATE = """module {project_name}

go 1.21

"""

CMAKE_TEMPLATE = """cmake_minimum_required(VERSION 3.10)
project({project_name})

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

# Include header files
include_directories(include)

# Add executable
add_executable({project_name} src/main.cpp)

"""

README_TEMPLATE = """# {project_name}

> Clean project starter - start coding from a blank slate.

## Run

```bash
# Run instructions will be added here
```
"""

GITIGNORE_TEMPLATES = {
    "python": """# Python
__pycache__/
*.py[cod]
*.egg-info/
dist/
build/
.venv/
venv/
env/
*.log
.env
.pytest_cache/
.mypy_cache/
""",
    "javascript": """# Node.js
node_modules/
npm-debug.log*
yarn-debug.log*
yarn-error.log*
.DS_Store
dist/
build/
.env
*.log
coverage/
.nyc_output/
""",
    "frontend": """# Browser
.DS_Store
*.log

# Editors
.vscode/
.idea/
*.swp
*.swo

# Build output (if any)
dist/
build/
""",
    "typescript": """# Node.js
node_modules/
npm-debug.log*
yarn-debug.log*
yarn-error.log*
.DS_Store
.env
*.log

# Build output
dist/
build/
*.tsbuildinfo

# Editors
.vscode/
.idea/
""",
    "go": """# Go compiled binaries
*.exe
*.out

# Go build directory
bin/
vendor/

# IDE
.vscode/
.idea/
*.swp

# Test coverage
coverage.out
coverage.html
""",
    "cpp": """# C++ build artifacts
build/
*.obj
*.o
*.exe
*.out
*.a
*.so
*.dll
*.dylib

# IDE
.vscode/
.idea/
*.swp
*.swo

# OS files
.DS_Store
Thumbs.db
""",
}


# ==============================================================================
# Utility functions
# ==============================================================================


def get_desktop_path() -> Path:
    """
    Returns the real path to the user's Desktop folder.
    Uses Windows API so it works correctly with OneDrive redirection.
    """
    if os.name == "nt":
        import ctypes
        import ctypes.wintypes
        buf = ctypes.create_unicode_buffer(ctypes.wintypes.MAX_PATH)
        ctypes.windll.shell32.SHGetFolderPathW(None, 0, None, 0, buf)
        return Path(buf.value)
    return Path.home() / "Desktop"


def create_empty_file(file_path: Path) -> None:
    """Creates an empty file (0 bytes). Creates parent dirs if needed."""
    file_path.parent.mkdir(parents=True, exist_ok=True)
    file_path.touch()


def create_file_with_content(file_path: Path, content: str) -> None:
    """Creates a file with the given content."""
    file_path.parent.mkdir(parents=True, exist_ok=True)
    file_path.write_text(content, encoding="utf-8")


def init_git(project_dir: Path) -> bool:
    """Runs `git init` in the given directory."""
    try:
        subprocess.run(
            ["git", "init"],
            cwd=str(project_dir),
            check=True,
            capture_output=True,
        )
        console.print("  [bold green]✔ Git repository initialized[/bold green]")
        return True
    except FileNotFoundError:
        console.print("\n  [bold yellow]⚠ Git not found in PATH[/bold yellow]")
        console.print("  [dim]Install Git: https://git-scm.com/downloads[/dim]\n")
        return False
    except subprocess.CalledProcessError as e:
        console.print(f"\n  [bold red]✘ Git init error:[/bold red] {e}")
        return False


# ==============================================================================
# Main functions
# ==============================================================================

def print_header() -> None:
    """Prints a beautiful welcome header with ASCII art."""
    logo = Text()
    logo.append("✨  C L E A N  P R O J E C T  ✨\n", style="bold cyan")
    logo.append("Initializer", style="bold magenta")
    console.print("")
    console.print(
        Panel(
            logo,
            subtitle="[dim]Start coding from a blank slate[/dim]",
            border_style="cyan",
            box=box.ROUNDED,
            padding=(1, 3),
        )
    )

    features = Table.grid(padding=(0, 2))
    features.add_column(style="green", justify="center")
    features.add_column(style="dim")
    features.add_row("[bold cyan]📁[/bold cyan]", "Clean folder structure")
    features.add_row("[bold green]📄[/bold green]", "Empty source files (0 bytes)")
    features.add_row("[bold yellow]🔒[/bold yellow]", "Smart .gitignore per language")
    features.add_row("[bold magenta]🔧[/bold magenta]", "Automatic git init")

    console.print(
        Panel(
            features,
            border_style="bright_black",
            box=box.ROUNDED,
            padding=(1, 3),
            title="[bold]Features[/bold]",
        )
    )
    console.print("")


def ask_project_name() -> str:
    """Asks the user for the project name with a nice prompt."""
    console.print("[bold cyan]»[/bold cyan] [bold]What should we call your project?[/bold]")
    console.print("  [bold green]Project name[/bold green] [dim](default: my-awesome-project)[/dim]")
    name = input("  > ").strip()
    if not name:
        name = "my-awesome-project"
    return name


def ask_project_type() -> str:
    """Asks the user for the project type using a beautiful table."""
    table = Table(
        title="[bold cyan]Select a project type[/bold cyan]",
        box=box.DOUBLE,
        border_style="cyan",
        show_header=True,
        header_style="bold magenta",
        padding=(0, 2),
    )
    table.add_column("[bold]#[/bold]", justify="center", style="cyan")
    table.add_column("[bold]Type[/bold]", style="bold white")
    table.add_column("[bold]Description[/bold]", style="dim")

    for i, pt in enumerate(PROJECT_TYPES, 1):
        table.add_row(str(i), pt["name"], pt["desc"])

    console.print("")
    console.print(table)
    console.print("")
    console.print("  [bold yellow]Your choice[/bold yellow] [dim](1-6)[/dim]")

    while True:
        choice = input("  > ").strip()
        try:
            idx = int(choice) - 1
            if 0 <= idx < len(PROJECT_TYPES):
                selected = PROJECT_TYPES[idx]
                console.print(
                    f"  [bold green]✔ Selected:[/bold green] [bold cyan]{selected['name']}[/bold cyan]"
                    f" [dim]- {selected['desc']}[/dim]\n"
                )
                return selected["value"]
            console.print("  [bold red]✘ Enter a number from 1 to 6[/bold red]")
        except ValueError:
            console.print("  [bold red]✘ Enter a number from 1 to 6[/bold red]")


def generate_project(project_name: str, project_type: str) -> Path:
    """Generates the full project structure on the Desktop."""
    safe_name = project_name.strip().lower().replace(" ", "-").replace("_", "-")
    desktop = get_desktop_path()
    project_dir = desktop / safe_name

    if project_dir.exists():
        console.print(f"\n  [bold red]✘ Folder '{safe_name}' already exists![/bold red]")
        console.print("  [dim]Choose a different name or delete the existing folder.[/dim]\n")
        sys.exit(1)

    template = PROJECT_TEMPLATES.get(project_type)
    if template is None:
        console.print(f"\n  [bold red]✘ Unknown project type: {project_type}[/bold red]")
        sys.exit(1)

    console.print(
        Panel(
            f"[bold cyan]📁[/bold cyan] [bold]Generating[/bold] "
            f"[bold magenta]'{safe_name}'[/bold magenta] "
            f"[dim]({template['description']})[/dim]",
            border_style="bright_black",
            box=box.ROUNDED,
        )
    )

    project_dir.mkdir(parents=True, exist_ok=True)

    # Красивая таблица файлов
    files_table = Table(box=box.ROUNDED, border_style="bright_black", show_header=False, padding=(0, 1))
    files_table.add_column("", justify="center", width=4)
    files_table.add_column("File", style="bold white")
    files_table.add_column("Status", justify="right")

    for file_rel, file_type in template["files"]:
        file_path = project_dir / file_rel
        if file_type == "empty":
            create_empty_file(file_path)
            files_table.add_row("[bold green]✔[/bold green]", f"[dim]{file_rel}[/dim]", "[green]empty[/green]")
        elif file_rel == ".gitignore":
            content = GITIGNORE_TEMPLATES.get(project_type, "")
            create_file_with_content(file_path, content)
            files_table.add_row("[bold green]✔[/bold green]", f"[dim]{file_rel}[/dim]", "[yellow]template[/yellow]")
        else:
            content = _fill_template(file_rel, safe_name)
            create_file_with_content(file_path, content)
            files_table.add_row("[bold green]✔[/bold green]", f"[dim]{file_rel}[/dim]", "[yellow]template[/yellow]")

    for dirname in template["dirs"]:
        (project_dir / dirname).mkdir(parents=True, exist_ok=True)

    console.print(files_table)
    return project_dir


def _fill_template(filename: str, project_name: str) -> str:
    """Fills a config file template with the project name."""
    if filename == "package.json":
        return PACKAGE_JSON_TEMPLATE.format(project_name=project_name)
    elif filename == "tsconfig.json":
        return TSCONFIG_TEMPLATE
    elif filename == "requirements.txt":
        return REQUIREMENTS_TEMPLATE
    elif filename == "go.mod":
        return GO_MOD_TEMPLATE.format(project_name=project_name)
    elif filename == "CMakeLists.txt":
        return CMAKE_TEMPLATE.format(project_name=project_name)
    elif filename == "README.md":
        return README_TEMPLATE.format(project_name=project_name)
    return ""


def show_tree(project_dir: Path) -> None:
    """Displays a beautiful project structure tree."""
    console.print("")
    console.print(
        Panel(
            "[bold cyan]🌳 Project structure[/bold cyan]",
            border_style="cyan",
            box=box.ROUNDED,
            padding=(0, 2),
        )
    )
    console.print("")

    def is_source(filename: str) -> bool:
        return filename.endswith((".py", ".js", ".html", ".ts", ".go", ".cpp", ".h", ".css"))

    def walk(current: Path, prefix: str = ""):
        entries = sorted([e for e in current.iterdir() if e.name != ".git"], key=lambda e: (e.is_file(), e.name.lower()))
        for i, entry in enumerate(entries):
            is_last = i == len(entries) - 1
            connector = "└── " if is_last else "├── "
            if entry.is_dir():
                console.print(f"{prefix}{connector}[bold blue]📂 {entry.name}[/bold blue]/")
                next_prefix = prefix + ("    " if is_last else "│   ")
                walk(entry, next_prefix)
            else:
                if entry.name == ".gitignore":
                    color, icon = "yellow", "🔒"
                elif is_source(entry.name):
                    color, icon = "green", "📄"
                else:
                    color, icon = "magenta", "📝"
                console.print(f"{prefix}{connector}[{color}]{icon} {entry.name}[/{color}]")

    walk(project_dir)
    console.print("")


def show_success(project_dir: Path, project_name: str, project_type: str) -> None:
    """Shows a beautiful success message with next steps."""
    console.print("")
    success = Panel(
        Text.assemble(
            ("🎉  Project ", "bold"),
            (f"'{project_name}'", "bold cyan"),
            (" (", ""),
            (project_type, "bold magenta"),
            (") created successfully!  ", ""),
            ("🎉", ""),
        ),
        border_style="green",
        box=box.ROUNDED,
        padding=(1, 2),
    )
    console.print(success)

    # Show the full path where the folder was created
    console.print(f"\n  [bold green]Location:[/bold green] [dim]{project_dir}[/dim]\n")

    steps = Table.grid(padding=(0, 1))
    steps.add_column(style="cyan", justify="right")
    steps.add_column()
    steps.add_row("[bold cyan]1.[/bold cyan]", f"[green]cd[/green] [bold]{project_dir}[/bold]")
    steps.add_row("[bold cyan]2.[/bold cyan]", f"[green]code .[/green]  — open in your editor")
    steps.add_row("[bold cyan]3.[/bold cyan]", "Start writing code in the [bold]empty[/bold] files!")

    console.print(
        Panel(
            steps,
            title="[bold]Next steps[/bold]",
            border_style="bright_black",
            box=box.ROUNDED,
            padding=(1, 2),
        )
    )
    console.print("")


def main() -> None:
    """Main entry point."""
    try:
        print_header()
        project_name = ask_project_name()
        project_type = ask_project_type()

        console.print(f"\n  [bold]🚀 Generating project...[/bold]\n")

        project_dir = generate_project(project_name, project_type)

        console.print("\n  [bold]🔧 Initializing Git repository...[/bold]")
        init_git(project_dir)

        show_tree(project_dir)
        show_success(project_dir, project_name, project_type)

    except KeyboardInterrupt:
        console.print("\n\n  [dim]👋 Program interrupted. Goodbye![/dim]\n")
    except Exception as e:
        console.print(f"\n  [bold red]✘ Error:[/bold red] {e}")
        import traceback
        traceback.print_exc()

    # Keep the terminal open after completion
    console.print("[bold cyan]━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━[/bold cyan]")
    console.print("[bold]Press Enter to exit...[/bold]")
    try:
        input()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
