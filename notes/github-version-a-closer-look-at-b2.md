
<p align="center"><em>Click any image to view it at full resolution</em></p>

<p align="left">
  <a href="../images/scatter%20only/B2_scatter.png">
    <img src="../images/scatter%20only/B2_scatter.png" width="30%" style="margin-right: 1px;" />
  </a>
  <a href="../images/sr%20comparision%20only/B2_SR_histograms.png">
    <img src="../images/sr%20comparision%20only/B2_SR_histograms.png" width="43%" style="margin-right: 1px;" />
  </a>
  <a href="../images/histogram%20only/B2_difference_histogram.png">
    <img src="../images/histogram%20only/B2_difference_histogram.png" width="25%" />
  </a>
</p>




The scatter plot shows a clear pattern of overestimation of calculated values compared to the official ones  in the lower reflective ranges and a pattern of underestimation of calculated values compared to the official ones in the higher reflective ranges.
The SR histograms shows that most of the pixels are in the lower reflective ranges and thus the frequency of overestimated values are quite high as seen on the difference histogram.

The rasters are visually analyzed to find out the spatial patterns and the findings are documented in the following sections:
1. [Distribution of surface reflectance values in the masked official raster](#distribution-of-surface-reflectance-values-in-the-masked-official-raster)<br>
2. [Spatial Distribution of differences (masked official - masked calculated)](#spatial-distribution-of-differences-masked-official---masked-calculated)<br>

<br>
Note that:<br>
The visible cutoff at -0.2 seen on the official SR values in the scatter plot is due to the masking applied that removes the pixels from the official SR raster with unscaled reflectance values equal to 0. Values whose SR has been calculated as below -0.2 are mapped to -0.2 which itself maps to value of 0 in the unscaled official raster are masked out along with other nodata values represented by 0. 

[USGS Collection 2 Known Issues](https://www.usgs.gov/landsat-missions/landsat-collection-2-known-issues)

---

### Distribution of surface reflectance values in the masked official raster

The majority of the values are quite low (0-0.1) as expected from a majority vegetated landcover. However there is a significant number of pockets of high reflectance values in a sea of low reflectance values. 
These pockets are the result of unmasked clouds. The reflectance values of pixels constituting cloud center  are quite high (0.8-0.5) and then gradually falls off to values in the range (0.2 to 0.1) as the distance from the center increases. Adjacent to these, small clusters of low negative reflectance (0 to -0.1) are present.
The pattern of gradually decreasing values might be due to cloud thinning on the edges. However these clusters of low negative reflectance values are quite surprising.

Snow pixels mostly had reflectance values in the range of 0.8 to 1.5 with values occurring occasionally in the range of 0.8 to 0.5 and even less frequently in the range of 0.5 to 0.3.


Note that:<br>
Bit 3 of QA_PIXEL which flags only high confidence clouds along with dilated clouds (bit 1) and cirrus (bit 2)  was used as cloud mask.A less stringent masking condition (using bits 8 and 9) could potentially prevent this failure to mask sufficiently.

<p align="center"><em>Click any image to view it at full resolution</em></p>

<p align="center">
  <a href="../images/a-closer-look-at-b2/distribution-of-sr-values/Screenshot%20(2378).png">
    <img src="../images/a-closer-look-at-b2/distribution-of-sr-values/Screenshot%20(2378).png" width="60%" />
  </a>
  <a href="../images/a-closer-look-at-b2/distribution-of-sr-values/Screenshot%20(2384).png">
    <img src="../images/a-closer-look-at-b2/distribution-of-sr-values/Screenshot%20(2384).png" width="38%" />
  </a>
</p>

<p align="center">
  <a href="../images/a-closer-look-at-b2/distribution-of-sr-values/Screenshot%20(2388).png">
    <img src="../images/a-closer-look-at-b2/distribution-of-sr-values/Screenshot%20(2388).png" width="43%" />
  </a>
  <a href="../images/a-closer-look-at-b2/distribution-of-sr-values/Screenshot%20(2389).png">
    <img src="../images/a-closer-look-at-b2/distribution-of-sr-values/Screenshot%20(2389).png" width="43%" />
  </a>
</p>



---

### Spatial Distribution of differences (masked official - masked calculated)
The majority of surface pixels are overestimated in the range 0 to -0.05 (pink) throughout the scene consistent with the difference histogram. There are a  significant number of clusters of pixels underestimated in the range 0 to 0.05 (green) scattered throughout a sea of overestimated ones. A basic visual examination of the land cover revealed no apparent land cover explanation for the randomly scattered clusters.

<p align="center">
  <a href="../images/a-closer-look-at-b2/spatial-distribution-of-differences/Screenshot%20(2425).png">
    <img src="../images/a-closer-look-at-b2/spatial-distribution-of-differences/Screenshot%20(2425).png" width="40%" />
  </a>
</p>

The extreme negative difference values (-0.2 to -0.1)(orange) are mostly found enclosed by differences in the range (-0.1 to -0.05)(yellow) along the cloud edges. Reflectance values for the cloud pixels not covered by the cloud mask had quite low difference between the calculated and official SR values.The inner high reflectance part of the cloud (0.8 to 0.5) mostly got underestimated compared to the official product in the range 0 to 0.05 while the outer  parts of cloud having reflectance 0.5 to 0.1 got overestimated compared to official in the range 0 to -0.05.

<p align="center"><em>Click any image to view it at full resolution</em></p>


<p align="left">
  <a href="../images/a-closer-look-at-b2/spatial-distribution-of-differences/Screenshot%20(2422).png">
    <img src="../images/a-closer-look-at-b2/spatial-distribution-of-differences/Screenshot%20(2422).png" width="49%" />
  </a>
</p>


<p align="center">
  <a href="../images/a-closer-look-at-b2/spatial-distribution-of-differences/Screenshot%20(2423).png">
    <img src="../images/a-closer-look-at-b2/spatial-distribution-of-differences/Screenshot%20(2423).png" width="49%" />
  </a>
  <a href="../images/a-closer-look-at-b2/spatial-distribution-of-differences/Screenshot%20(2424).png">
    <img src="../images/a-closer-look-at-b2/spatial-distribution-of-differences/Screenshot%20(2424).png" width="49%" />
  </a>
</p>

The extreme positive difference value (0.1 to 0.2) is mostly associated with the snow pixels with reflectance (0.8 to 1) while the difference value of (0.05 to 0.1) is associated with reflectance of 1 to 1.5. There is however considerable variability in the difference values among the rest of the pixels not showing this pattern.




