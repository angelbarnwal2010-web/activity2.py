
import seaborn as sns
import matplotlib.pyplot as plt

df = sns.load_dataset('tips')
df = df.dropna()

print(df.head())
print(df.info())

# 1. Bar Plot
sns.barplot(x='day', y='total_bill', data=df)
plt.title('Average Customer Bill per Day')
plt.xlabel('Day')
plt.ylabel('Total Bill ($)')
plt.show()

# 2. Count Plot
sns.countplot(x='day', hue='sex', data=df)
plt.title('Count of Customers per Day by Gender')
plt.xlabel('Day')
plt.ylabel('Count')
plt.show()

# 3. Box Plot
sns.boxplot(x='day', y='total_bill', data=df)
plt.title('Customer Bill Distribution per Day')
plt.xlabel('Day')
plt.ylabel('Total Bill ($)')
plt.show()

# 4. Strip Plot
sns.stripplot(x='day', y='total_bill', data=df)
plt.title('Every Customer Bill per Day (Strip Plot)')
plt.xlabel('Day')
plt.ylabel('Total Bill ($)')
plt.show()

# 5. Swarm Plot
sns.swarmplot(x='day', y='total_bill', data=df)
plt.title('Every Customer Bill per Day (Swarm Plot)')
plt.xlabel('Day')
plt.ylabel('Total Bill ($)')
plt.show()

# 6. Joint Plot
sns.jointplot(x='total_bill', y='tip', data=df)
plt.show()

# 7. KDE Joint Plot
sns.jointplot(x='total_bill', y='tip', data=df, kind='kde')
plt.show()

# 8. Pair Plot
sns.pairplot(df[['total_bill', 'tip', 'size']])
plt.show()

# 9. Point Plot
sns.pointplot(x='day', y='total_bill', hue='sex', data=df)
plt.title('Average Customer Bill per Day by Gender')
plt.xlabel('Day')
plt.ylabel('Average Bill ($)')
plt.show()

# 10. Linear Regression Plot
sns.lmplot(x='total_bill', y='tip', data=df)
plt.show()
