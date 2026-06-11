import os
import shutil
from datetime import datetime

folder_path = input("Enter folder path: ")

try:
    files = os.listdir(folder_path)

    for file in files:
        file_path = os.path.join(folder_path, file)

        if os.path.isfile(file_path):
            ext = file.split(".")[-1].lower()

            target_folder = os.path.join(folder_path, ext)

            if not os.path.exists(target_folder):
                os.makedirs(target_folder)

            shutil.move(file_path, os.path.join(target_folder, file))

            with open("logs.txt", "a") as log:
                log.write(
                    f"{datetime.now()} - Moved {file} to {ext} folder\n"
                )

    print("Files organized successfully!")

except Exception as e:
    print("Error:", e)