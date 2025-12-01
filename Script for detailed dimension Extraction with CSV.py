#Script for detailed dimension Extraction with CSV

import xarray as xr
import pandas as pd
import os

# File path
file_path = r"C:\Users\sdeep\OneDrive\Desktop\IGCAR\DWRIGCAR-Level1A-IGCAR_OPERATIONAL-26-IGCAR_OPERATIONAL_250KM-2025-07-21-044856-ELE-21.0.nc"
ds = xr.open_dataset(file_path)

# Create a list of variable names and their dimensions
variables_info = []

for var_name in ds.data_vars:
    var = ds[var_name]
    variables_info.append({
        "Variable": var_name,
        "Dimensions": str(var.dims),
        "Shape": str(var.shape),
        "Data type": str(var.dtype)
    })

# Convert to a DataFrame for easy viewing
df_vars = pd.DataFrame(variables_info)

# Print all variables and dimensions
print(df_vars)

# Optional: save as CSV
csv_path = os.path.join(os.path.dirname(file_path), "Variables_and_Dimensions.csv")
df_vars.to_csv(csv_path, index=False)
print("Variables and dimensions saved as CSV:", csv_path)