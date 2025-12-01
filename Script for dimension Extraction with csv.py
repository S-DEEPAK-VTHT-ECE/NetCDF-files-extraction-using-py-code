#Script for dimension Extraction with csv

import xarray as xr
import pandas as pd
from io import StringIO
import os

# File path
folder_path = r"C:\Users\sdeep\OneDrive\Desktop\IGCAR"
file_name = r"DWRIGCAR-Level1A-IGCAR_OPERATIONAL-26-IGCAR_OPERATIONAL_250KM-2025-07-21-044856-ELE-21.0.nc"
file_path = os.path.join(folder_path, file_name)

# Load NetCDF dataset
ds = xr.open_dataset(file_path)

# -----------------------------
# 1. Print dataset structure
# -----------------------------
print(ds)

# -----------------------------
# 2. Save the printed summary as CSV
# -----------------------------
# Capture the print output in a string buffer
buffer = StringIO()
print(ds, file=buffer)
ds_summary_str = buffer.getvalue()
buffer.close()

# Split the string into lines
lines = ds_summary_str.splitlines()

# Save lines as a CSV (one line per row)
summary_csv_path = os.path.join(folder_path, "DS_summary.csv")
pd.DataFrame({"Dataset_Summary": lines}).to_csv(summary_csv_path, index=False)

print("Dataset summary saved as CSV:", summary_csv_path)