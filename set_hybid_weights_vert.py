import numpy as np
from netCDF4 import Dataset

file_wgt_ens = 'mpas.hyb_coef_ens_vert.nc'
file_wgt_sta = 'mpas.hyb_coef_static_vert.nc'

f_e = Dataset(file_wgt_ens, "r+", format="NETCDF4")
f_s = Dataset(file_wgt_sta, "r+", format="NETCDF4")

var_for_modif_list = ["stream_function", "velocity_potential", "uReconstructZonal", "uReconstructMeridional", "temperature", "spechum", "surface_pressure", "qc", "qr", "qi", "qg", "qs"]
var_for_modif_list = ["qc", "qr", "qi", "qg", "qs"]

# Set taper range
level_start = 40
f_sample = f_e[var_for_modif_list[0]]
vertical_dim = [dim for dim in f_sample.dimensions if 'nVertLevels' in dim or 'nLevels' in dim or 'lev' in dim]
if not vertical_dim:
    raise ValueError("Could not detect vertical dimension in variable.")
z_dim = vertical_dim[0]

n_levels = f_sample.shape[f_sample.dimensions.index(z_dim)]
level_end = n_levels - 1

# Create linear tapering weights
ensemble_weights = np.ones(n_levels) * 0.75
if level_start < n_levels:
    taper_levels = np.linspace(0.75, 0.25, level_end - level_start + 1)
    ensemble_weights[level_start:] = taper_levels
static_weights = 1.0 - ensemble_weights

print(f"Applying taper from level {level_start} to {level_end} (total levels: {n_levels})")

# Apply the tapered weights
for var in var_for_modif_list:
    shape = f_e[var].shape
    z_index = f_e[var].dimensions.index(z_dim)

    # reshape for broadcasting
    taper_ens = np.reshape(ensemble_weights, [-1 if i == z_index else 1 for i in range(len(shape))])
    taper_sta = np.reshape(static_weights, [-1 if i == z_index else 1 for i in range(len(shape))])

    f_e[var][:] = np.ones(shape) * taper_ens
    f_s[var][:] = np.ones(shape) * taper_sta

    print(f"Updated {var} with vertically tapered weights.")

f_e.close()
f_s.close()

