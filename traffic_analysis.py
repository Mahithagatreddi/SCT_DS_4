import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import folium

# ======================================================
# Create images folder
# ======================================================

os.makedirs("images", exist_ok=True)

# ======================================================
# Load Dataset (First 500000 rows for faster execution)
# ======================================================

print("Loading Dataset...")

df = pd.read_csv(
    "data/US_Accidents_March23.csv",
    nrows=500000
)

print("\nDataset Loaded Successfully!")

print("\nShape:", df.shape)

# ======================================================
# Dataset Information
# ======================================================

print("\nColumns:\n")
print(df.columns)

print("\nMissing Values:\n")
print(df.isnull().sum())

# ======================================================
# Convert Date Column (Fix for mixed datetime formats)
# ======================================================

df["Start_Time"] = pd.to_datetime(
    df["Start_Time"],
    format="mixed",
    errors="coerce"
)

df = df.dropna(subset=["Start_Time"])

# ======================================================
# Create New Features
# ======================================================

df["Hour"] = df["Start_Time"].dt.hour
df["Day"] = df["Start_Time"].dt.day_name()

# ======================================================
# Plot Style
# ======================================================

sns.set_style("whitegrid")

# ======================================================
# 1. Severity Distribution
# ======================================================

print("Creating Severity Distribution...")

plt.figure(figsize=(8,5))

sns.countplot(
    data=df,
    x="Severity",
    palette="viridis"
)

plt.title("Accident Severity Distribution")

plt.xlabel("Severity")

plt.ylabel("Count")

plt.tight_layout()

plt.savefig("images/severity_distribution.png")

plt.close()

# ======================================================
# 2. Weather Condition
# ======================================================

print("Creating Weather Condition Plot...")

weather = df["Weather_Condition"].value_counts().head(10)

plt.figure(figsize=(12,6))

sns.barplot(
    x=weather.values,
    y=weather.index,
    palette="coolwarm"
)

plt.title("Top 10 Weather Conditions")

plt.xlabel("Accident Count")

plt.ylabel("Weather Condition")

plt.tight_layout()

plt.savefig("images/weather_condition.png")

plt.close()

# ======================================================
# 3. Accidents by Hour
# ======================================================

print("Creating Hour-wise Analysis...")

plt.figure(figsize=(10,5))

sns.countplot(
    data=df,
    x="Hour",
    palette="magma"
)

plt.title("Accidents by Hour")

plt.xlabel("Hour")

plt.ylabel("Count")

plt.tight_layout()

plt.savefig("images/accidents_by_hour.png")

plt.close()

# ======================================================
# 4. Accidents by Day
# ======================================================

print("Creating Day-wise Analysis...")

days = [
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday"
]

plt.figure(figsize=(10,5))

sns.countplot(
    data=df,
    x="Day",
    order=days,
    palette="Set2"
)

plt.title("Accidents by Day")

plt.xlabel("Day")

plt.ylabel("Count")

plt.tight_layout()

plt.savefig("images/accidents_by_day.png")

plt.close()

# ======================================================
# 5. Temperature Distribution
# ======================================================

print("Creating Temperature Distribution...")

plt.figure(figsize=(8,5))

plt.hist(
    df["Temperature(F)"].dropna(),
    bins=30,
    color="orange"
)

plt.title("Temperature Distribution")

plt.xlabel("Temperature (F)")

plt.ylabel("Frequency")

plt.tight_layout()

plt.savefig("images/temperature_distribution.png")

plt.close()

# ======================================================
# 6. Visibility Distribution
# ======================================================

print("Creating Visibility Distribution...")

plt.figure(figsize=(8,5))

plt.hist(
    df["Visibility(mi)"].dropna(),
    bins=30,
    color="green"
)

plt.title("Visibility Distribution")

plt.xlabel("Visibility (Miles)")

plt.ylabel("Frequency")

plt.tight_layout()

plt.savefig("images/visibility_distribution.png")

plt.close()

# ======================================================
# 7. Top 10 States
# ======================================================

print("Creating State Analysis...")

states = df["State"].value_counts().head(10)

plt.figure(figsize=(10,6))

sns.barplot(
    x=states.index,
    y=states.values,
    palette="Blues_r"
)

plt.title("Top 10 States with Highest Accidents")

plt.xlabel("State")

plt.ylabel("Accident Count")

plt.tight_layout()

plt.savefig("images/top_states.png")

plt.close()

# ======================================================
# 8. Accident Hotspot Map
# ======================================================

print("Creating Accident Hotspot Map...")

sample = df.sample(
    n=1000,
    random_state=42
)

accident_map = folium.Map(
    location=[
        sample["Start_Lat"].mean(),
        sample["Start_Lng"].mean()
    ],
    zoom_start=4
)

for _, row in sample.iterrows():

    folium.CircleMarker(
        location=[row["Start_Lat"], row["Start_Lng"]],
        radius=2,
        color="red",
        fill=True,
        fill_opacity=0.6
    ).add_to(accident_map)

accident_map.save("images/accident_hotspots.html")

# ======================================================
# Finished
# ======================================================

print("\n===================================")
print("Analysis Completed Successfully!")
print("===================================\n")

print("Generated Files:\n")

print("1. severity_distribution.png")
print("2. weather_condition.png")
print("3. accidents_by_hour.png")
print("4. accidents_by_day.png")
print("5. temperature_distribution.png")
print("6. visibility_distribution.png")
print("7. top_states.png")
print("8. accident_hotspots.html")

print("\nAll files are saved inside the 'images' folder.")