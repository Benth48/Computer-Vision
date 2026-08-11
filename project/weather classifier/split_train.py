import os 
import splitfolders

input_path = r".\dataset\weather dataset"
output_path = r".\dataset\weather dataset split"

splitfolders.ratio(
    input_path, output=output_path, seed=42, ratio=(0.70, 0.15, 0.15)
)