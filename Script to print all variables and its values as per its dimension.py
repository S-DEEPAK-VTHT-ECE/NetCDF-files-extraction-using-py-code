#Script to print all variables and its values as per its dimension

import xarray as xr
import pandas as pd
import os
from functools import reduce

# Path to your NetCDF file
file_path = r"C:\Users\sdeep\OneDrive\Desktop\IGCAR\DWRIGCAR-Level1A-IGCAR_OPERATIONAL-26-IGCAR_OPERATIONAL_400KM-2025-07-21-045057-ELE-2.0.nc"

# Output folder and file
output_folder = r"C:\Users\sdeep\OneDrive\Desktop\IGCAR\output"
os.makedirs(output_folder, exist_ok=True)
output_file = os.path.join(output_folder, "output.csv")

# Load dataset
ds = xr.open_dataset(file_path)

# List to store DataFrames
dfs = []

# Iterate through all variables
for var_name in ds.data_vars:
    var = ds[var_name]
    print(f"Processing variable: {var_name} ...")

    # Skip scalar variables (no dimensions)
    if len(var.dims) == 0:
        df = pd.DataFrame({var_name: [var.values]})
    else:
        # Stack all dimensions
        stacked_var = var.stack(all_dims=var.dims).reset_index('all_dims')
        df = stacked_var.to_dataframe(name=var_name).reset_index()

    dfs.append(df)


# Function to merge two DataFrames on **common columns only**
def merge_on_common(df1, df2):
    # Variable columns: all columns not in common
    common_cols = df1.columns.intersection(df2.columns).tolist()
    # Merge on only common dimension columns
    return pd.merge(df1, df2, on=common_cols, how='outer')


# Merge all DataFrames
combined_df = reduce(merge_on_common, dfs)

# Save to CSV
combined_df.to_csv(output_file, index=False)
print(f"\nAll variables have been combined and saved to {output_file}")

