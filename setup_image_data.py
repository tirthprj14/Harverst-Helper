import os
import numpy as np
from PIL import Image

# 3 tarah ki bimariyo ke folders
diseases = ['Healthy', 'Rust', 'Blight']
base_dir = 'dataset'

print("Dummy Image Dataset ban raha hai...")

if not os.path.exists(base_dir):
    os.makedirs(base_dir)

for disease in diseases:

    folder_path = os.path.join(base_dir, disease)

    if not os.path.exists(folder_path):
        os.makedirs(folder_path)

    # Har class ki 50 dummy images banayenge
    for i in range(50):

        # Disease ke hisaab se color
        if disease == 'Healthy':
            color = [0, int(np.random.randint(150, 255)), 0]

        elif disease == 'Rust':
            color = [int(np.random.randint(150, 255)), 100, 50]

        else:  # Blight
            color = [120, 80, int(np.random.randint(50, 150))]

        # 64x64 image create
        img_array = np.full((64, 64, 3), color, dtype=np.uint8)

        # Noise add
        noise = np.random.randint(0, 50, (64, 64, 3), dtype=np.uint8)

        img_array = np.clip(img_array + noise, 0, 255)

        # Image save
        img = Image.fromarray(img_array)

        img.save(os.path.join(folder_path, f"{disease}_{i}.jpg"))

print("✅ 'dataset' folder successfully ban gaya!")
print("Healthy, Rust aur Blight ki dummy images create ho gayi hain.")