
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
import matplotlib.pyplot as plt

df = pd.read_csv("customers.csv")
X = df[["Age","AnnualIncome","SpendingScore"]]

X_scaled = StandardScaler().fit_transform(X)
kmeans = KMeans(n_clusters=4, random_state=42)
df["Segment"] = kmeans.fit_predict(X_scaled)

print(df.groupby("Segment").mean())

plt.scatter(df["AnnualIncome"], df["SpendingScore"], c=df["Segment"])
plt.xlabel("Income")
plt.ylabel("Spending Score")
plt.show()
