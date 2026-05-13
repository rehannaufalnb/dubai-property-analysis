import pandas as pd
import numpy as np

np.random.seed(42)

areas = {
    "Downtown Dubai":    {"base": 2200, "growth": 0.07, "weight": 0.10},
    "Dubai Marina":      {"base": 1800, "growth": 0.06, "weight": 0.13},
    "Jumeirah Village Circle": {"base": 950, "growth": 0.09, "weight": 0.16},
    "Business Bay":      {"base": 1600, "growth": 0.08, "weight": 0.12},
    "Palm Jumeirah":     {"base": 3500, "growth": 0.05, "weight": 0.07},
    "Deira":             {"base": 700,  "growth": 0.04, "weight": 0.10},
    "Al Barsha":         {"base": 1050, "growth": 0.05, "weight": 0.09},
    "Dubai Silicon Oasis":{"base": 750, "growth": 0.10, "weight": 0.08},
    "Arabian Ranches":   {"base": 1400, "growth": 0.06, "weight": 0.08},
    "Sports City":       {"base": 820,  "growth": 0.08, "weight": 0.07},
}

property_types = {
    "Apartment": {"size_range": (450, 2200), "weight": 0.60},
    "Villa":     {"size_range": (2000, 8000), "weight": 0.25},
    "Townhouse": {"size_range": (1500, 4000), "weight": 0.15},
}

rows = []
n = 2000

for _ in range(n):
    year = np.random.choice([2020, 2021, 2022, 2023, 2024],
                             p=[0.15, 0.16, 0.20, 0.25, 0.24])
    month = np.random.randint(1, 13)

    area = np.random.choice(list(areas.keys()),
                             p=[v["weight"] for v in areas.values()])
    ptype = np.random.choice(list(property_types.keys()),
                              p=[v["weight"] for v in property_types.values()])

    base_price_sqft = areas[area]["base"]
    growth = areas[area]["growth"]
    years_since_2020 = year - 2020
    price_sqft = base_price_sqft * ((1 + growth) ** years_since_2020)
    price_sqft *= np.random.uniform(0.88, 1.12)  # noise

    size_min, size_max = property_types[ptype]["size_range"]
    size_sqft = np.random.randint(size_min, size_max)

    total_price = price_sqft * size_sqft
    rental_yield = np.random.uniform(5.0, 9.5)

    rows.append({
        "transaction_id": f"DXB-{_+1:05d}",
        "year": year,
        "month": month,
        "area": area,
        "property_type": ptype,
        "size_sqft": size_sqft,
        "price_per_sqft_aed": round(price_sqft, 2),
        "total_price_aed": round(total_price, 2),
        "rental_yield_pct": round(rental_yield, 2),
    })

df = pd.DataFrame(rows)
df.to_csv("/home/claude/dubai_properties.csv", index=False)
print(f"Dataset created: {len(df)} rows")
print(df.head())
