
import numpy as np
import rasterio
from scipy.interpolate import RegularGridInterpolator
import xarray as xr

import xml.etree.ElementTree as ET


def process_band(LUT_PATH, MULT, ADD, L1_BAND_PATH, OUTPUT_PATH):

    # Main Code:
    # 1. Define LUT path and load dataset for Band 2
    lut_path = LUT_PATH
    lut = xr.open_dataset(lut_path)

    # Extract coordinates based on the exact NetCDF structure dimensions

    solar_zs_vals = lut.solar_zs.values
    h2o_vals = lut.h2o.values
    o3_vals = lut.o3.values
    aot_vals = lut.aot.values
    alt_vals = lut.alt.values

    # Extract 5D coefficient arrays
    xa_grid = lut.xa.values
    xb_grid = lut.xb.values
    xc_grid = lut.xc.values

    # Setup interpolators matching the exact dimension order (solar_zs, h2o, o3, aot, alt)
    coord_tuples = (solar_zs_vals, h2o_vals, o3_vals, aot_vals, alt_vals)

    interp_xa = RegularGridInterpolator(coord_tuples, xa_grid, method= 'linear',bounds_error=False, fill_value=np.nan)
    interp_xb = RegularGridInterpolator(coord_tuples, xb_grid, method= 'linear', bounds_error=False, fill_value=np.nan)
    interp_xc = RegularGridInterpolator(coord_tuples, xc_grid, method= 'linear' ,bounds_error=False, fill_value=np.nan)

    '''
    gemini le tala sab file haru open read garda float 32 ma convert garyo...i dont really
    see why do you need that so hataye maile aile lai...typecasting ta automatically
    huncha hola ni haina ra calulcation aghi ...
    pachi chaiye jasto lagyo vane rakhunla ...aile lai choddiye maile
    '''

    # 2. Load Aligned Rasters (Landsat L1 TOA reflectance, DEM, CAMS inputs)
    with rasterio.open(L1_BAND_PATH) as src:
        dn = src.read(1)
        profile = src.profile #pachi surface reflectance ma yeslai nai update garne
    RADIANCE_MULT = MULT
    RADIANCE_ADD = ADD
    toa_rad = dn * RADIANCE_MULT + RADIANCE_ADD


    with rasterio.open(r"D:\Backup\Downloads\Courses\Applied RS\Project-L1-L2-Github\DEM\etopo-matched-with-landsat-spatial.tif") as src:
        dem = src.read(1) / 1000.0  # Convert meters to km matching alt axis

    with rasterio.open(r"D:\Backup\Downloads\Courses\Applied RS\Project-L1-L2-Github\CAMS\2025-8-23-all-var-ready-to-use\2025-08-23-tcwv-ready-to-use.tif") as src:
        wv = src.read(1)

    with rasterio.open(r"D:\Backup\Downloads\Courses\Applied RS\Project-L1-L2-Github\CAMS\2025-8-23-all-var-ready-to-use\2025-08-23-gtco3-ready-to-use.tif") as src:
        o3 = src.read(1)

    with rasterio.open(r"D:\Backup\Downloads\Courses\Applied RS\Project-L1-L2-Github\CAMS\2025-8-23-all-var-ready-to-use\2025-08-23-aod550-ready-to-use.tif") as src:
        aod = src.read(1)




    # Solar Zenith Angle raster
    with rasterio.open(r"D:\Backup\Downloads\Courses\Applied RS\Project-L1-L2-Github\2025-08-23-landsat-9\L1\LC09_L1TP_141041_20250823_20250823_02_T1_SZA.TIF") as src:
        sza = src.read(1)/100

    #sza is given in 100th degree


    '''
    Landsat 8-9
    Collection 2 (C2)
    Level 2 Science Product (L2SP) Guide:
    SR is not run on scenes with a Solar Zenith Angle (SZA) of greater than 76º.

    btw hamro sza ko limit nai 75 cha and we put bounds_error = false ra fill_value =np.nan
    so no worries, extrapolation ni hudaina...just invalid value hucha..
    besides yetro value jadai janna yo scene ko lagi chai...coz sza ta lagbhav constant nai huncha
    ta certain thau ma for a certain time. season ma chai change hucha...kati huncha btw???
    later look, yo aile ko date 8-23 ta summer tira ko vayo so winter ko ajha badne vaayo...
    '''


    # 3. Flatten 2D rasters into coordinate columns for vectorized 5D query
    points = np.column_stack((
        sza.ravel(),
        wv.ravel(),
        o3.ravel(),
        aod.ravel(),
        dem.ravel()
    ))


    #pachi kaggle ma ni garna parla ra?? 30 ki 4 gb ta dincha vaneko cha huna ta 
    #tara feri tyo mathi ko points vanne ta store garcha tesle ni ram lela..
    #test gara first??
    n_pixels = points.shape[0]
    chunk_size = 6000000

    xa_flat = np.empty(n_pixels, dtype=np.float64)
    xb_flat = np.empty(n_pixels, dtype=np.float64)
    xc_flat = np.empty(n_pixels, dtype=np.float64)

    for start in range(0, n_pixels, chunk_size): #(start value inclusive, end value exclusvie)
        end = min(start + chunk_size, n_pixels)


        '''
        if our n_pixel is 6321 long [0 to 6320] and  chunk size is 2000
        what we get is start = 0, 2000, 4000, 6000 in different iterations
        agadi ko lagi ta problem vayena, end = 0 + chunksize, 2000 + chunksize..
        but last ko ma end 6000 + chunksize aaucha so 8000 which is out of our n_pixel limit
        so yo min rakheko tei edge case ko lagi matra ho, in which case n_pixel will
        be the end value
        '''
        #inc-inclusiv, exc-exclusive
        chunk = points[start:end] 
        #0(inc) to 2000(exc) then 2000(inc) to 4000(exc) ...6000(inc) to 6321(exc)
        #[note that array index is from 0 to number of elements - 1]
        xa_flat[start:end] = interp_xa(chunk)
        xb_flat[start:end] = interp_xb(chunk)
        xc_flat[start:end] = interp_xc(chunk)
        print(f"{end}/{n_pixels} done")



    # Reshape back to 2D image dimensions
    xa = xa_flat.reshape(dem.shape)
    xb = xb_flat.reshape(dem.shape)
    xc = xc_flat.reshape(dem.shape)
    
    
    ''' 
    Yeta naya file create huncha hai....just a reminder
    '''

    # 4. Apply 6S Surface Reflectance Inversion Equation

    y=xa*toa_rad-xb
    acr=y/(1+xc*y) 



    # 5. Export Output GeoTIFF
    profile.update(dtype=rasterio.float64, count = 1)
    with rasterio.open(OUTPUT_PATH, "w", **profile) as dst:
        dst.write(acr.astype(rasterio.float64), 1)
    ##btw yeta nodata 0 nai cha hai ...pachi my surface reflectance masked wala tif
    #create garne bela matra tyo masked pixels haru lai nan ma set garen 
    #this mentioned coz 0 nodata cha byt acr values can be zero so be careful....
    #didnt change this to none coz multiple later steps already relied 
    # on this nodata = 0 raster so just a word of warning here




#CREATE mult_factors and add_factors LIST BY PARSING FROM MTL FILE     
tree = ET.parse(r"D:\Backup\Downloads\Courses\Applied RS\Project-L1-L2-Github\2025-08-23-landsat-9\L1\LC09_L1TP_141041_20250823_20250823_02_T1_MTL.xml")
root = tree.getroot()
# print(root) #<Element 'LANDSAT_METADATA_FILE' at 0x000001BDD45958A0>
# print(type(root)) #<class 'xml.etree.ElementTree.Element'>

rescaling = root.find("LEVEL1_RADIOMETRIC_RESCALING")
# print(rescaling) #<Element 'LEVEL1_RADIOMETRIC_RESCALING' at 0x000001CF645F7150>
# print(type(rescaling)) #<class 'xml.etree.ElementTree.Element'>

mult_factors = []
add_factors = []

for i in range(1, 8): 
    mult = rescaling.find(f"RADIANCE_MULT_BAND_{i}")
    add = rescaling.find(f"RADIANCE_ADD_BAND_{i}")
    
    mult_factors.append(float(mult.text))
    add_factors.append(float(add.text)) #mult ra add is str so convert to float



#RUN ALL 7 BANDS
for i in range(1,8):
    LUT_PATH = rf"D:\Backup\Downloads\Courses\Applied RS\Project-L1-L2-Github\new lut create here date coz date wrong\look-up-tables-date-corrected\py6s_lut_B{i}_date_corrected.nc"
    MULT = mult_factors[i-1]
    ADD = add_factors[i-1]
    L1_BAND_PATH = rf"D:\Backup\Downloads\Courses\Applied RS\Project-L1-L2-Github\2025-08-23-landsat-9\L1\LC09_L1TP_141041_20250823_20250823_02_T1_B{i}.TIF"
    OUTPUT_PATH = rf'surface-reflectance-8-23-date-corrected-B{i}.tif'

    process_band(LUT_PATH, MULT, ADD, L1_BAND_PATH, OUTPUT_PATH)
    print(f"Band {i} processing completed")


