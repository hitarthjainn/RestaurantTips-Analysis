import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/tips.csv")

print("Rows and columns:", df.shape)
print(df.head())
print()
print("Missing values:")
print(df.isnull().sum())
print("Duplicate rows:", df.duplicated().sum())
print()

df["tip_percent"] = df["tip"] / df["total_bill"] * 100
print("Tip percent summary:")
print(df["tip_percent"].describe().round(1))
print()

day_order = ["Thur", "Fri", "Sat", "Sun"]
print("Average tip percent by day:")
print(df.groupby("day")["tip_percent"].mean().reindex(day_order).round(1))
print()

for column in ["time", "smoker", "gender"]:
    print("Average tip percent by", column + ":")
    print(df.groupby(column)["tip_percent"].mean().round(1))
    print()

print("Average tip percent by group size:")
print(df.groupby("size")["tip_percent"].agg(["mean", "count"]).round(1))
print()

print("Correlation between bill and tip percent:")
print(df[["total_bill", "tip_percent"]].corr().round(2))

columns = ["day", "time", "smoker", "gender", "size"]
orders = {"day": day_order}

fig, axes = plt.subplots(2, 3, figsize=(14, 8))
for ax, column in zip(axes.flat, columns):
    sns.barplot(data=df, x=column, y="tip_percent", order=orders.get(column), errorbar=None, color="steelblue", ax=ax)
    ax.set_title("Average tip % by " + column)
    ax.set_ylabel("Tip %")
    ax.set_ylim(0, 25)
axes[1, 2].axis("off")
plt.tight_layout()
plt.savefig("images/tip_by_group.png", dpi=120)
plt.close()

plt.figure(figsize=(7, 5))
sns.scatterplot(data=df, x="total_bill", y="tip_percent", color="steelblue")
plt.title("Bill amount vs tip %")
plt.xlabel("Total bill ($)")
plt.ylabel("Tip %")
plt.savefig("images/bill_vs_tip_percent.png", dpi=120)
plt.close()
