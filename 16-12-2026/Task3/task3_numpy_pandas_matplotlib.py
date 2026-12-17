"""Week 1 Weekly Assessment | Task 3: NumPy, Pandas, Cleaning, Merge, and Matplotlib."""

import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FIG_DIR = os.path.join(BASE_DIR, "figures")
os.makedirs(FIG_DIR, exist_ok=True)


def run_numpy_section() -> None:
    print("=== 1. NumPy Marks Analysis ===")
    marks = np.array([
        [78, 85, 90],
        [65, 70, 72],
        [88, 92, 95],
        [55, 60, 68],
    ])
    print("Shape:", marks.shape)
    print("Student averages (axis=1):", np.round(marks.mean(axis=1), 2))
    print("Subject averages (axis=0):", np.round(marks.mean(axis=0), 2))

    grace_marks = marks + 5  # broadcasting
    print("After +5 grace marks (capped at 100):")
    grace_marks = np.clip(grace_marks, 0, 100)
    print(grace_marks)

    weights = np.array([0.3, 0.3, 0.4])
    weighted_scores = np.dot(grace_marks, weights)
    print("Weighted scores (np.dot):", np.round(weighted_scores, 2))


def run_pandas_and_charts() -> None:
    print("\n=== 2. Pandas Exploration (Clean employees.csv) ===")
    clean_emp_path = os.path.join(BASE_DIR, "..", "Task1", "employees.csv")
    emp_df = pd.read_csv(clean_emp_path)
    emp_df.info()
    print("\nDescribe:\n", emp_df.describe())
    print("\nloc[0:2, ['name', 'salary']]:\n", emp_df.loc[0:2, ["name", "salary"]])
    print("\niloc[0:2, 1:4]:\n", emp_df.iloc[0:2, 1:4])
    print("\nIT Employees:\n", emp_df[emp_df["department"] == "IT"])

    print("\n=== 3. Cleaning Dirty Employees (2 missing, 1 duplicate) ===")
    dirty_df = pd.read_csv(os.path.join(BASE_DIR, "employees_dirty.csv"))
    print(f"Before -> Rows: {len(dirty_df)}, Missing salaries: {dirty_df['salary'].isna().sum()}, Duplicates: {dirty_df.duplicated().sum()}")

    cleaned_df = dirty_df.drop_duplicates().copy()
    median_salary = cleaned_df["salary"].median()
    cleaned_df["salary"] = cleaned_df["salary"].fillna(median_salary).astype(int)
    cleaned_df["id"] = cleaned_df["id"].astype(int)
    print(f"After  -> Rows: {len(cleaned_df)}, Missing salaries: {cleaned_df['salary'].isna().sum()}, Duplicates: {cleaned_df.duplicated().sum()}")

    print("\n=== 4. Groupby & Merges with departments.csv ===")
    dept_stats = emp_df.groupby("department").agg(
        headcount=("id", "count"),
        avg_salary=("salary", "mean"),
        max_salary=("salary", "max"),
    ).round(2).reset_index()
    print(dept_stats)

    dept_df = pd.read_csv(os.path.join(BASE_DIR, "departments.csv"))
    inner_m = pd.merge(dept_stats, dept_df, on="department", how="inner")
    left_m = pd.merge(dept_stats, dept_df, on="department", how="left")
    outer_m = pd.merge(dept_stats, dept_df, on="department", how="outer")

    print(f"\nMerge row counts -> inner: {len(inner_m)}, left: {len(left_m)}, outer: {len(outer_m)}")
    no_emp_depts = outer_m.loc[outer_m["headcount"].isna(), "department"].tolist()
    print("Department(s) with no employees (outer join):", no_emp_depts)

    # === 5. Four Matplotlib Charts ===
    # 1. Bar chart: Average salary by department
    fig, ax = plt.subplots(figsize=(7, 4.5))
    bars = ax.bar(dept_stats["department"], dept_stats["avg_salary"], color=["#1f77b4", "#2ca02c", "#ff7f0e", "#9467bd"], label="Avg Salary")
    ax.set_title("Average Salary by Department")
    ax.set_xlabel("Department")
    ax.set_ylabel("Average Salary (INR)")
    ax.legend()
    for b in bars:
        h = b.get_height()
        ax.text(b.get_x() + b.get_width() / 2, h + 1000, f"{h:,.0f}", ha="center", fontsize=9)
    ax.set_ylim(0, dept_stats["avg_salary"].max() * 1.15)
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_DIR, "1_dept_avg_salary_bar.png"), dpi=150)
    plt.close()

    # 2. Histogram: Salary distribution
    fig, ax = plt.subplots(figsize=(7, 4.5))
    ax.hist(emp_df["salary"], bins=4, color="#3f51b5", edgecolor="black", alpha=0.85, label="Employees")
    ax.set_title("Employee Salary Distribution")
    ax.set_xlabel("Salary (INR)")
    ax.set_ylabel("Count")
    ax.legend()
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_DIR, "2_salary_histogram.png"), dpi=150)
    plt.close()

    # 3. Scatter plot: Employee ID vs Salary by Department
    fig, ax = plt.subplots(figsize=(7, 4.5))
    for dept, grp in emp_df.groupby("department"):
        ax.scatter(grp["id"], grp["salary"], label=dept, s=90, edgecolors="k")
    ax.set_title("Employee ID vs Salary by Department")
    ax.set_xlabel("Employee ID")
    ax.set_ylabel("Salary (INR)")
    ax.legend(title="Department")
    ax.grid(True, linestyle="--", alpha=0.4)
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_DIR, "3_id_vs_salary_scatter.png"), dpi=150)
    plt.close()

    # 4. Line chart: Sorted salaries across employees
    sorted_df = emp_df.sort_values("salary")
    fig, ax = plt.subplots(figsize=(7, 4.5))
    ax.plot(sorted_df["name"], sorted_df["salary"], marker="o", color="#009688", linewidth=2, label="Salary")
    ax.set_title("Employee Salaries (Sorted Low to High)")
    ax.set_xlabel("Employee")
    ax.set_ylabel("Salary (INR)")
    ax.legend()
    ax.grid(True, linestyle="--", alpha=0.4)
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_DIR, "4_sorted_salaries_line.png"), dpi=150)
    plt.close()

    print("\nSaved 4 PNG charts to:", FIG_DIR)


if __name__ == "__main__":
    run_numpy_section()
    run_pandas_and_charts()
