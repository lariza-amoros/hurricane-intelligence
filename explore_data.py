from tools.noaa import load_hurricane

df = load_hurricane("FIONA", 2022)


print("Dataset shape:")
print(df.shape)

print("\nMissing values:")
print(df.isna().sum())

# Metrics
print("\nMaximum wind speed:")
print(df["wind_knots"].max())

print("\nMinimum atmospheric pressure:")
print(df["pressure_hpa"].min())

print("\nAverage wind speed (knots):")
print(df["wind_knots"].mean())

print("\nMaximum wind speed (mph):")
print(df["wind_mph"].max())

print("\nFirst Observation (datetime):")
print(df["datetime"].min())

print("\nLast Observation (datetime):")
print(df["datetime"].max())

print("\nLatitude (min), (max):")
print(df["latitude"].min(), df["latitude"].max())

print("\nLongitude (min), (max):")
print(df["longitude"].min(), df["longitude"].max())

print("\nLandfalls:")
print((df["event"] == "L").sum())
