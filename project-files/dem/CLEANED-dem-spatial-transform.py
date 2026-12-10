
from rasterio.warp import reproject, Resampling

landsat_path = "D:\Backup\Downloads\Courses\Applied RS\Comparision of 6s and DOB with\Bulk download\LC09_L1TP_141041_20260810_20260810_02_T1_B1.TIF"
etopo_nc_path = "D:\Backup\Downloads\Courses\Applied RS\Project-L1-L2-Github\DEM\ETOPO_2022_v1_60s_N90W180_surface.nc"
output_dem_path = "etopo-matched-with-landsat-spatial.tif"

# 1. Open Landsat scene to extract target dimensions, transform, and CRS
with rasterio.open(landsat_path) as landsat_src:
    dst_crs = landsat_src.crs
    dst_transform = landsat_src.transform
    
    # Prepare output profile matching Landsat grid settings
    profile = landsat_src.profile.copy()
    profile.update(
        count=1,
        dtype="float32",
        nodata=-9999
    )

# 2. Reproject and crop ETOPO directly to match Landsat target parameters
with rasterio.open(etopo_nc_path) as src:

    with rasterio.open(output_dem_path, "w", **profile) as dst:
        reproject(
            source=rasterio.band(src, 1),
            destination=rasterio.band(dst, 1),
            src_transform=src.transform,
            src_crs=src.crs,
            dst_transform=dst_transform,
            dst_crs=dst_crs,
            resampling=Resampling.bilinear  
        )

print(f"Matched DEM saved at {output_dem_path}")