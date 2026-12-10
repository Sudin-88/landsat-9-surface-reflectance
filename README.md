## Landsat 9 Surface Reflectance Retrieval
[Summary of the project](#summary-of-the-project)<br>[Results and Discussion](#results-and-discussion)<br>[Spatial Patterns in Band 2](#spatial-patterns-in-band-2) <br>[Project conception and scope changes](#project-conception-and-scope-changes)<br>[Differences in SR retrieval by LaSRC and my implementation](#differences-in-sr-retrieval-by-lasrc-and-my-implementation) <br>[Project details: Rationale behind choices and some thoughts](#project-details-rationale-behind-choices-and-some-thoughts) <br>[Limitations](#limitations)<br>[References](#references) <br><br>Relevant files: <br>[Theoretical derivation of atmospheric correction coefficients xa,xb,xc consistent with 6S](https://sudin-88.github.io/Notebooks/notes/atmospheric-correction-derivation-note.html)<br>[Visual inspection of water and snow mask](https://github.com/Sudin-88/Notebooks/blob/main/landsat-data-exploration/notes/visual-inspection-of-masks.md)<br>[project-files folder](https://github.com/Sudin-88/landsat-9-surface-reflectance/tree/main/project-files) ( Scripts, Jupyter Notebooks and LUT files in NetCDF format )



### Summary of the project:
This project implements atmospheric correction of Landsat 9 Level-1(L1) OLI images to derive Level-2(L2) Surface Reflectance (SR) images across the reflective bands 1-7. Look up tables (LUT) for interpolation of correction coefficients were generated from 6SV Radiative Transfer Model utilizing the python wrapper Py6S. For the atmospheric inputs CAMS global reanalysis (EAC4) was used and ETOPO 2022 for DEM.<br>Entire landsat scene for the date 2025-08-23, path 141, row 41 was used in the processing and later compared against the L2 values from the official source. Band 2 was examined at a greater detail in GIS and the results are documented.

<p align="center"><em>Click the diagram to view it at full resolution</em></p>
<a href="images/drawio.png" rel="noopener noreferrer">
  <img src="images/drawio.png" alt="Workflow">
</a>
<p align="center">Fig: Workflow Diagram</p>

<br>

---

### Results and Discussion

<div align="center">
  <a href="images/sr%20comparision%20only/B2_SR_histograms.png">
    <img src="images/sr%20comparision%20only/B2_SR_histograms.png" width="60%" alt="B2 SR Histograms" />
  </a>
  <a href="images/histogram%20only/B2_difference_histogram.png">
    <img src="images/histogram%20only/B2_difference_histogram.png" width="37%" alt="B2 Difference Histogram" />
  </a>
</div>

The calculated surface reflectance values are generally higher than the official values across all seven bands. This difference is most apparent in SR histogram for Bands 1 to 4, while Bands 5 to 7 show considerably closer agreement.

The spread of the differences generally decreases towards longer wavelengths indicating closer agreement between the calculated and official surface reflectance values. However there is a slight increase in spread for Bands 4 and 7 relative to their preceding bands.

Differences in values of AOT used as input might explain the observed patterns.<br><br>Detailed band wise charts , statistical metrics and discussion is given here:<br>[Results and Discussion file](notes/result-and-discussion.md)


---

### Spatial Patterns in Band 2

<p align="center">
  <a href="images/a-closer-look-at-b2/spatial-distribution-of-differences/Screenshot%20(2424).png">
    <img src="images/a-closer-look-at-b2/spatial-distribution-of-differences/Screenshot%20(2424).png" width="85%" />
  </a>
</p>

The calculated and official rasters are visually inspected in QGIS to find out the spatial patterns and the findings are documented in detail here:<br>[A closer look at Band 2](notes/github-version-a-closer-look-at-b2.md)


---

### Project conception and scope changes:
The initial aim of the project was to try to implement the surface reflectance generation routine used by Land Surface Reflectance Code (LaSRC) which is used to generate the official USGS SR product for Landsat 9 OLI-2 (USGS,2022), and see how close I could replicate it.

However, as the project proceeded and studying the technical documents, required geospatial python modules and data formats went well beyond the allocated time the project scope was toned down. 

Main scope changes are:<br>1.AOT retrieval is not attempted since it required further study.<br>2.Water vapor and Ozone data used by LaSRC is not used since it requires further processing and detailed study of how they process it.Differences in cloud cover over the same area at the respective VIIRS and Landsat acquisition times can result in gaps in the available VIIRS atmospheric data, requiring additional processing alongside temporal interpolation.
<br>For these reasons CAMS global reanalysis (EAC4) was used for the atmospheric inputs which has global coverage at uniform time intervals and is easily accessible.<br>3.Study of LUT used by the LaSRC isn't done and a different set of LUT for 7 bands were created and used.


---

### Differences in SR retrieval by LaSRC and my implementation:


|Parameter |My implementation|	LaSRC<br>(Surface Reflectance generation routine) |
| --- | --- | ---|
|Radiative transfer model |	6SV	| Internal Algorithm <br> [6SV (Vermote et al., 2016)] |
|Water vapor 	   |   CAMS global reanalysis (EAC4) |	MODIS CMG or VIIRS CMG<br>(depending on processing period) |
|DEM 	| ETOPO 2022 (60 arc second)	| ETOPO5 (5 min) |
|Ozone 	  |    CAMS global reanalysis (EAC4) |	MODIS CMG or VIIRS CMG<br>(depending on processing period) |
|AOT 	     | CAMS global reanalysis (EAC4)	| Internal Algorithm |
|Sun angle  |	SZA raster |	Scene center from input metadata |
|View zenith angle |	Hard-coded to “0”	| Hard-coded to “0” |
|Undesirable zenith angle correction |	SR not processed when solar zenith angle > 75 degrees |	SR not processed when solar zenith angle > 76 degrees |

*Table adopted from Landsat 8-9 Collection 2 (C2) Level 2 Science Product (L2SP) Guide (LSDS-1619 Version 6.0)*<br>*Note: The QA band information in this table in the reference document is inconsistent with the subsequent QA documentation and is incorrect*

---


### Project details: Rationale behind choices and some thoughts

File: [Project details: Rationale behind choices ,some thoughts and limitations](notes/project-details-rationale-behind-choices.md)
<br>
#### Contents:
[1. LUT generation - Selection of input variables and intervals](notes/project-details-rationale-behind-choices.md#lut-generation-selection-of-input-variables-and-intervals)<br>
[2. Selection of "continental" aerosol model](notes/project-details-rationale-behind-choices.md#selection-of-continental-aerosol-model)<br>
[3. Solar and View Angle values](notes/project-details-rationale-behind-choices.md#solar-and-view-angle-values)<br>
[4. Wavelength range and the response function](notes/project-details-rationale-behind-choices.md#wavelength-range-and-the-response-function)<br>
[5. Selection of DEM](notes/project-details-rationale-behind-choices.md#selection-of-dem)<br>
[6. Undesirable zenith angle correction](notes/project-details-rationale-behind-choices.md#undesirable-zenith-angle-correction)<br>
[7. Masks](notes/project-details-rationale-behind-choices.md#masks)<br>
[8. Clipping at reflectance value -0.2](notes/project-details-rationale-behind-choices.md#clipping-at-reflectance-value--02)<br>

---

### Limitations:

**Use of CAMS(EAC4) dataset:**<br>While using this dataset made the project a lot simpler, workflow used in this project can't be used for near real time product generation. The CAMS(EAC4) dataset which is a reanalysis dataset is updated only twice a year with 4-6 month delay. So, we can't get the values for inputs fast enough for near real time product.<br>Note that the LEDAPS algorithm used by earlier landsat series (4-7) used reanalysis (NCEP/NCAR Reanalysis 1) as inputs too (USGS, 2023 or [Atmospheric Auxiliary Inputs](https://www.usgs.gov/landsat-missions/landsat-collection-2-atmospheric-auxiliary-data#SRNCEPNCAR)) . However, that specific one had very small latency (2-3 days) compared to the CAMS one.

**Comparision on a single scene:**<br>Since SR is only calculated for a single scene, only outputs due to specific ranges and specific combinations of the input parameters are actually being compared. Multiple scenes throughout multiple seasons might have other patterns different from what is observed here.


---


### References:
Gross, G., Helder, D., Begeman, C., Leigh, L., Kaewmanee, M., & Shah, R. (2022). Initial Cross-Calibration of Landsat 8 and Landsat 9 Using the Simultaneous Underfly Event. Remote Sensing, 14(10), 2418. https://doi.org/10.3390/rs14102418

U.S. Geological Survey. (2022). Landsat 9 data users handbook (LSDS-2082, Version 1.0). U.S. Geological Survey. https://www.usgs.gov/media/files/landsat-9-data-users-handbook

U.S. Geological Survey. (2023, October). Landsat atmospheric auxiliary data: Data format control book (DFCB) (Version 6.0, LSDS-1329). https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/s3fs-public/media/files/LSDS-1329_Landsat-Atmospheric-Auxiliary_DFCB_v6.pdf

U.S. Geological Survey. (2024).Landsat 8-9 Collection 2 (C2) Level 2 Science Product (L2SP) Guide (Version 6.0; LSDS-1619). https://www.usgs.gov/media/files/landsat-8-9-collection-2-level-2-science-product-guide

Vermote, E., Justice, C., Claverie, M., & Franch, B. (2016). Preliminary analysis of the performance of the Landsat 8/OLI land surface reflectance product. Remote Sensing of Environment, 185, 46–56. https://doi.org/10.1016/j.rse.2016.04.008

Vermote, E., Roger, J. C., Tanré, D., Deuzé, J. L., Herman, M., Morcrette, J. J., & Kotchenova, S. Y. (2006). Second simulation of a satellite signal in the solar spectrum—Vector (6SV): 6S user guide, version 3. https://salsa.umd.edu/files/6S/6S_Manual_Part_1.pdf

---

### Relevant files:
[Theoretical derivation of atmospheric correction coefficients xa,xb,xc consistent with 6S](https://sudin-88.github.io/Notebooks/notes/atmospheric-correction-derivation-note.html)<br>[Visual inspection of water and snow mask](https://github.com/Sudin-88/Notebooks/blob/main/landsat-data-exploration/notes/visual-inspection-of-masks.md)<br>[project-files folder](https://github.com/Sudin-88/landsat-9-surface-reflectance/tree/main/project-files) ( Scripts, Jupyter Notebooks and LUT files in NetCDF format )




