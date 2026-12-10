import shutil
import os

source_root = r"D:\Backup\Downloads\Courses\Applied RS\Project-L1-L2-Github\new lut create here date coz date wrong\batch-charts-create"

destination = r"D:\Backup\Downloads\Courses\Applied RS\Project-L1-L2-Github\new lut create here date coz date wrong\batch-charts-create\scatter only"

for band in range(1, 8):

    source_file = os.path.join(
        source_root, f"b{band}", f"B{band}_scatter.png"
    )

    if os.path.isfile(source_file):
        shutil.copy2(source_file, destination)
        print(f"B{band} scatter copied")
    else:
        print(f"B{band} scatter not found!")