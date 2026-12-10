### Contents:
[1. LUT generation - Selection of input variables and intervals](#lut-generation-selection-of-input-variables-and-intervals)<br>
[2. Selection of "continental" aerosol model](#selection-of-continental-aerosol-model)<br>
[3. Solar and View Angle values](#solar-and-view-angle-values)<br>
[4. Wavelength range and the response function](#wavelength-range-and-the-response-function)<br>
[5. Selection of DEM](#selection-of-dem)<br>
[6. Undesirable zenith angle correction](#undesirable-zenith-angle-correction)<br>
[7. Masks](#masks)<br>
[8. Clipping at reflectance value -0.2](#clipping-at-reflectance-value--02)<br>




LUT generation-Selection of input variables and intervals
---

The choice of input variables and the intervals was based on the code shared by Sam Murphy.
https://github.com/samsammurphy/6S_emulator
<br>
The intervals on most of the variables are not uniform. A possible cause is the sensitivity of the algorithm’s output to different input ranges, with small intervals on sensitive ranges of inputs and bigger intervals on non-sensitive ranges. This isn’t confirmed or tested though.


Selection of "continental" aerosol model
---

The selection of the aerosol model and hence the creation of LUTs was initially based on information from the [HLS documentation site](https://hls.gsfc.nasa.gov/algorithms) where the use of continental model was mentioned however the foundational paper for the LaSRC mentions using a "Urban clean" model (Vermote et al., 2016). The LUTs that USGS shares in its [auxiliary data site](https://www.usgs.gov/landsat-missions/landsat-collection-2-atmospheric-auxiliary-data) also have file names with "URBANCLEAN".

While there is a predefined "Urban" model, no predefined "Urban clean" model is available in the 6SV (Vermote et al., 2006) and replicating it would require understanding the nuances of that aerosol model itself and setting up a user defined aerosol model. This is not done and the original "continental" model is retained although this contributes to the differences between the calculated SR and the official SR.


Solar and View Angle values
---

**View zenith angle:**<br>
Hard-coded to zero. Exactly what the LaSRC does (USGS, 2024). The actual variation in this value taken from the VZA raster is from 0 in the scene center deg to about 8.6 deg at the edge.

**View azimuth angle:**<br>
Irrelevant as the satellite is effectively directly looking down as the view zenith is set at zero.


**Solar azimuth angle:** <br>
This also becomes irrelevant due to 3 things.
Neglecting atmospheric effects, the first one is the lambertian assumption of the surface. For such surface any orientation of source and view vector doesn't change what radiance the sensor receives, which is true if $E_{source}$ is constant but here $E_{source}$ changes due to solar zenith so solar zenith angle does affect what we receive.
So, for a constant solar zenith, solar azimuth is irrelevant for such surface.
Now taking the atmosphere into account, the second reason is the horizontally uniform atmosphere assumption due to which there is no azimuth dependent attenuation due to non uniform atmosphere during downward transmission of solar radiation making the irradiance received azimuth independent assuming constant solar zenith.
The third reason is the constant view vector fixed at nadir.
In 6S user guide, the path radiance is given as a $\rho(\theta_s,\theta_v,\phi_s-\phi_v)$
For constant $\theta_s$ and $\theta_v$ the path radiance is dependent on the relative azimuth angle. So fixing the view vector at nadir makes the solar azimuth irrelevant.

**Solar zenith angle:**<br>
SZA raster is used however LaSRC uses the scene center value (USGS, 2024). In hindsight I should have used the scene center value to have a better similarity with LaSRC. The scene center value from the MTL file is (90 -62.87 = 27.13 deg) and most of the values are between 26 and 28 deg based on visual inspection of histogram of SZA raster from QGIS. Does this cause significant difference? Not explored for now.

**Also, note that:**<br>
Importing the Py6S module imports the geometry.py and the class variables associated with it where angles are set to zero.
Instantiation of SixS class at the beginning of code instantiates the User class and then immediately after that sets some non-zero values for the angle related variables for the created instance. So technically, Geometry.User() doesn't have to be written in the code that we write since it's instantiated already but keep in mind that some other default values, not zeros are set by default and calling Geometry.User() explicitly in the code instantiates a new object of User class with zero values for the angle related class variables.The main point is that it's best to explicitly define all the variables.

Wavelength range and the response function
---

Wavelength ranges and the spectral response function predefined in the Py6S code for the OLI sensor was used. 

There is differences albeit small in the exact spectral response function between the OLI sensor of landsat 8 and landsat 9 (Gross et al., 2022). Py6S uses the ones from Landsat 8 as mentioned on the release notes (1.5.0 (22nd April 2014)) on their official page . While using the exact SRF for landsat 9 would have been ideal for my project, this wasn't done due to lack of rigorous background knowledge regarding the subject. 


Selection of DEM
---

ETOPO 2022 (60 arc second) was chosen for the project primarily because of the download option in netCDF and ETOPO5 which is used by LaSRC wasn't considered due to it being distributed in other data formats. However, other sources seem to present which distributes this in netCDF format and in hindsight this should have been explored to have a better similarity with LaSRC.

Undesirable zenith angle correction
---

USGS(2024) mentions that SR retrieval is not run on scenes with a Solar Zenith Angle (SZA) of greater than 76 deg and that the degree of uncertainty in SR retrieval greatly increases, from being negligible to highly inaccurate, at solar zenith angle > 76 degrees.
This SZA restriction is carried out in my project too.
In the LUT parameters adopted from Sam Murphy the upper limit of SZA was 75 deg. During interpolation, values outside of this range are treated by the interpolation program as invalid.

Vermote et al.(2016) mentions this as a main limitation of the plane parallel assumption adopted in the 6SV model. 


Masks
---
To work with only valid surface pixels several masks were applied before analysis:<br>
1.Radiometric saturation mask<br>
2.High confidence cloud<br>
3.High confidence cirrus<br>
4.Dilated cloud<br>
5.L1 fill values<br>
6.L2 fill values<br>

These masks are far from perfect and results from visual inspection of these masks are documented [here](https://github.com/Sudin-88/Notebooks/blob/main/landsat-data-exploration/notes/visual-inspection-of-masks.md)

**Cloud shadow:**<br>
The pixels masked as cloud shadow are "bad" pixels. The direct irradiance isn't reached here and the reflectance is solely due to the diffuse skylight and the path radiance. But the surface reflectance value retrieved will be due to consideration of direct irradiance too. So, these pixels have to be masked if we are aiming to work with surface reflectance values of pixels. However, this isn't done here because the aim of the project is to just compare the official and calculated reflectance raster and quantify the agreement between them.

**Terrain occlusion:**<br>
Unmasked for the same reason as cloud shadow. If we needed accurate surface reflectance,
using this is unavoidable since the pixels flagged as terrain occluded contains
radiance from surfaces that blocked them not the radiance from the target surface.

**Fill values(Need some more work and thought here, not pursued further due to time constraints):**<br>
Note that number of fill values on L2 is greater than L1 (around 700000) for the bands 1-7.This is explained if  QA_PIXEL was used as mask (need confirmation) during L1 to L2 processing. And since the QA_PIXEL flags larger number of pixels as nodata compared to the corresponding DN=0 values in L1 raster for bands 1-7 (also around 700000) this carried on in the L2 raster.
The reason for the mismatch between QA_PIXEL and the nodata values in L1 is supposedly due to comparatively less (length in m look once) coverage hence more fill values of the TIRS sensor (band 10-11) to the OLI sensor (band 1-7) and QA_PIXEL capturing the fill values of band 10 -11.
This was asked in earthdata forum, more detail can be found in item 1 [here](https://github.com/Sudin-88/Notebooks/tree/main/landsat-data-exploration).

So,<br>
Fill values (DN = 0 before scaling) for the official L2 data are masked and, 
Fill values (DN = 0) for the official L1 data are masked too just to be extra careful although the L2 mask probably contains (not tested) all the nodata values from L1 mask along with values with surface reflectances less than -0.2 which is mapped to DN = 0(nodata) as stated in
[USGS Collection 2 Known Issues](https://www.usgs.gov/landsat-missions/landsat-collection-2-known-issues).


Clipping at reflectance value -0.2
---
In the official product, pixels with reflectance values below -0.2 are mapped to -0.2 which itself maps to value of 0 (nodata) when unscaled (raw L2 DN value). These nodata values are masked out in my implementation so this isn't a problem.
Such clipping of values is not done in this project because my values might be -0.23 while the official one is -0.15 and such clipping pollutes the comparison. 
[USGS Collection 2 Known Issues](https://www.usgs.gov/landsat-missions/landsat-collection-2-known-issues)





