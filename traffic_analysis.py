import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_excel("website_traffic.xlsx")

print("First 5 rows:")
print(df.head())

print("\nAverage Session Duration:")
print(df["SessionDuration"].mean())

print("\nDrop-Off Count:")
print(df["DropOff"].value_counts())

df["DropOff"].value_counts().plot(kind="bar")
plt.title("Website Drop-Off Analysis")
plt.xlabel("Drop-Off")
plt.ylabel("Users")
plt.show()