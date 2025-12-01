#Script for dimension Extraction

import xarray as xr

file_path = r"C:\Users\sdeep\OneDrive\Desktop\IGCAR\DWRIGCAR-Level1A-IGCAR_OPERATIONAL-26-IGCAR_OPERATIONAL_250KM-2025-07-21-044856-ELE-21.0.nc"
ds = xr.open_dataset(file_path)

print(ds)
