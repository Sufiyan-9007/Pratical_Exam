#!/usr/bin/env python
# coding: utf-8

# In[100]:


import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# In[101]:


data={
    "date" : ["2026-01-01", "2026-01-02", "2026-01-03","2026-01-04"],
    "product" : ["pen", "shirt", "mouse", "shirt"],
    "category" : ["stationery", "clothing", "elctronics", "clothing"],
    "qty" : [10,20,5,45],
    "price": [10, 500, 650, 500],
    "sales" : [1000, 1000, None, 1550],}

df=pd.DataFrame(data)
df.to_csv("retail_sales.csv", index=False)
df


import os

print(os.getcwd())
print(os.path.abspath("retail_sales.csv"))


# In[102]:


class retail:
    def load_data(self,file_path):
        if not file_path.endswith(".csv"):
            print("invalid file")
            return
        self.df = pd.read_csv(file_path)
        print(self.df.isnull().sum())
        print(self.df[self.df["sales"].isnull()])
        self.df["date"] = pd.to_datetime(self.df["date"])

    def calculate_metrics(self):
        arr = np.array(self.df["sales"])
        total = np.sum(arr)
        avg = np.mean(arr)
        top = self.df.groupby("product")["qty"].idxmax()
        return total, avg, top

    def filter_data(self, category):
        return self.df[self.df["category"]==category]

    def display_summary(self):
        total, avg, top = self.calculate_metrics()
        print("Total:", total)
        print("Average:", avg)
        print("popular:", top)

    r = retail()
    r.load_data(r"F:\Data Analysis\retail_sales.csv")


# In[103]:


df.isnull().sum


# In[110]:


df.info()


# In[105]:


df["date"]=pd.to_datetime(df["date"])
df["sales"] = df["sales"].fillna(df["qty"]*df["price"])

print(df[df["category"] == "electronics"])


# In[106]:


arr = np.array(df["sales"])
print("Total:", np.sum(arr))
print("Average:", np.mean(arr))
print("popular:", df.groupby("product")["qty"].sum().idxmax())


# In[107]:


cat_sales = df.groupby("category")["sales"].sum()
plt.figure(dpi=300)
plt.bar(cat_sales.index, cat_sales.values, color="yellow")
plt.title("sales by category")
plt.show()


# In[108]:


plt.figure(dpi=300)
plt.plot(df["date"],df["sales"], marker=0 , color="red")
plt.title("sales ternd")
plt.xlabel("date")
plt.ylabel("sales")
plt.xticks(rotation=15)
plt.show()


# In[109]:


plt.figure(dpi=300)
cols =["price", "qty", "sales",]
sns.heatmap(df[cols].corr(), annot=True)
plt.title("correlation heatmap")
plt.show()


# In[111]:


df.to_csv(r"F:\Data Analysis\retail_sales.csv", index=False)


# In[ ]:





# In[ ]:




