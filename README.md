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
