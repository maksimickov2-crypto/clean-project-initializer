# 🚀 Clean-Project Initializer CLI

![Project Demo](banan.gif)

> **Create clean project structures with empty files — start coding from scratch in seconds.**

A lightweight, interactive CLI tool that scaffolds new projects with a proper folder structure, language-specific `.gitignore`, and Git initialization — all with **empty (0-byte) files** so you can start writing code from a clean slate.

## ✨ Features

- **🎨 Beautiful TUI** — Numbered menu and rich formatting in the terminal
- **📁 Smart scaffolding** — Generates the right folder structure for each project type
- **📄 Empty files** — All source files are created at **0 bytes** for a true clean start
- **🔒 Smart `.gitignore`** — Automatically adds the correct `.gitignore` for each language
- **🔧 Git initialized** — Runs `git init` automatically inside the new project folder
- **⚡ Zero dependencies on remote APIs** — Everything runs 100% locally and for free

## 🛠️ Supported Project Types

| # | Type | Description |
|---|------|-------------|
| 1 | **Python** | Backend / Data Science — `src/` + `tests/` |
| 2 | **JavaScript** | Node.js / Backend — `src/` entry point |
| 3 | **Frontend** | HTML / CSS / JS — separate `css/`, `js/`, `assets/` |
| 4 | **TypeScript** | Modern Web / Fullstack — `src/` → `dist/` |
| 5 | **Go** | High-load services / CLI — `cmd/`, `pkg/`, `internal/` |
| 6 | **C++** | Games / System software — `include/`, `src/`, CMake |

All source files (`.py`, `.js`, `.html`, `.css`, `.ts`, `.go`, `.cpp`, `.h`) are **empty** — just a blank canvas for your code.

## 📦 Installation

### Prerequisites

- Python 3.8 or higher
- Git installed and available in your PATH
- `pip` (Python package manager)

### Steps

```bash
# 1. Clone the repository
git clone https://github.com/YOUR_USERNAME/clean-project-initializer.git
cd clean-project-initializer

# 2. Install dependencies
pip install -r requirements.txt
```

## 🚀 Usage

Run the tool from your terminal:

```bash
python init_project.py
```

You'll be prompted to:

1. **Enter a project name** — e.g., `my-awesome-app`
2. **Choose a project type** — enter a number from 1 to 6

That's it! The tool creates everything for you.

### Example Session

```
┌─────────────────────────────────────────────────────────────────────────────┐
│   ✨  C L E A N  P R O J E C T  ✨                                          │
│   Initializer                                                               │
└────────────────────── Start coding from a blank slate ──────────────────────┘

» What should we call your project?
  Project name (default: my-awesome-project)
  > blog-app

               Select a project type
╔═════╦══════════════╦════════════════════════════╗
║  #  ║  Type        ║  Description               ║
╠═════╬══════════════╬════════════════════════════╣
║  1  ║  Python      ║  Backend / Data Science    ║
║  2  ║  JavaScript  ║  Node.js / Backend         ║
║  3  ║  Frontend    ║  HTML / CSS / JS           ║
║  4  ║  TypeScript  ║  Modern Web / Fullstack    ║
║  5  ║  Go          ║  High-load services / CLI  ║
║  6  ║  C++         ║  Games / System software   ║
╚═════╩══════════════╩════════════════════════════╝

  Your choice (1-6)
  > 1
  ✔ Selected: Python - Backend / Data Science

  🚀 Generating project...

┌──────┬──────────────────────┬──────────┐
│  ✔   │ src/main.py          │    empty │
│  ✔   │ tests/test_main.py   │    empty │
│  ✔   │ .gitignore           │ template │
│  ✔   │ requirements.txt     │ template │
│  ✔   │ README.md            │ template │
└──────┴──────────────────────┴──────────┘

  🔧 Initializing Git repository...
  ✔ Git repository initialized

├── 📂 src/
│   └── 📄 main.py
├── 📂 tests/
│   └── 📄 test_main.py
├── 🔒 .gitignore
├── 📝 requirements.txt
└── 📝 README.md

┌─────────────────────────────────────────────────────────────────────────────┐
│  🎉  Project 'blog-app' (python) created successfully!  🎉                  │
└─────────────────────────────────────────────────────────────────────────────┘

  1. cd blog-app
  2. code .  — open in your editor
  3. Start writing code in the empty files!
```

## 📂 Generated Structures

### 1. Python (Backend / Data Science)

```
my-project/
├── src/
│   └── main.py              ← empty (0 bytes)
├── tests/
│   └── test_main.py         ← empty (0 bytes)
├── .gitignore               ← excludes .venv/, __pycache__/
├── requirements.txt         ← template with comments
└── README.md                ← template
```

### 2. JavaScript / Node.js (Backend)

```
my-project/
├── src/
│   └── index.js             ← empty (0 bytes)
├── .gitignore               ← excludes node_modules/, .env
├── package.json             ← auto-filled with project name
└── README.md                ← template
```

### 3. Frontend (HTML / CSS / JS)

```
my-project/
├── css/
│   └── style.css            ← empty (0 bytes)
├── js/
│   └── main.js              ← empty (0 bytes)
├── assets/                  ← for images, fonts, icons
├── index.html               ← empty (0 bytes)
├── .gitignore               ← excludes editor settings
└── README.md                ← template
```

### 4. TypeScript (Modern Web / Fullstack)

```
my-project/
├── src/
│   └── index.ts             ← empty (0 bytes)
├── dist/                    ← compiled output (auto-created)
├── tsconfig.json            ← TypeScript compiler config
├── .gitignore               ← excludes node_modules/, dist/
├── package.json             ← auto-filled with project name
└── README.md                ← template
```

### 5. Go (High-load services / CLI)

```
my-project/
├── cmd/
│   └── main.go              ← empty (0 bytes)
├── pkg/                     ← reusable library code
├── internal/                ← private application code
├── .gitignore               ← excludes compiled binaries
├── go.mod                   ← module definition
└── README.md                ← template
```

### 6. C++ (Games / System Software)

```
my-project/
├── include/
│   └── main.h               ← empty (0 bytes)
├── src/
│   └── main.cpp             ← empty (0 bytes)
├── build/                   ← compilation artifacts (excluded)
├── CMakeLists.txt           ← CMake build configuration
├── .gitignore               ← excludes .obj, .exe, build/
└── README.md                ← template
```

## 📋 Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| `rich` | >= 13.0.0 | Beautiful terminal output (panels, tables, colors, tree view) |

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. **Fork** the repository
2. **Create** a feature branch (`git checkout -b feature/my-feature`)
3. **Commit** your changes (`git commit -m 'Add my feature'`)
4. **Push** to the branch (`git push origin feature/my-feature`)
5. **Open** a Pull Request

### Ideas for improvements:
- Add more project types (Rust, Swift, Kotlin, etc.)
- Support for templates with starter code
- Docker support
- Custom template paths

## 📝 License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

## ⭐ Show Your Support

If this tool saved you time, please consider **starring this repository**! ⭐

---

> Built with ❤️ for developers who love starting fresh.
