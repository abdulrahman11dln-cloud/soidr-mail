
import zipfile
import os

zip_file = "untitled.zip"
extract_folder = "extracted"

if not os.path.exists(zip_file):
    print("ZIP file nahi mili!")
else:
    os.makedirs(extract_folder, exist_ok=True)

    with zipfile.ZipFile(zip_file, "r") as zip_ref:
        zip_ref.extractall(extract_folder)

    print("ZIP successfully extract ho gayi!")
