# Week 1 - Weekly Assessment (`16-12-2026`)

## Setup Steps
1. Create and activate a virtual environment:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```
2. Install dependencies:
   ```powershell
   pip install -r ..\Task2\requirements.txt
   ```
3. Copy `..\Task2\.env.example` to `..\Task2\.env` and set `API_KEY`.
4. Run Tasks 1–3 (`src/task1_python_core.py`, `src/task2_files_apis.py`, `src/task3_numpy_pandas_matplotlib.py`) and open `notebooks/hr_analysis.ipynb`.

## 5-Line Summary of Findings
1. Out of 8 employees, 5 earn above 50,000 (`Rahul`, `Divya`, `Karthik`, `Meena`, `Suresh`) and 4 are based in Chennai (`Arun`, `Priya`, `Divya`, `Suresh`).
2. IT has the largest headcount (3 employees, avg salary 67,667), while Finance has the highest single salary (90,000) and Sales has the lowest average (41,000).
3. An outer merge with `departments.csv` revealed that the `Marketing` department currently has 0 employees despite having a 400,000 budget.
4. Data cleaning on dirty records successfully imputed 2 missing salaries using the median and removed 1 duplicate row.
5. External API integration (`jsonplaceholder.typicode.com/users`) and 404 error handling worked cleanly within the 5-second timeout.
