"""Week 1 - Day 4 | Task 1: Charts with Matplotlib (+ Bonus 2x2 Subplots)."""

import os
import pandas as pd
import matplotlib.pyplot as plt

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(BASE_DIR, "employees.csv")

df = pd.read_csv(CSV_PATH)

# ---------------------------------------------------------
# 1. Bar chart: Average salary per department
# ---------------------------------------------------------
avg_salary = df.groupby("department")["salary"].mean().sort_values(ascending=False)

fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.bar(avg_salary.index, avg_salary.values, color=["#2b7bba", "#4caf50", "#ff9800", "#9c27b0", "#e91e63"])
ax.set_title("Average Salary per Department", fontsize=14, fontweight="bold")
ax.set_xlabel("Department", fontsize=11)
ax.set_ylabel("Average Salary (INR)", fontsize=11)
ax.set_ylim(0, avg_salary.max() * 1.15)

for bar in bars:
    height = bar.get_height()
    ax.text(
        bar.get_x() + bar.get_width() / 2,
        height + 1000,
        f"{height:,.0f}",
        ha="center",
        va="bottom",
        fontsize=9,
        fontweight="bold",
    )

plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "1_avg_salary_bar.png"), dpi=150)
plt.close()

# ---------------------------------------------------------
# 2. Histogram: Salaries with 5 bins
# ---------------------------------------------------------
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["salary"], bins=5, color="#3f51b5", edgecolor="black", alpha=0.85)
ax.set_title("Salary Distribution (5 Bins)", fontsize=14, fontweight="bold")
ax.set_xlabel("Salary (INR)", fontsize=11)
ax.set_ylabel("Number of Employees", fontsize=11)
ax.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "2_salary_histogram.png"), dpi=150)
plt.close()

# ---------------------------------------------------------
# 3. Scatter plot: id vs salary coloured by department with legend
# ---------------------------------------------------------
fig, ax = plt.subplots(figsize=(8, 5))
for dept, group in df.groupby("department"):
    ax.scatter(group["id"], group["salary"], label=dept, s=90, alpha=0.85, edgecolors="k")

ax.set_title("Employee ID vs Salary by Department", fontsize=14, fontweight="bold")
ax.set_xlabel("Employee ID", fontsize=11)
ax.set_ylabel("Salary (INR)", fontsize=11)
ax.legend(title="Department")
ax.grid(True, linestyle="--", alpha=0.4)

plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "3_id_vs_salary_scatter.png"), dpi=150)
plt.close()

# ---------------------------------------------------------
# 4. Line chart: Monthly sales (Jan to Jun) with markers
# ---------------------------------------------------------
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales = [12, 15, 14, 18, 22, 25]

fig, ax = plt.subplots(figsize=(8, 5))
ax.plot(months, sales, marker="o", color="#009688", linewidth=2.5, markersize=8, label="Monthly Sales")
ax.set_title("Monthly Sales (Jan - Jun)", fontsize=14, fontweight="bold")
ax.set_xlabel("Month", fontsize=11)
ax.set_ylabel("Sales (Units)", fontsize=11)
ax.legend()
ax.grid(True, linestyle="--", alpha=0.4)

for m, s in zip(months, sales):
    ax.text(m, s + 0.6, str(s), ha="center", va="bottom", fontsize=9)

ax.set_ylim(min(sales) - 2, max(sales) + 3)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "4_monthly_sales_line.png"), dpi=150)
plt.close()

# ---------------------------------------------------------
# Bonus Challenge: All 4 charts in a single 2x2 figure
# ---------------------------------------------------------
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle("Employee & Sales Dashboard (2x2 Subplots)", fontsize=16, fontweight="bold")

# Top-left: Bar chart
bars = axes[0, 0].bar(avg_salary.index, avg_salary.values, color=["#2b7bba", "#4caf50", "#ff9800", "#9c27b0", "#e91e63"])
axes[0, 0].set_title("Average Salary per Department")
axes[0, 0].set_xlabel("Department")
axes[0, 0].set_ylabel("Average Salary")
axes[0, 0].set_ylim(0, avg_salary.max() * 1.15)
for bar in bars:
    h = bar.get_height()
    axes[0, 0].text(bar.get_x() + bar.get_width() / 2, h + 1000, f"{h:,.0f}", ha="center", va="bottom", fontsize=8)

# Top-right: Histogram
axes[0, 1].hist(df["salary"], bins=5, color="#3f51b5", edgecolor="black", alpha=0.85)
axes[0, 1].set_title("Salary Distribution (5 Bins)")
axes[0, 1].set_xlabel("Salary")
axes[0, 1].set_ylabel("Frequency")
axes[0, 1].grid(axis="y", linestyle="--", alpha=0.5)

# Bottom-left: Scatter plot
for dept, group in df.groupby("department"):
    axes[1, 0].scatter(group["id"], group["salary"], label=dept, s=70, alpha=0.85, edgecolors="k")
axes[1, 0].set_title("Employee ID vs Salary by Department")
axes[1, 0].set_xlabel("Employee ID")
axes[1, 0].set_ylabel("Salary")
axes[1, 0].legend(title="Department", fontsize=8)
axes[1, 0].grid(True, linestyle="--", alpha=0.4)

# Bottom-right: Line chart
axes[1, 1].plot(months, sales, marker="o", color="#009688", linewidth=2, markersize=7, label="Sales")
axes[1, 1].set_title("Monthly Sales (Jan - Jun)")
axes[1, 1].set_xlabel("Month")
axes[1, 1].set_ylabel("Sales")
axes[1, 1].legend()
axes[1, 1].grid(True, linestyle="--", alpha=0.4)
for m, s in zip(months, sales):
    axes[1, 1].text(m, s + 0.5, str(s), ha="center", va="bottom", fontsize=8)
axes[1, 1].set_ylim(min(sales) - 2, max(sales) + 3)

plt.tight_layout(rect=[0, 0, 1, 0.96])
plt.savefig(os.path.join(BASE_DIR, "5_bonus_all_charts_subplots.png"), dpi=150)
plt.close()

print("All 5 charts generated successfully in:", BASE_DIR)
