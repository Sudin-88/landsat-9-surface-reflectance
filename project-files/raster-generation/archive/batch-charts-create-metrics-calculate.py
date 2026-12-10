
import numpy as np
import rasterio
import matplotlib.pyplot as plt
import os

output_root = r"D:\Backup\Downloads\Courses\Applied RS\Project-L1-L2-Github\new lut create here date coz date wrong\batch-charts-create"


with rasterio.open(r'D:\Backup\Downloads\Courses\Applied RS\Project-L1-L2-Github\2025-08-23-landsat-9\L1\LC09_L1TP_141041_20250823_20250823_02_T1_QA_PIXEL.TIF') as src:
  qa_pixel = src.read(1)

with rasterio.open(r'D:\Backup\Downloads\Courses\Applied RS\Project-L1-L2-Github\2025-08-23-landsat-9\L1\LC09_L1TP_141041_20250823_20250823_02_T1_QA_RADSAT.TIF') as src:
  qa_radsat = src.read(1)


def process_band(band, qa_pixel, qa_radsat):

    output_dir = os.path.join(output_root, f"b{band}")
    os.makedirs(output_dir, exist_ok=True)

    with rasterio.open(rf"D:\Backup\Downloads\Courses\Applied RS\Project-L1-L2-Github\2025-08-23-landsat-9\L2\LC09_L2SP_141041_20250823_20250824_02_T1_SR_B{band}.TIF") as src:
        official_raw = src.read(1)
        official_sr = official_raw * 0.0000275 - 0.2
        profile = src.profile.copy()

    with rasterio.open(rf"D:\Backup\Downloads\Courses\Applied RS\Project-L1-L2-Github\new lut create here date coz date wrong\batch-surface-reflectance-create-date-corrected\surface-reflectance-8-23-date-corrected-B{band}.tif") as src:
        my_sr = src.read(1)


    diff = official_sr - my_sr



    #masking stuff

    with rasterio.open(rf"D:\Backup\Downloads\Courses\Applied RS\Project-L1-L2-Github\2025-08-23-landsat-9\L1\LC09_L1TP_141041_20250823_20250823_02_T1_B{band}.TIF") as src:
        dn_array_for_nodata = src.read(1)

    bits8_9_cloud_confidence = (qa_pixel >> 8) & 0b11 #extracts 01,11,10,00 from the 8 & 9
    high_confidence_cloud_mask = bits8_9_cloud_confidence == 3

    bit_1_qa_pixel_dilated_cloud = (qa_pixel >> 1) & 0b1
    dilated_mask = bit_1_qa_pixel_dilated_cloud == 1

    bits14_15_cirrus_confidence = (qa_pixel >> 14) & 0b11 #extracts 01,11,10,00 from the 8 & 9
    high_confidence_cirrus_mask = bits14_15_cirrus_confidence == 3


    bit_1_radsat_band_x = (qa_radsat >> (band-1)) & 0b1
    saturated_mask = bit_1_radsat_band_x == 1

    is_l1_nodata = dn_array_for_nodata == 0
    is_l2_nodata = official_raw == 0
    #no .of nodata on l1 and l2 farak so dubailai mask out gareko...
    #l1 ko vanda badi cha l2 ma tyo matra mask gare ni huntyo ig but
    #just to be extra careful mask handeko
    #probably l1 ko cover garcha l2 ma with some extra nodatas
    #l1 ko nodata incase not in l2 vaye tyo process huncha in our code so teslai hatako
    #yo mathi ko code le


    #true values we have to remove
    mask = high_confidence_cloud_mask | saturated_mask | is_l1_nodata | is_l2_nodata | dilated_mask | high_confidence_cirrus_mask



    # result = np.where(mask, values, replace by)
    #documentation by hovering
    # np.where(condition,x,y) condition:bool ,when true yield x else yield y
    valid_surface_pixels = np.where(mask,np.nan,my_sr)


    '''
    # result = np.where(mask, values, replace by)
    #documentation by hovering
    # np.where(condition,x,y) condition:bool ,when true yield x else yield y
    valid_surface_pixels = np.where(mask,np.nan,my_sr)
    '''


    valid_pixels_diff = np.where(mask,np.nan,diff)


    out_path_diff = os.path.join(output_dir,f"date-corrected-diff-official-minus-my-2025-8-23_B{band}.tif")

    profile.update(
        dtype=rasterio.float64,
        count=1,
        nodata= np.nan
    )

    with rasterio.open(out_path_diff, "w", **profile) as dst:
        dst.write(valid_pixels_diff,1)



    valid_pixels_diff_no_nan_1d = valid_pixels_diff[~np.isnan(valid_pixels_diff)]


    max_diff = valid_pixels_diff_no_nan_1d.max()
    min_diff = valid_pixels_diff_no_nan_1d.min()

    print(f'max_diff = {max_diff} min_diff = {min_diff}')



    abs_max_diff = (np.abs(valid_pixels_diff_no_nan_1d)).max()
    abs_min_diff = (np.abs(valid_pixels_diff_no_nan_1d)).min()


    print(f'abs_max_diff = {abs_max_diff} abs_min_diff = {abs_min_diff}')



    # Filter out the nan nodata values
    valid_pixels_diff_no_nan_1d = valid_pixels_diff[~np.isnan(valid_pixels_diff)]

    # Set up the figure size
    plt.figure(figsize=(8, 5))

    # Create the histogram
    # plt.hist(valid_pixels_diff_no_nan_1d, bins=100, color='skyblue', edgecolor='black', alpha=0.8)
    #x axis ko scale same across bands rakhna lai yo gareko (global min and max ho yo)
    hist_min = -0.32
    hist_max =  0.11
    plt.hist(valid_pixels_diff_no_nan_1d, bins=100, range=(hist_min, hist_max),color='skyblue', edgecolor='black', alpha=0.8)

    # Add titles and labels
    plt.title('Histogram of Valid Pixel Differences', fontsize=12, fontweight='bold')
    plt.xlabel('official - calculated', fontsize=10)
    plt.ylabel('Frequency', fontsize=10)

    # Optional: Add a grid for easier reading
    plt.grid(True, linestyle='--', alpha=0.5)

    # save the plot
    plt.savefig(os.path.join(output_dir, f"B{band}_difference_histogram.png"),dpi=300, bbox_inches="tight")
    plt.close() #memory free garcha...else plt.show() nagarera plt.save matra gareni tyo figure memory mai huncha
    

    # 2. Define your list of boundary values (bins)
    thresholds = np.round(np.arange(-0.3, 0.35, 0.05), 2)

    '''
    array([-0.3 , -0.25, -0.2 , -0.15, -0.1 , -0.05, -0.  ,  0.05,  0.1 ,
            0.15,  0.2 ,  0.25,  0.3 ])
    '''

    # 3. Use numpy histogram to count pixels in each interval
    counts,edges = np.histogram(valid_pixels_diff_no_nan_1d, bins=thresholds)


    '''
    (array([    279,   11516,   99152,  353594, 1856210, 7641867,  831636,
            8874,   17372,    5590,       0,       0]),
    array([-0.3 , -0.25, -0.2 , -0.15, -0.1 , -0.05, -0.  ,  0.05,  0.1 ,
            0.15,  0.2 ,  0.25,  0.3 ]))
    '''

    # 4. Convert counts to percentages
    percentages = (counts / valid_pixels_diff_no_nan_1d.size) * 100

    # 5. Print the results for each range
    for i in range(len(thresholds) - 1):
        lower = thresholds[i]
        upper = thresholds[i+1]
        pct = percentages[i]
        print(f"{lower} to {upper}: {pct:.2f}%")


    '''  
    check garina hai yo plotting code btw...
    '''


    bin_labels = [f"{thresholds[i]} to {thresholds[i+1]}" for i in range(len(thresholds) - 1)]

    fig, ax = plt.subplots(figsize=(12, 6))
    bars = ax.bar(bin_labels, percentages, color='steelblue', edgecolor='black')

    # add percentage + count labels on top of each bar
    for bar, pct, cnt in zip(bars, percentages, counts):
        height = bar.get_height()
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            height,
            f"{pct:.2f}%\n({cnt})",
            ha='center', va='bottom', fontsize=9
        )

    ax.set_xlabel("Difference range")
    ax.set_ylabel("Percentage (%)")
    ax.set_title("Distribution of differences")
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()

    plt.savefig(os.path.join(output_dir, f"B{band}_distribution_of_differences.png"),dpi=300, bbox_inches="tight")
    plt.close()


    official_sr_masked_1d = official_sr[~mask]
    my_sr_masked_1d = my_sr[~mask]



    # 1. Clean data using your mask
    y = official_sr_masked_1d = official_sr[~mask]
    x = my_sr_masked_1d = my_sr[~mask]

    total_points = len(x)

    # 2. Calculate pixel counts for each region
    # x = My SR, y = Official SR
    count_both_neg = np.sum((x < 0) & (y < 0))
    count_both_gt1 = np.sum((x > 1) & (y > 1))
    count_both_valid = np.sum((x >= 0) & (x <= 1) & (y >= 0) & (y <= 1))

    # Corrected variable assignments mapped to correct axes
    count_my_neg_off_valid = np.sum((x < 0) & (y >= 0) & (y <= 1))  # My < 0, Official Valid (Left wing)
    count_off_neg_my_valid = np.sum((y < 0) & (x >= 0) & (x <= 1))  # Official < 0, My Valid (Bottom wing)
    count_my_gt1_off_valid = np.sum((x > 1) & (y >= 0) & (y <= 1))  # My > 1, Official Valid (Right wing)
    count_off_gt1_my_valid = np.sum((y > 1) & (x >= 0) & (x <= 1))  # Official > 1, My Valid (Top wing)

    # Helper function to format count and percentage together
    def fmt(count):
        pct = (count / total_points) * 100
        return f"{count:,}\n({pct:.1f}%)"

    # 3. Create the scatter plot with total points in the legend
    plt.figure(figsize=(7, 7))
    plt.scatter(x, y, alpha=0.4, s=10, color='blue', label=f'Pixels (n={total_points:,})')

    # 4. Draw the 1:1 diagonal line (y = x)
    min_val = min(x.min(), y.min())
    max_val = max(x.max(), y.max())
    plt.plot([min_val, max_val], [min_val, max_val], color='red', linestyle='--', linewidth=1.5, label='1:1 Line')
    ''' 
    plt.plot([x coordinates],[y coordinates]) --> plt.plot([x1,x2],[y1,y2]]) ..documentation ta herina just chatted..
    '''

    # 5. Draw 0 and 1 boundary lines
    plt.axvline(x=0, color='black', linestyle='--', linewidth=1.2, alpha=0.8)
    plt.axvline(x=1, color='black', linestyle='--', linewidth=1.2, alpha=0.8)
    plt.axhline(y=0, color='black', linestyle='--', linewidth=1.2, alpha=0.8)
    plt.axhline(y=1, color='black', linestyle='--', linewidth=1.2, alpha=0.8)

    # 6. Define custom styling for text boxes
    bbox_default = dict(boxstyle='round,pad=0.3', facecolor='white', alpha=0.85, edgecolor='gray', linewidth=0.8)
    bbox_green = dict(boxstyle='round,pad=0.3', facecolor='#d4edda', alpha=0.9, edgecolor='#28a745', linewidth=1.2)
    bbox_red = dict(boxstyle='round,pad=0.3', facecolor='#f8d7da', alpha=0.9, edgecolor='#dc3545', linewidth=1.2)

    font_default = dict(fontsize=8, ha='center', va='center', bbox=bbox_default)
    font_green = dict(fontsize=8, ha='center', va='center', bbox=bbox_green)
    font_red = dict(fontsize=8, ha='center', va='center', bbox=bbox_red)

    '''  
    sarra ta here makes sense tara full verify chai garina this block 7...coz the final figure makes sense..and is verified
    '''
    # 7. Annotate regions directly in their spatial positions
    # Center: Both Valid
    plt.text(0.5, 0.5, f"Both Valid\n{fmt(count_both_valid)}", **font_default)

    # Corners: Both out of range
    if min_val < 0:
        plt.text(min_val / 2, min_val / 2, f"Both < 0\n{fmt(count_both_neg)}", **font_default)

    if max_val > 1:
        plt.text(1 + (max_val - 1) / 2, 1 + (max_val - 1) / 2, f"Both > 1\n{fmt(count_both_gt1)}", **font_default)

    # Left wing (X < 0, Y valid): My < 0, Official Valid -> RED (since your estimate is negative)
    if min_val < 0:
        plt.text(min_val / 2, 0.5, f"My < 0\nOff Valid\n{fmt(count_my_neg_off_valid)}", **font_red)

    # Bottom wing (X valid, Y < 0): Official < 0, My Valid -> GREEN (since official is negative)
    if min_val < 0:
        plt.text(0.5, min_val / 2, f"Off < 0\nMy Valid\n{fmt(count_off_neg_my_valid)}", **font_green)

    # Right wing (X > 1, Y valid): My > 1, Official Valid -> RED
    if max_val > 1:
        plt.text(1 + (max_val - 1) / 2, 0.5, f"My > 1\nOff Valid\n{fmt(count_my_gt1_off_valid)}", **font_red)

    # Top wing (X valid, Y > 1): Official > 1, My Valid -> GREEN
    if max_val > 1:
        plt.text(0.5, 1 + (max_val - 1) / 2, f"Off > 1\nMy Valid\n{fmt(count_off_gt1_my_valid)}", **font_green)

    # 8. Formatting labels, layout, and placing the legend outside at the bottom
    plt.ylabel('Official SR')
    plt.xlabel('My SR (Estimated)')
    plt.title('Scatter Plot')

    # Move the legend outside at the bottom center (ncol=2 places items side-by-side)
    plt.legend(loc='upper center', bbox_to_anchor=(0.5, -0.15), fontsize=9, ncol=2)

    plt.grid(True, linestyle=':', alpha=0.6)

    plt.axis('equal')
    plt.xlim(min_val, max_val)
    plt.ylim(min_val, max_val)

    # Adjust layout to make room at the bottom for the legend
    plt.subplots_adjust(bottom=0.18) 

    plt.savefig(os.path.join(output_dir, f"B{band}_scatter.png"),dpi=300, bbox_inches="tight")
    plt.close()


    # 1. Clean data using your mask
    official_sr_masked_1d = official_sr[~mask]
    my_sr_masked_1d = my_sr[~mask]

    # 2. Determine common min/max so both plots share the exact same X-axis scale
    min_val = min(official_sr_masked_1d.min(), my_sr_masked_1d.min())
    max_val = max(official_sr_masked_1d.max(), my_sr_masked_1d.max())
    bins = np.linspace(min_val, max_val, 60)

    # 3. Create side-by-side subplots (sharing Y-axis for easy comparison)
    fig, axes = plt.subplots(1, 2, figsize=(12, 5), sharey=True)

    # Left: Official SR Histogram
    axes[0].hist(official_sr_masked_1d, bins=bins, color='dodgerblue', edgecolor='black', alpha=0.7)
    axes[0].set_title('Official SR Distribution')
    axes[0].set_xlabel('Surface Reflectance Value')
    axes[0].set_ylabel('Pixel Count')
    axes[0].grid(True, linestyle=':', alpha=0.6)
    axes[0].set_xlim(min_val, max_val)

    # Right: My SR Histogram
    axes[1].hist(my_sr_masked_1d, bins=bins, color='darkorange', edgecolor='black', alpha=0.7)
    axes[1].set_title('My SR (Estimated) Distribution')
    axes[1].set_xlabel('Surface Reflectance Value')
    axes[1].grid(True, linestyle=':', alpha=0.6)
    axes[1].set_xlim(min_val, max_val)

    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, f"B{band}_SR_histograms.png"),dpi=300, bbox_inches="tight")
    plt.close()


    #root mean squared error
    # rmse = np.sqrt(np.mean((actual - predicted) ** 2))
    rmse = np.sqrt(np.mean((official_sr_masked_1d - my_sr_masked_1d) ** 2))
    print(rmse)


    #mean absolute error
    mae = (np.mean(np.abs(official_sr_masked_1d - my_sr_masked_1d)))
    print(mae)

    #0.03516831848475814

    
    # rmse and mae does certain agrre with the difference histrogram- around 0.05 tira nai mean erro cha


    mean_error = (np.mean((official_sr_masked_1d - my_sr_masked_1d)))
    print(mean_error)

    #-0.03334169995930888
   

    metrics_path = os.path.join(output_dir, f"B{band}_metrics.txt")

    with open(metrics_path, "w", encoding="utf-8") as f:
        f.write(f"Band: {band}\n")
        f.write(f"RMSE: {rmse:.10f}\n")
        f.write(f"MAE: {mae:.10f}\n")
        f.write(f"Mean Bias (official - estimated): {mean_error:.10f}\n")
        f.write(f"Max diff: {max_diff:.10f}\n")
        f.write(f"Min diff: {min_diff:.10f}\n")



for band in range(1, 8):
    process_band(band, qa_pixel, qa_radsat)
    print(f'band{band} chart created')




    