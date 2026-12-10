import shutil
import os

source_root = r"D:\Backup\Downloads\Courses\Applied RS\Landsat-9-L1-to-L2\images\batch-charts-create-delete this alter"

destination = r"D:\Backup\Downloads\Courses\Applied RS\Landsat-9-L1-to-L2\images\batch-charts-create-delete this alter\histogram only"

for band in range(1, 8):

    source_file = os.path.join(
        source_root, f"b{band}", f"B{band}_difference_histogram.png"
    )

    if os.path.isfile(source_file):
        shutil.copy2(source_file, destination)
        print(f"B{band} histogram copied")
    else:
        print(f"B{band} histogram not found!")