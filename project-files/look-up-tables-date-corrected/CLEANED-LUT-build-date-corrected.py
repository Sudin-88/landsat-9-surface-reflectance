
import multiprocessing as mp
import numpy as np
import xarray as xr
from itertools import product
from Py6S import *


# Band tuple structure: (Py6S Wavelength, Band Code, Band Name)
band_info = [
    (PredefinedWavelengths.LANDSAT_OLI_B1, "B1", "Coastal Aerosol"),
    (PredefinedWavelengths.LANDSAT_OLI_B2, "B2", "Blue"),
    (PredefinedWavelengths.LANDSAT_OLI_B3, "B3", "Green"),
    (PredefinedWavelengths.LANDSAT_OLI_B4, "B4", "Red"),
    (PredefinedWavelengths.LANDSAT_OLI_B5, "B5", "NIR"),
    (PredefinedWavelengths.LANDSAT_OLI_B6, "B6", "SWIR1"),
    (PredefinedWavelengths.LANDSAT_OLI_B7, "B7", "SWIR2"),
]

# Define Sam Murphy's full parameter space (6,480 total iterations)
solar_zs_list = [0, 10, 20, 30, 40, 50, 60, 65, 70, 75]
h2o_list = [0, 0.25, 0.5, 1, 1.5, 2, 3, 5, 8.5]
o3_list = [0.0, 0.8]
aot_list = [0, 0.25, 0.5, 0.75, 1.0, 1.25, 1.5, 2.25, 3]
alt_list = [0, 1, 4, 7.75]




def build_band_lut(band_tuple):
    #Processes all 6,480 runs for a single band sequentially on one CPU core.
    
    band_id , band_code, band_name = band_tuple
    print(f"[Started] Worker PID {mp.current_process().pid} processing {band_code} ({band_name})...")


    # Initialize arrays for xa, xb, xc
    shape = (len(solar_zs_list), len(h2o_list), len(o3_list), len(aot_list), len(alt_list))
    xa_grid = np.zeros(shape)
    xb_grid = np.zeros(shape)
    xc_grid = np.zeros(shape)

    #Setup base 6S instance with fixed defaults
    s = SixS()
    s.altitudes.set_sensor_satellite_level()
    s.aero_profile = AeroProfile.Continental
    s.geometry = Geometry.User()
    s.geometry.view_z = 0
    s.geometry.month = 8
    s.geometry.day = 23
    s.wavelength = Wavelength(band_id)
    s.atmos_corr = AtmosCorr.AtmosCorrLambertianFromReflectance(0.1)

    # Product of enumerated lists -> 1 loop, zero nesting!
    run_count = 0
    for (i, solar_sz), (j, h2o), (k, o3), (l, aot), (m, alt) in product(
        enumerate(solar_zs_list),
        enumerate(h2o_list),
        enumerate(o3_list),
        enumerate(aot_list),
        enumerate(alt_list)
    ):
        # Pass values directly into 6S
        s.geometry.solar_z = solar_sz
        s.atmos_profile = AtmosProfile.UserWaterAndOzone(h2o, o3)
        s.aot550 = aot
        s.altitudes.set_target_custom_altitude(alt)
        
        try:
            s.run()
            # Direct, explicit 5D assignment using exact matrix coordinates
            xa_grid[i, j, k, l, m] = s.outputs.coef_xa
            xb_grid[i, j, k, l, m] = s.outputs.coef_xb
            xc_grid[i, j, k, l, m] = s.outputs.coef_xc
        except Exception:
            xa_grid[i, j, k, l, m] = np.nan
            xb_grid[i, j, k, l, m] = np.nan
            xc_grid[i, j, k, l, m] = np.nan

        # Progress tracking
        run_count += 1
        if run_count % 500 == 0:
            print(f"[{band_code}] Progress: {run_count} runs completed...")


    #build the xarray dataset
    ds = xr.Dataset(
    {
        "xa": (("solar_zs", "h2o", "o3", "aot", "alt"), xa_grid),
        "xb": (("solar_zs", "h2o", "o3", "aot", "alt"), xb_grid),
        "xc": (("solar_zs", "h2o", "o3", "aot", "alt"), xc_grid),
    },
    coords={
        "solar_zs": (["solar_zs"],solar_zs_list) , 
        "h2o": (["h2o"],h2o_list) ,
        "o3": (["o3"],o3_list) ,
        "aot": (["aot"],aot_list) ,
        "alt": (["alt"],alt_list) ,
    },
    attrs={
        "title": "Atmospheric Correction Lookup Table based on Sam Murphy's parameters.",
        "aero_profile":"Continental",
        "sensor": f"Landsat 8/9 OLI {band_code} ({band_name})",
        "reference_date": "January 4th (Perihelion normalization)",
    },
    )

    # Save output to NetCDF
    output_filename = f"py6s_lut_{band_code}_date_corrected.nc"
    ds.to_netcdf(output_filename)
    print(f"[Completed] Saved NetCDF dataset to: {output_filename}")



if __name__ == '__main__':
    # Limit to 4 CPU processes at a time for lower heat and zero system strain
    num_cores = 4
    print(f"Launching 6S LUT build across {num_cores} CPU cores...")

    with mp.Pool(processes=num_cores) as pool:
        pool.map(build_band_lut, band_info)

    print("All 7 Landsat OLI bands processed and saved to disk!")