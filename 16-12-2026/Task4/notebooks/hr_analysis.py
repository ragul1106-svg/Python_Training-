#!/usr/bin/env python
# coding: utf-8

# # Week 1 - Weekly Assessment | HR & Department Analysis
# 
# ## 1. Load Data & Benchmark Filtering with `%timeit`

# In[1]:


import pandas as pd
import matplotlib.pyplot as plt

emp_df = pd.read_csv("../data/employees.csv")
dept_df = pd.read_csv("../data/departments.csv")
emp_df


# In[2]:


get_ipython().run_line_magic('timeit', 'emp_df[emp_df["salary"] > 50000]["name"].tolist()')


# ## 2. Department Summary & Outer Merge

# In[3]:


dept_stats = emp_df.groupby("department").agg(
    headcount=("id", "count"),
    avg_salary=("salary", "mean"),
    max_salary=("salary", "max"),
).round(2).reset_index()

outer_merged = pd.merge(dept_stats, dept_df, on="department", how="outer")
outer_merged


# ## 3. Visualisations & Insights
# 
# ### Chart 1: Average Salary by Department

# In[4]:


fig, ax = plt.subplots(figsize=(7, 4))
ax.bar(dept_stats["department"], dept_stats["avg_salary"], color=["#1f77b4", "#2ca02c", "#ff7f0e", "#9467bd"], label="Avg Salary")
ax.set_title("Average Salary by Department")
ax.set_xlabel("Department")
ax.set_ylabel("Average Salary (INR)")
ax.legend()
plt.tight_layout()
plt.show()


# **Insight:** Finance has the highest average salary (90,000), followed by IT (67,667), while Sales has the lowest average (41,000).
# 
# ### Chart 2: Salary Distribution (Histogram)

# In[5]:


fig, ax = plt.subplots(figsize=(7, 4))
ax.hist(emp_df["salary"], bins=4, color="#3f51b5", edgecolor="black", label="Employees")
ax.set_title("Employee Salary Distribution")
ax.set_xlabel("Salary (INR)")
ax.set_ylabel("Count")
ax.legend()
plt.tight_layout()
plt.show()


# **Insight:** Most employees earn between 45,000 and 75,000, with one entry-level outlier at 30,000 and one senior earner at 90,000.
# 
# ### Chart 3: Employee ID vs Salary by Department (Scatter)

# In[6]:


fig, ax = plt.subplots(figsize=(7, 4))
for dept, grp in emp_df.groupby("department"):
    ax.scatter(grp["id"], grp["salary"], label=dept, s=80, edgecolors="k")
ax.set_title("Employee ID vs Salary by Department")
ax.set_xlabel("Employee ID")
ax.set_ylabel("Salary (INR)")
ax.legend(title="Department")
plt.tight_layout()
plt.show()


# **Insight:** IT employees cluster consistently in the upper-middle salary band (60,000–75,000) across employee IDs.
# 
# ### Chart 4: Sorted Employee Salaries (Line)

# In[7]:


sorted_df = emp_df.sort_values("salary")
fig, ax = plt.subplots(figsize=(7, 4))
ax.plot(sorted_df["name"], sorted_df["salary"], marker="o", color="#009688", label="Salary")
ax.set_title("Employee Salaries (Sorted Low to High)")
ax.set_xlabel("Employee")
ax.set_ylabel("Salary (INR)")
ax.legend()
plt.tight_layout()
plt.show()


# **Insight:** Salaries rise steadily from 30,000 (Arun) to 90,000 (Karthik) with a noticeable jump between HR/Sales and IT/Finance.
