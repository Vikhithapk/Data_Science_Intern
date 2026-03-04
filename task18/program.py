import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
df=sns.load_dataset("iris")
print(df.head())
print(df.tail())
print(df.describe())
print(df.info())
print(df.shape) # it is used to show the shape of the data how many rows and columns it have
print(df.size) # it is used to show the total number of elements in the dataset
print(df.index)
print(df.columns)
print(df.dtypes)
print(df.keys())
print(df.values)
print(df.duplicated().sum())
sns.histplot(df['sepal_length'],kde=True)
sns.histplot(df)
plt.show()
sns.pairplot(df,hue='species')
plt.show()
sns.countplot(x='species',data=df)
plt.show()
print(df['species'].value_counts())
plt.show()
