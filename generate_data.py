import pandas as pd
import random

# Mitti Types:
# 0 = Alluvial
# 1 = Black
# 2 = Red
# 3 = Sandy

crop_profiles = {
    'Rice (Chawal)': {
        'soil': [0, 1],
        'ph': (5.5, 7.5),
        'temp': (22.0, 35.0),
        'rain': (150.0, 300.0)
    },

    'Wheat (Gehu)': {
        'soil': [0, 1],
        'ph': (6.0, 7.5),
        'temp': (15.0, 25.0),
        'rain': (40.0, 100.0)
    },

    'Cotton (Kapas)': {
        'soil': [1, 2],
        'ph': (5.8, 8.0),
        'temp': (25.0, 35.0),
        'rain': (80.0, 120.0)
    },

    'Maize (Makka)': {
        'soil': [0, 2],
        'ph': (5.5, 7.5),
        'temp': (18.0, 27.0),
        'rain': (60.0, 110.0)
    },

    'Sugarcane (Ganna)': {
        'soil': [0, 1],
        'ph': (6.5, 7.5),
        'temp': (25.0, 35.0),
        'rain': (150.0, 250.0)
    },

    'Groundnut (Mungfali)': {
        'soil': [2, 3],
        'ph': (6.0, 7.0),
        'temp': (20.0, 30.0),
        'rain': (50.0, 100.0)
    },

    'Bajra': {
        'soil': [3],
        'ph': (6.5, 8.0),
        'temp': (25.0, 35.0),
        'rain': (30.0, 60.0)
    },

    'Mustard (Sarson)': {
        'soil': [0, 2],
        'ph': (6.0, 7.5),
        'temp': (10.0, 25.0),
        'rain': (40.0, 80.0)
    },

    'Soybean': {
        'soil': [1, 2],
        'ph': (6.0, 7.0),
        'temp': (20.0, 30.0),
        'rain': (60.0, 100.0)
    },

    'Potato (Aloo)': {
        'soil': [0, 2],
        'ph': (5.0, 6.5),
        'temp': (15.0, 22.0),
        'rain': (50.0, 80.0)
    }
}

data = []
samples_per_crop = 500

print("Machine Learning ke liye 5000 rows ka bada dataset ban raha hai...")

for crop, profile in crop_profiles.items():

    for _ in range(samples_per_crop):

        soil = random.choice(profile['soil'])

        ph = round(
            random.uniform(profile['ph'][0], profile['ph'][1]), 2
        )

        temp = round(
            random.uniform(profile['temp'][0], profile['temp'][1]), 1
        )

        rain = round(
            random.uniform(profile['rain'][0], profile['rain'][1]), 1
        )

        data.append([soil, ph, temp, rain, crop])

# DataFrame banana
df = pd.DataFrame(
    data,
    columns=['soil_type', 'ph_level', 'temperature', 'rainfall', 'crop']
)

# Shuffle data
df = df.sample(frac=1).reset_index(drop=True)

# CSV save
df.to_csv('large_crop_data.csv', index=False)

print("✅ 'large_crop_data.csv' successfully generate ho gayi hai!")
print("Total Rows:", len(df))