import pandas as pd
import matplotlib.pyplot as plt
import folium

print("Loading FULL dataset with optimization...")

df = pd.read_csv(
    "data/accidents.csv",
    low_memory=False
)

print("Loaded successfully ✅")

# =========================
# MEMORY OPTIMIZATION
# =========================

print("Optimizing memory...")

# Convert object columns to category (huge memory save)
for col in df.select_dtypes(include='object').columns:
    df[col] = df[col].astype('category')

# Convert time columns
df['Start_Time'] = pd.to_datetime(df['Start_Time'], errors='coerce')
df['End_Time'] = pd.to_datetime(df['End_Time'], errors='coerce')

print("Optimization done ✅")

# =========================
# FEATURE ENGINEERING
# =========================

df['Hour'] = df['Start_Time'].dt.hour
df['Day'] = df['Start_Time'].dt.day_name()

# =========================
# CLEANING
# =========================

df = df.dropna(subset=['Start_Time', 'Start_Lat', 'Start_Lng'])

# =========================
# ANALYSIS
# =========================

# Accidents by Hour
plt.figure()
df['Hour'].value_counts().sort_index().plot(kind='bar')
plt.title("Accidents by Hour")
plt.savefig("output/charts/accidents_by_hour.png")
plt.show()

# Severity
plt.figure()
df['Severity'].value_counts().plot(kind='pie', autopct='%1.1f%%')
plt.title("Severity Distribution")
plt.savefig("output/charts/severity.png")
plt.show()

# Weather
plt.figure()
df['Weather_Condition'].value_counts().head(10).plot(kind='bar')
plt.title("Weather Conditions")
plt.savefig("output/charts/weather.png")
plt.show()

print("Charts done ✅")

# =========================
# HOTSPOT MAP (USE SAMPLE)
# =========================

print("Creating map...")

sample = df.sample(5000)

m = folium.Map(location=[37.77, -122.42], zoom_start=5)

for _, row in sample.iterrows():
    folium.CircleMarker(
        location=[row['Start_Lat'], row['Start_Lng']],
        radius=2,
        color='red'
    ).add_to(m)

m.save("output/charts/accident_map.html")

print("Map created ✅")