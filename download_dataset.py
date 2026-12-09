import kagglehub
import os


output_dir = 'DATA/'


# Download latest version if the dataset is not yet downloaded
if os.listdir(output_dir):
    print("Dataset already downloaded. Skipping download.")
else:
    path = kagglehub.dataset_download("olistbr/brazilian-ecommerce", output_dir=output_dir)
    print("Path to dataset files:", output_dir)
