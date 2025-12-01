#Script to verify the dimensions of each variable detailly

import xarray as xr

# Path to your NetCDF file
file_path = r"C:\Users\sdeep\OneDrive\Desktop\IGCAR\DWRIGCAR-Level1A-IGCAR_OPERATIONAL-26-IGCAR_OPERATIONAL_400KM-2025-07-21-045057-ELE-2.0.nc"

# Load dataset
ds = xr.open_dataset(file_path)

# Iterate through all variables
for var_name in ds.data_vars:
    var = ds[var_name]
    print(f"\nVariable: {var_name}")
    print(f"Dimensions: {var.dims}")
    print(f"Shape: {var.shape}")

    # Stack all dimensions into one for a fully expanded table
    stacked_var = var.stack(all_dims=var.dims).reset_index('all_dims')

    # Convert to a DataFrame for nice printing
    df = stacked_var.to_dataframe(name=var_name).reset_index()
    print(df)
    print("-" * 100)

