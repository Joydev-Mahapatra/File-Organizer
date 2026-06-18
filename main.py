import os
import shutil

# folder path you want to organize
FOLDER_PATH = os.getcwd()  # current working directory

# file type mapping
FILE_TYPES = {
    "Documents": [".pdf", ".docx", ".txt"],
    "Images": [".jpg", ".jpeg", ".png", ".gif"],   
    "Videos": [".mp4", ".avi", ".mkv"],
    "Audio": [".mp3", ".wav", ".aac"]
}
# create folders for each file type if they don't exist
for folder in set(FILE_TYPES.keys()):                   
    folder_path = os.path.join(FOLDER_PATH, folder)
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)

# organize files 
for filename in os.listdir(FOLDER_PATH):
    file_path = os.path.join(FOLDER_PATH, filename)

    #skip folders
    if os.path.isdir(file_path):
        continue

    #get file extension
    file_ext = os.path.splitext(filename)[1].lower()

    #find the corresponding folder for the file type
    for folder, extensions in FILE_TYPES.items():
        if file_ext in extensions:
            # move the file to the corresponding folder
            shutil.move(file_path, os.path.join(FOLDER_PATH, folder, filename))

for file_name in os.listdir(FOLDER_PATH):
    file_path = os.path.join(FOLDER_PATH, file_name)
    if os.path.isdir(file_path):
        try :
                os.rmdir(file_path)
        except OSError:
                print(f"Cannot remove {file_name} because it is not empty.")

print("Files organized successfully✅") 