import pandas as pd
import matplotlib.pyplot as plt

pd.set_option("display.width", 110)
pd.set_option("display.max_columns", 20)

# Завдання 2: велодоріжки Монреаля, 2012 рік (варіант 17)
df = pd.read_csv("comptagevelo2012.csv")
df = df.rename(columns={df.columns[1]: "Time"})

# первинний аналіз
print("df.head():")
print(df.head())
print("\ndf.info():")
df.info()
print("\ndf.describe():")
print(df.describe())

# оброблення даних
df["Date"] = pd.to_datetime(df["Date"], format="%d/%m/%Y")
df = df.drop(columns="Time")                       # у стовпці лише 00:00
paths = [c for c in df.columns if c != "Date"]
df[paths] = df[paths].fillna(0)                    # пропуски (Brébeuf, Pont_Jacques_Cartier) замінюємо нулями

# 1) загальна кількість велосипедистів за 2012 рік для всіх велодоріжок
per_path = df[paths].sum()
print("\nКількість велосипедистів по кожній велодоріжці:")
print(per_path.to_string())
print(f"\nЗагальна кількість велосипедистів за 2012 рік: {int(per_path.sum())}")

# 2) найпопулярніший місяць для трьох обраних велодоріжок
df["Month"] = df["Date"].dt.month
monthly = df.groupby("Month")[paths].sum()
chosen = ["Berri1", "Maisonneuve_1", "Parc"]
print("\nНайпопулярніший місяць за кількістю велосипедистів:")
for p in chosen:
    print(f"{p}: місяць {monthly[p].idxmax()} ({int(monthly[p].max())} велосипедистів)")

# 3) групування за місяцями, динаміка однієї велодоріжки (Berri1)
print("\nГрупування за місяцями (Berri1):")
print(monthly["Berri1"].to_string())

monthly["Berri1"].plot(kind="bar", color="steelblue", figsize=(9, 5))
plt.title("Кількість велосипедистів на велодоріжці Berri1 за місяцями, 2012")
plt.xlabel("Місяць")
plt.ylabel("Кількість велосипедистів")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("task2_berri1.png", dpi=150)
plt.close()