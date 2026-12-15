# Week 1 - Day 5: Telco Customer Churn Analysis & Reporting

## Project Structure (`15-12-2026/`)
- `Task1/` — Data cleaning (`notebooks/data_cleaning.ipynb`, `data/clean_data.csv`)
- `Task2/` — Exploratory analysis (`notebooks/exploratory_analysis.ipynb`)
- `Task3/` — Five visualisations (`notebooks/visualisations.ipynb`, `reports/figures/*.png`)
- `Task4/` — Executive summary (`SUMMARY_REPORT.md`), HTML report (`report.html`), and Streamlit app (`app.py`)

## How to Run the Project
1. **Create and activate a virtual environment:**
   ```bash
   python -m venv .venv
   # Windows:
   .venv\Scripts\activate
   # Mac/Linux:
   source .venv/bin/activate
   ```
2. **Install dependencies:**
   ```bash
   pip install -r 15-12-2026/Task4/requirements.txt
   ```
3. **Run the notebooks in order:**
   - `15-12-2026/Task1/notebooks/data_cleaning.ipynb`
   - `15-12-2026/Task2/notebooks/exploratory_analysis.ipynb`
   - `15-12-2026/Task3/notebooks/visualisations.ipynb`
4. **Export HTML report:**
   ```bash
   jupyter nbconvert --to html 15-12-2026/Task3/notebooks/visualisations.ipynb --output-dir 15-12-2026/Task4 --output report.html
   ```
5. **Run the Bonus Streamlit Dashboard:**
   ```bash
   streamlit run 15-12-2026/Task4/app.py
   ```
