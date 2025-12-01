#Script for Variables Extraction

import xarray as xr

# Full path to your NetCDF file
file_path = r"C:\Users\sdeep\OneDrive\Desktop\IGCAR\DWRIGCAR-Level1A-IGCAR_OPERATIONAL-26-IGCAR_OPERATIONAL_400KM-2025-07-21-045057-ELE-2.0.nc"

# Load dataset
ds = xr.open_dataset(file_path)

# Convert the dataset into a pandas DataFrame
df = ds.to_dataframe().reset_index()

# Save to CSV
csv_path = r"C:\Users\sdeep\OneDrive\Desktop\IGCAR\DWRIGCAR-Level1A-IGCAR_OPERATIONAL-26-IGCAR_OPERATIONAL_400KM-2025-07-21-045057-ELE-2.0.csv"
df.to_csv(csv_path, index=False)

print("CSV file created at:", csv_path)