### Results:
The calculated surface reflectance (SR) values are in majority higher than the official ones as seen on the difference histogram. This overestimation is quite apparent in the SR histogram for the first four bands since the reduction of the peak and it's shift to the right is easily observable. For the last 3 bands the SR histogram looks identical. The difference (official - calculated) histogram reveals the differences.

The spread of the difference histogram can be seen decreasing as we move towards higher bands associated with higher wavelengths and the differences tends to concentrate around 0 which implies that the calculated reflectance values match more closely with the official ones as we move towards higher bands. 


### Discussion: 
Vermote et al., (2016) states that the visible part and NIR part of the spectrum is quite strongly impacted by aerosol and the fact that Band 1 to 5 (Visible - NIR) shows considerable differences between official and calculated values while Band 6 and 7 are considerably similar might suggest that the AOT values and the aerosol model (continental) that I used are quite different to the ones LaSRC uses.

Additionally, the fact that the majority of pixels are overestimated compared to the official values might indicate that CAMS AOT might be lower than the one LaSRC used and this might be the reason why in most locations there was less removal of atmospheric effects compared to the official resulting in higher surface reflectance values.


band|mean_diff|$\sigma$|MAE|RMSE
| :--- | :--- | :--- | :--- | :--- |
|1|-0.0575|0.0377|0.0581|0.0688|
|2|-0.0435|0.0335|0.0441|0.0549|
|3|-0.0221|0.0172|0.0224|0.0280|
|4|-0.0227|0.0184|0.0229|0.0292|
|5|-0.0076|0.0062|0.0084|0.0098|
|6|-0.0013|0.0025|0.0023|0.0029|
|7|-0.0048|0.0054|0.0054|0.0072|

All the metrics goes on decreasing for higher bands with an increase in band 4 and band 7. Since the RMSE values are not that far off from the MAE values it suggests that outliers are rare which is also supported by the height of tails on the difference histogram.



<p align="center"><em>Click any diagram to view it at full resolution</em></p>

<table>
  <tr>
    <td width="560">
      <a href="../images/sr%20comparision%20only/B1_SR_histograms.png"><img src="../images/sr%20comparision%20only/B1_SR_histograms.png" width="540" alt="B1 SR"></a>
    </td>
    <td width="340">
      <a href="../images/histogram%20only/B1_difference_histogram.png"><img src="../images/histogram%20only/B1_difference_histogram.png" width="320" alt="B1 Difference"></a>
    </td>
  </tr>
  <tr>
    <td width="560">
      <a href="../images/sr%20comparision%20only/B2_SR_histograms.png"><img src="../images/sr%20comparision%20only/B2_SR_histograms.png" width="540" alt="B2 SR"></a>
    </td>
    <td width="340">
      <a href="../images/histogram%20only/B2_difference_histogram.png"><img src="../images/histogram%20only/B2_difference_histogram.png" width="320" alt="B2 Difference"></a>
    </td>
  </tr>
  <tr>
    <td width="560">
      <a href="../images/sr%20comparision%20only/B3_SR_histograms.png"><img src="../images/sr%20comparision%20only/B3_SR_histograms.png" width="540" alt="B3 SR"></a>
    </td>
    <td width="340">
      <a href="../images/histogram%20only/B3_difference_histogram.png"><img src="../images/histogram%20only/B3_difference_histogram.png" width="320" alt="B3 Difference"></a>
    </td>
  </tr>
  <tr>
    <td width="560">
      <a href="../images/sr%20comparision%20only/B4_SR_histograms.png"><img src="../images/sr%20comparision%20only/B4_SR_histograms.png" width="540" alt="B4 SR"></a>
    </td>
    <td width="340">
      <a href="../images/histogram%20only/B4_difference_histogram.png"><img src="../images/histogram%20only/B4_difference_histogram.png" width="320" alt="B4 Difference"></a>
    </td>
  </tr>
  <tr>
    <td width="560">
      <a href="../images/sr%20comparision%20only/B5_SR_histograms.png"><img src="../images/sr%20comparision%20only/B5_SR_histograms.png" width="540" alt="B5 SR"></a>
    </td>
    <td width="340">
      <a href="../images/histogram%20only/B5_difference_histogram.png"><img src="../images/histogram%20only/B5_difference_histogram.png" width="320" alt="B5 Difference"></a>
    </td>
  </tr>
  <tr>
    <td width="560">
      <a href="../images/sr%20comparision%20only/B6_SR_histograms.png"><img src="../images/sr%20comparision%20only/B6_SR_histograms.png" width="540" alt="B6 SR"></a>
    </td>
    <td width="340">
      <a href="../images/histogram%20only/B6_difference_histogram.png"><img src="../images/histogram%20only/B6_difference_histogram.png" width="320" alt="B6 Difference"></a>
    </td>
  </tr>
  <tr>
    <td width="560">
      <a href="../images/sr%20comparision%20only/B7_SR_histograms.png"><img src="../images/sr%20comparision%20only/B7_SR_histograms.png" width="540" alt="B7 SR"></a>
    </td>
    <td width="340">
      <a href="../images/histogram%20only/B7_difference_histogram.png"><img src="../images/histogram%20only/B7_difference_histogram.png" width="320" alt="B7 Difference"></a>
    </td>
  </tr>
</table>

<table style="width: 100%; table-layout: fixed; border-collapse: collapse; border: none; margin: 0;">
  <tr style="border: none;">
    <td style="width: 25%; padding: 5px; border: none;">
      <a href="../images/scatter%20only/B1_scatter.png"><img src="../images/scatter%20only/B1_scatter.png" style="width: 100%; height: auto; display: block;" alt="B1 scatter"></a>
    </td>
    <td style="width: 25%; padding: 5px; border: none;">
      <a href="../images/scatter%20only/B2_scatter.png"><img src="../images/scatter%20only/B2_scatter.png" style="width: 100%; height: auto; display: block;" alt="B2 scatter"></a>
    </td>
    <td style="width: 25%; padding: 5px; border: none;">
      <a href="../images/scatter%20only/B3_scatter.png"><img src="../images/scatter%20only/B3_scatter.png" style="width: 100%; height: auto; display: block;" alt="B3 scatter"></a>
    </td>
    <td style="width: 25%; padding: 5px; border: none;">
      <a href="../images/scatter%20only/B4_scatter.png"><img src="../images/scatter%20only/B4_scatter.png" style="width: 100%; height: auto; display: block;" alt="B4 scatter"></a>
    </td>
  </tr>
  <tr style="border: none;">
    <td style="width: 25%; padding: 5px; border: none;">
      <a href="../images/scatter%20only/B5_scatter.png"><img src="../images/scatter%20only/B5_scatter.png" style="width: 100%; height: auto; display: block;" alt="B5 scatter"></a>
    </td>
    <td style="width: 25%; padding: 5px; border: none;">
      <a href="../images/scatter%20only/B6_scatter.png"><img src="../images/scatter%20only/B6_scatter.png" style="width: 100%; height: auto; display: block;" alt="B6 scatter"></a>
    </td>
    <td style="width: 25%; padding: 5px; border: none;">
      <a href="../images/scatter%20only/B7_scatter.png"><img src="../images/scatter%20only/B7_scatter.png" style="width: 100%; height: auto; display: block;" alt="B7 scatter"></a>
    </td>
    <td style="width: 25%; border: none;"></td>
  </tr>
</table>