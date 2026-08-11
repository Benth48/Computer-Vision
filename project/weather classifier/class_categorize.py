import os
import shutil 

input_dir = r".\dataset\weather dataset"
classes = ["cloudy", "rain", "shine", "sunrise"]
for class_name in classes:
    class_dir = os.path.join(input_dir, class_name)
    os.makedirs(class_dir, exist_ok=True)
    for file_name in os.listdir(input_dir):
        if os.path.isfile(os.path.join(input_dir, file_name)) and class_name in file_name:
            shutil.move(os.path.join(input_dir, file_name), os.path.join(class_dir, file_name))