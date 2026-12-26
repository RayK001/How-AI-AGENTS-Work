# How-AI-AGENTS-Work
How to build an  AI AGENTS and how it perform different task


## Progress So Far (Setup & Repo Hygiene)

- Created the `RayK001/How-AI-AGENTS-Work` repository on GitHub and cloned it to `~/Desktop/How-AI-AGENTS-Work`.
- Verified repository layout: files (`agent.py`, `tools.py`, `requirements.txt`, `README.md`, `.gitignore`) and directories (`inbox/`, `output/`).
- Removed a stray `touch` directory created during initial setup.
- Added sample note files in `inbox/` (`week1.md` and `week2.md`) to use as test inputs for the agent.
- Updated `.gitignore` to exclude local secrets and artifacts (`.env`, `__pycache__/`, `venv/`, `.venv/`, `output/`, `.DS_Store`).

## Next Steps

- Implement sandboxed file tools in `tools.py`.
- Choose a model provider (Ollama locally or a cloud API) and build the agent loop in `agent.py`.

## What I Built in tools.py

An AI model on its own **cannot** open your folders, read your notes, or save a summary to your hard drive. It only reads text and suggests actions. **Tools** are the real Python functions we give it so it can safely interact with your project.

### Visual Diagram: How Block 1 Works

```text
                +-----------------------------------+
                |       AI Model (Next Step)        |
                |  Decides WHICH tool to call next  |
                +-----------------+-----------------+
                                  |
                         tool call (name + args)
                                  v
+-------------------------------------------------------------------+
|                           tools.py                                |
|                                                                   |
|  BASE_DIR = .../How-AI-AGENTS-Work                                |
|                                                                   |
|  +-----------------------+     +-------------------------------+  |
|  |     list_files()      |     |      read_file(filename)      |  |
|  | Scans inbox/ for note |     | Checks _safe_path() -> reads  |  |
|  | names (skips hidden)  |     | UTF-8 text or returns Error   |  |
|  +-----------+-----------+     +---------------+---------------+  |
|              |                                 |                  |
|              v                                 v                  |
|       [ inbox/ ]                        [ inbox/ ]                |
|    week1.md, week2.md                week1.md, week2.md           |
|                                                                   |
|  +-------------------------------------------------------------+  |
|  |             write_summary(filename, content)                |  |
|  | Forces .md + _safe_path() -> writes inside output/          |  |
|  +------------------------------+------------------------------+  |
|                                 |                                 |
|                                 v                                 |
|                          [ output/ ]                              |
|                     (ignored by .gitignore)                       |
+-------------------------------------------------------------------+

```

### How I Verified it

python -c "import tools; print(tools.list_files()); print(tools.read_file('week1.md'))"

### Expected output

['week1.md', 'week2.md']
# Week 1: AI Agents
An agent runs in a loop: perceive, plan, act, observe.

### PROJECT LAYOUT
How-AI-AGENTS-Work/
├── README.md          # Project notes and walkthrough
├── .gitignore         # Keeps secrets and local junk out of GitHub
├── agent.py           # Next step: the perceive -> plan -> act -> observe loop
├── tools.py           # Block 1: sandboxed file helpers
├── requirements.txt   # Next step: Python packages
├── inbox/
│   ├── week1.md       # Sample note 1
│   └── week2.md       # Sample note 2
└── output/            # Created/used when saving summaries (ignored locally)
