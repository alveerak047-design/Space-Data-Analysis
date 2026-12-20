import pandas as pd
import matplotlib.pyplot as plt
data = pd.read_csv("PSCompPars_2026.12.20_00.31.26.csv", comment="#")
print(data.head())
print("Total Exoplanets:", len(data))
print(data["discoverymethod"].value_counts())
print(data["disc_year"].value_counts().sort_index())
year_counts = data["disc_year"].value_counts().sort_index()
plt.bar(year_counts.index, year_counts.values)
plt.title("Exoplanet Discoveries by Year")
plt.xlabel("Discovery Year")
plt.ylabel("Number of Exoplanets")
plt.tight_layout()
plt.show()
method_counts = data["discoverymethod"].value_counts()
plt.figure(figsize=(12, 6))

plt.bar(method_counts.index, method_counts.values)

plt.title("Exoplanet Discovery Methods")

plt.xlabel("Discovery Method")

plt.ylabel("Number of Exoplanets")

plt.xticks(rotation=45, ha="right")

plt.tight_layout()

plt.show()
planet_sizes = data["pl_rade"].dropna()
plt.figure(figsize=(10, 6))

plt.hist(planet_sizes, bins=30, color="purple", edgecolor="black")

plt.title("Distribution of Exoplanet Sizes")

plt.xlabel("Planet Radius (Earth Radii)")

plt.ylabel("Number of Exoplanets")

plt.tight_layout()

plt.show()
plt.figure(figsize=(12, 6))

plt.scatter(data["disc_year"], data["pl_rade"], alpha=0.5)

plt.title("Exoplanet Radius vs Discovery Year")

plt.xlabel("Discovery Year")

plt.ylabel("Planet Radius (Earth Radii)")

plt.tight_layout()

plt.show()
# Graph 5: Planet Radius by Discovery Method

top_methods = data["discoverymethod"].value_counts().head(4).index

filtered_data = data[
    data["discoverymethod"].isin(top_methods)
]

filtered_data = filtered_data.dropna(subset=["pl_rade"])

plt.figure(figsize=(10, 6))

filtered_data.boxplot(
    column="pl_rade",
    by="discoverymethod",
    rot=30
)

plt.title("Planet Radius by Discovery Method")
plt.suptitle("")
plt.xlabel("Discovery Method")
plt.ylabel("Planet Radius (Earth Radii)")

plt.tight_layout()
plt.show()
important_columns = ["pl_name", "discoverymethod", "disc_year", "pl_rade"]

print(data[important_columns].isnull().sum())
print("Missing radius percentage:", data["pl_rade"].isnull().mean() * 100)
radius_data = data.dropna(subset=["pl_rade"]).copy()

print("Planets available for radius analysis:", len(radius_data))
print("Duplicate planet names:", data["pl_name"].duplicated().sum())
print("Zero or negative radii:", (data["pl_rade"] <= 0).sum())
print(radius_data["pl_rade"].describe())
large_planets = radius_data[radius_data["pl_rade"] > 10]

print("Planets larger than 10 Earth radii:", len(large_planets))
print(radius_data.nlargest(10, "pl_rade")[["pl_name", "pl_rade", "discoverymethod"]])
print(data[data["pl_name"] == "V2376 Ori b"].T)
print(data.loc[data["pl_name"] == "V2376 Ori b", [
    "pl_name",
    "discoverymethod",
    "pl_rade",
    "pl_radj",
    "pl_bmasse",
    "pl_bmassj",
    "pl_orbper",
    "pl_orbsmax",
    "pl_radeerr1",
    "pl_radeerr2"
]].to_string(index=False))
top_10 = radius_data.nlargest(10, "pl_rade")

print(top_10[[
    "pl_name",
    "pl_rade",
    "pl_bmassj",
    "discoverymethod"
]].to_string(index=False))
print("Radius distribution:")
print(radius_data["pl_rade"].value_counts(bins=5).sort_index())