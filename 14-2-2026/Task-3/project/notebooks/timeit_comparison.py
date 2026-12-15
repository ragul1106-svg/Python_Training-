#!/usr/bin/env python
# coding: utf-8

# # Week 1 - Day 4: Jupyter & Performance Timing
# 
# ## 1. Comparing List Comprehension vs For Loop with `%timeit`

# In[1]:


n = 10_000

def squares_for_loop(limit):
    result = []
    for i in range(limit):
        result.append(i * i)
    return result

def squares_list_comp(limit):
    return [i * i for i in range(limit)]


# ### Timing the For Loop

# In[2]:


get_ipython().run_line_magic('timeit', 'squares_for_loop(n)')


# ### Timing the List Comprehension

# In[3]:


get_ipython().run_line_magic('timeit', 'squares_list_comp(n)')


# ## 2. When to Use a Notebook vs a `.py` File
# 
# 1. **Use a Jupyter Notebook (`.ipynb`)** for exploratory data analysis (EDA), visualizing charts inline, and sharing narrative reports with code and outputs.
# 2. **Use a Jupyter Notebook (`.ipynb`)** when iterating quickly on data transformations, testing hypotheses, or teaching/presenting step-by-step workflows.
# 3. **Use a `.py` file** for production pipelines, reusable modules, automated scripts, and applications that need clean Git diffs and unit tests.
# 4. **Use a `.py` file** when deploying code to servers, scheduling cron jobs, or collaborating in large software engineering teams.
