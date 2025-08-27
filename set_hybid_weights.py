import os
import sys
import numpy as np
from netCDF4 import Dataset  # http://code.google.com/p/netcdf4-python/
import argparse
import numpy.ma as ma

file_wgt_ens = 'mpas.hyb_coef_ens.nc'
file_wgt_sta = 'mpas.hyb_coef_static.nc'

f_e = Dataset(file_wgt_ens, "r+", format="NETCDF4") #Dataset is the class behavior to open the file
f_s = Dataset(file_wgt_sta, "r+", format="NETCDF4") #Dataset is the class behavior to open the file

var_for_modif_list = ["uReconstructZonal", "uReconstructMeridional", "temperature", "spechum", "surface_pressure", "qc", "qr", "qi", "qg", "qs"]
for var in var_for_modif_list:
   wgt_ens=f_e[var][:]
   wgt_sta=f_s[var][:]
   wgt_ens=0.75
   wgt_sta=0.25
   f_e[var][:]=wgt_ens   #overwrite
   f_s[var][:]=wgt_sta   #overwrite
   del(wgt_ens)
   del(wgt_sta)

f_e.close()
f_s.close()

quit()
