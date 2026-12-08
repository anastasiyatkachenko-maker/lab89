import geonamescache
import pandas as pd

pd.set_option("display.width", 110)
pd.set_option("display.max_columns", 20)
pd.set_option("display.max_rows", 10)
pd.options.display.float_format = "{:,.0f}".format

# Завдання 1: pandas, CSV з практичної роботи 5
df = pd.read_csv("fdi_2015.csv", sep=";", na_values="..")
df = df.rename(columns={"2015 [YR2015]": "FDI_2015"})
df = df[["Country Name", "Country Code", "FDI_2015"]]

# доповнення набору двома показниками: населення та площа країни (джерело GeoNames)
countries = geonamescache.GeonamesCache().get_countries().values()
extra = pd.DataFrame(
    [{"Country Code": c["iso3"], "Population": c["population"],
      "Area_km2": c["areakm2"], "Continent": c["continentcode"]} for c in countries]
)
df = df.merge(extra, on="Country Code", how="left")
df.to_csv("fdi_2015_extended.csv", sep=";", index=False, encoding="utf-8-sig")

# базовий аналіз
print("Вміст DataFrame:")
print(df)
print("\ndf.head(3):")
print(df.head(3))
print("\ndf.dtypes:")
print(df.dtypes)
print("\ndf.shape:", df.shape)
print("\ndf.describe():")
print(df.describe())

# попереднє оброблення
df["Population"] = df["Population"].astype("Int64")           # зміна типу даних
df["FDI_per_capita"] = df["FDI_2015"] / df["Population"]       # новий розрахунковий стовпець
rich = df[df["FDI_per_capita"] > 1000]                         # фільтрація за умовою
print("\nКраїни з прямими іноземними інвестиціями понад 1000 USD на особу:", len(rich))
print(rich.sort_values("FDI_per_capita", ascending=False)      # сортування
      [["Country Name", "FDI_2015", "FDI_per_capita"]].head(10).to_string(index=False))

# групування за континентом
grouped = df.groupby("Continent")["FDI_2015"].agg(["count", "mean", "max", "min"])
print("\nГрупування за континентом (FDI_2015):")
print(grouped.round(0))
print("\nКількість унікальних континентів:", df["Continent"].nunique())
print("Кількість унікальних країн:", df["Country Code"].nunique())

# збереження результатів аналізу в новий CSV
grouped.round(0).to_csv("fdi_analysis_result.csv", sep=";", encoding="utf-8-sig")