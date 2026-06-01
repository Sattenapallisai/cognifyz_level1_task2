import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("Dataset.csv")

print(df.describe())
print("\nTop 10 Cities:")
print(df["City"].value_counts().head(10))
print("\nTop 10 Cuisines:")
print(df["Cuisines"].value_counts().head(10))
df["City"].value_counts().head(10).plot(kind="bar")
plt.title("Top 10 Cities")
plt.show()
df["Cuisines"].value_counts().head(10).plot(kind="bar")
plt.title("Top 10 Cuisines")
plt.show()