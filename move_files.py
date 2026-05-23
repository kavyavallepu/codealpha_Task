import os
import shutil

source_folder = "source_folder"
destination_folder = "destination_folder"

files = os.listdir(source_folder)

for file in files:

    if file.endswith(".jpg"):

        source_path = os.path.join(source_folder, file)
        destination_path = os.path.join(destination_folder, file)

        shutil.move(source_path, destination_path)

        print(file, "moved successfully!")

print("✅ All JPG files moved.")