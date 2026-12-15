# Task 2: Git and GitHub Workflow

## What Was Done Locally in `ai-training-week1/`
1. Initialized a Git repository on branch `main` (`git init -b main`).
2. Added `.gitignore` (`.env`, `__pycache__/`, `.venv/`, `*.log`) and committed it (`a01b869`).
3. Created branch `feature/add-charts`, added `charts.py` and `employees.csv`, and committed (`ed8e4b5`).
4. Merged `feature/add-charts` into `main` (`2ee4512`).
5. Created a deliberate merge conflict in `README.md` using two branches (`branch-readme-a` and `branch-readme-b`), merged `branch-readme-a`, triggered the conflict on `branch-readme-b`, resolved `README.md`, and committed the merge (`fb820f4`).
6. Saved `git log --oneline --graph --all --decorate` output to `git_log_graph.txt`.
7. Added remote `origin` pointing to `https://github.com/ragul1106-svg/Python_Training-.git`.

## Push to GitHub & Open Pull Request
Run these commands from `Task-2/ai-training-week1` (authenticate with your GitHub account if prompted):
```bash
git push -u origin main
git push -u origin feature/add-charts
```
Then on GitHub (`https://github.com/ragul1106-svg/Python_Training-`), open a Pull Request from `feature/add-charts` into `main` (or view the pushed branches and commit graph).
