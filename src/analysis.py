#!/usr/bin/env python
# coding: utf-8

# # Week 1 Assessment
# ## Employee Data Analysis
# ### Python and Data Enginnering
# 
# **Name;**Dhanush
# **Topics:**Pandas,Numpy,Matplotlib and Git

# In[1]:


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


# In[2]:


df =pd.read_csv("../data/employees.csv")
print(df.head())


# In[3]:


print(df.info())
print(df.describe())
print(df["department"].value_counts())


# In[4]:


get_ipython().run_line_magic('time', 'average_salary =df["salary"].mean()')
print("Average Salary:",average_salary)


# In[5]:


department_summary=df.groupby("department").agg(headcount=("name","count"),
average_salary=("salary","mean"),
maximum_salary=("salary","max"))
print(department_summary)


# In[12]:


department_summary["average_salary"].plot(
    kind="bar",
    title="Average Salary by Department"
)

plt.xlabel("Department")
plt.ylabel("Average Salary")
plt.tight_layout()
plt.show()


# In[ ]:




