# Task 3: Terminal, VS Code, and Jupyter

## 1. Terminal Commands Practised
```bash
mkdir -p project/data project/notebooks project/reports
ls -la project
cd project/data
cp ../../employees.csv .
cp employees.csv employees_backup.csv
mv employees_backup.csv ../reports/employees_copy.csv
rm ../reports/employees_copy.csv
grep -i "chennai" employees.csv
```

## 2. `grep -i "chennai" employees.csv` Output & Explanation
Output:
```text
101,Aarav,Engineering,75000,Chennai
103,Karthik,Engineering,82000,Chennai
107,Vikram,Marketing,64000,Chennai
110,Meera,Engineering,78000,Chennai
113,Rahul,Sales,55000,Chennai
```
**Explanation:**
- `grep` searches for lines matching a pattern inside a file.
- The `-i` flag performs a **case-insensitive** search, so `"chennai"` matches `"Chennai"` in `employees.csv`.
- It returned all 5 employee rows located in Chennai.

## 3. VS Code Setup & Debugger
1. Install **Python** and **Pylance** extensions in VS Code.
2. Open Command Palette (`Ctrl+Shift+P`) -> **Python: Select Interpreter** -> choose `.venv`.
3. Open `project/debug_loop.py`, place a breakpoint on `bonus = salary * rate` (`F9`), and press `F5` (using `.vscode/launch.json`) to step through the loop and inspect variables (`index`, `salary`, `bonus`).

## 4. When to Use a Notebook vs a `.py` File
1. **Use a Jupyter Notebook (`.ipynb`)** for exploratory data analysis (EDA), inline charts, and sharing narrative reports with code and outputs.
2. **Use a Jupyter Notebook (`.ipynb`)** when iterating quickly on data transformations or presenting step-by-step experiments.
3. **Use a `.py` file** for production pipelines, reusable modules, CLI tools, and code that requires clean Git diffs and automated testing.
4. **Use a `.py` file** when deploying applications, running scheduled jobs, or collaborating in larger engineering codebases.
