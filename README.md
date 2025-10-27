# Lovable Clone

An agent-style project that can read and write files inside a generated project to implement tasks programmatically.

Overview
- Agent entrypoint: [Lovable Clone/agent/main.py](Lovable Clone/agent/main.py).
- Graph/execution logic: [`agent.graph`](Lovable Clone/agent/graph.py) — coordinates `CoderState` steps.
- Tools for file operations and commands: [`agent.tools.write_file`](Lovable Clone/agent/tools.py), [`agent.tools.read_file`](Lovable Clone/agent/tools.py), [`agent.tools.list_file`](Lovable Clone/agent/tools.py), [`agent.tools.get_current_directory`](Lovable Clone/agent/tools.py), [`agent.tools.run_cmd`](Lovable Clone/agent/tools.py).
- State and prompts: [Lovable Clone/agent/states.py](Lovable Clone/agent/states.py), [Lovable Clone/agent/prompts.py](Lovable Clone/agent/prompts.py).

Quickstart
1. Create virtualenv and install dependencies.
2. Configure any required LLM keys in `.env`.
3. Initialize the project output folder (the code uses `Week 31 & 32/Lovable Clone/generated_project`).
4. Run the agent:
   ```sh
   python "Lovable Clone/agent/main.py"
   ```

Files and symbols
- [Lovable Clone/agent/main.py](Lovable Clone/agent/main.py) — runner for the agent.
- [`agent.graph`](Lovable Clone/agent/graph.py) — constructs tasks and calls tools like [`agent.tools.write_file`](Lovable Clone/agent/tools.py) and [`agent.tools.read_file`](Lovable Clone/agent/tools.py).
- [`agent.tools.safe_path_for_project`](Lovable Clone/agent/tools.py) — enforces safe file writes under the project root.
- Example outputs live under:
  - [Lovable Clone/generated_project/index.html](Lovable Clone/generated_project/index.html)
  - [Lovable Clone/generated_project_calculator/](Lovable Clone/generated_project_calculator/)

Notes
- The tools enforce writes only inside the configured PROJECT_ROOT to avoid accidental file system changes outside the sandbox.
- Inspect `agent/tools.py` to adapt behavior for different task granularities or OSs.