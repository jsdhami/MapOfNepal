'''
import geopandas as gpd
import pandas as pd
import matplotlib.pyplot as plt
import fiona


# --------------------------------------------------
# Files (all in current directory)
# --------------------------------------------------
GDB_PATH = "Nepal_Boundaries.gdb"
CSV_PATH = "data.csv"

# --------------------------------------------------
# Check available layers (optional)
# --------------------------------------------------
print("Available layers in GDB:", fiona.listlayers(GDB_PATH))

# --------------------------------------------------
# Load Nepal international boundary
# --------------------------------------------------
nepal = gpd.read_file(GDB_PATH, layer="Nepal_Districts")

# Ensure WGS84 (longitude/latitude)
if nepal.crs and nepal.crs.to_string().lower() != "epsg:4326":
    nepal = nepal.to_crs(epsg=4326)

# --------------------------------------------------
# Load CSV data (must have latitude, longitude columns)
# --------------------------------------------------
df = pd.read_csv(CSV_PATH)

# --------------------------------------------------
# Plot
# --------------------------------------------------
fig, ax = plt.subplots(figsize=(7.2, 9.0))

# Nepal boundary
nepal.plot(ax=ax, edgecolor="black", facecolor="pink", linewidth=0.8, zorder=2)
# nepal.boundary.plot(ax=ax, edgecolor="pink", linewidth=0.8, zorder=5)


# Scatter points
ax.scatter(df["longitude"], df["latitude"], s=df['value'], alpha=0.85, zorder=3)

# Map extent and labels
ax.set_xlim(80.0, 88.2)
ax.set_ylim(26.3, 30.5)
ax.set_xlabel("Longitude (°E)")
ax.set_ylabel("Latitude (°N)")
ax.set_title("Nepal Map with CSV Scatter Data")

plt.tight_layout()
plt.show()
'''
import pandas as pd 
import matplotlib.pyplot as plt
import geopandas as gpd
import fiona


GDB_PATH = "Nepal_Boundaries.gdb"
CSV_PATH = "data.csv"

print("Available layers in GDB:", fiona.listlayers(GDB_PATH))

nepal = gpd.read_file(GDB_PATH, layer="Nepal_Districts")

if nepal.crs and nepal.crs.to_string().lower() != "epsg:4326":
    nepal = nepal.to_crs(epsg=4326)
    
df = pd.read_csv(CSV_PATH)

fig, ax = plt.subplots(figsize=(7.2, 9.0))

nepal.plot(ax=ax, edgecolor="black", facecolor="lightblue", linewidth=0.8, zorder=2)

ax.scatter(df["longitude"], df["latitude"], s=df['value'], alpha=0.85, zorder=3)

ax.set_xlim(80.0, 88.2)
ax.set_ylim(26.3, 30.5)
ax.set_xlabel("Longitude (°E)")
ax.set_ylabel("Latitude (°N)")
ax.set_title("Nepal Map with CSV Scatter Data")

plt.tight_layout()
plt.show()

