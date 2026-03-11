#!/usr/bin/env python
# coding: utf-8

# **time_series_visualitation project**

# In[2]:


# importing libraries 
get_ipython().run_line_magic('matplotlib', 'inline')
import pandas as pd
import matplotlib.pyplot as plt 
import seaborn as sns
# loading the data 
df =pd.read_csv('pageview.data.csv',index_col='date',parse_dates=True)
df.head()


# In[4]:


df.shape


# In[5]:


# task 2:cleaning the data 
# A.clear loewr than (2.5th percentile)
# B. clear more than  97.5th percentile
df = df[
    (df['value'] >= df['value'].quantile(0.025)) & 
    (df['value'] <= df['value'].quantile(0.975))
]


# In[6]:


print(df.head())
print(f"the shape of the data: {df.shape}")


# **visualization**

# In[11]:


import matplotlib.pyplot as plt
df =df.sort_index()
fig, ax = plt.subplots(figsize=(15, 5))
ax.plot(df.index, df['value'], color='red', linewidth=1)

# labeling the graph title,
ax.set_title('Daily freeCodeCamp Forum Page Views 5/2016-12/2019')
ax.set_xlabel('Date')
ax.set_ylabel('Page Views')

plt.show()


# **Data visualization with bar chart** 

# In[8]:


# step 1:Data Preparation
# copying the data for bar chart
df_bar = df.copy()

# select the year and months from index(Date)
df_bar['year'] = df_bar.index.year
df_bar['month'] = df_bar.index.month_name()

# calculate the average grouping by years and months
df_bar = df_bar.groupby(['year', 'month'])['value'].mean().unstack()


# In[9]:


# step 2: setting the months set up
months = ['January', 'February', 'March', 'April', 'May', 'June', 
          'July', 'August', 'September', 'October', 'November', 'December']
df_bar = df_bar[months]


# In[10]:


# step 3: plotting the graph
fig = df_bar.plot(kind='bar', figsize=(15, 10), legend=True).get_figure()

plt.xlabel('Years')
plt.ylabel('Average Page Views')
plt.legend(title='Months', labels=months)
plt.show()


# **visualize with box plot**

# In[13]:


# task 1:data preprocessing for plot box plt
df_box=df.copy() # coping the data
df_box.reset_index(inplace=True)
# filtering the year and month from the date
df_box['year']= [d.year for d in df_box.date]
df_box['month']=[d.strftime('%b')for d in df_box.date]


# In[16]:


df_box.sample(10)


# In[28]:


# task 2: visualize with seaborn 
get_ipython().run_line_magic('matplotlib', 'widget')
import matplotlib.pyplot as plt
import seaborn as sns
# sorting the monthes starting from january
month_order =['Jan','Feb','Mar','Apr','May','Jun','jul','Aug','Sep','Oct','Nov','Dec']

# setting the two graph side by side with subplot
fig,(ax1,ax2) =plt.subplots(1,2,figsize=(10,5))

# 1. year wise box plot(trend)
sns.boxplot(x='year',y='value',data=df_box,ax=ax1)
ax1.set_title('year-wise Box plot (Trend)')
ax1.set_xlabel('year')
ax1.set_ylabel('page views')

# month-wise box plot(seasonality)
sns.boxplot(x='month',y='value',data=df_box,ax=ax2,order=month_order)
ax2.set_title('month-wise Box plot(Seasonality)')
ax2.set_xlabel('month')
ax2.set_ylabel('page views')


plt.show()




# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:




