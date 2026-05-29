import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv2D, MaxPooling2D, Flatten, Dense, Dropout
from tensorflow.keras.preprocessing.image import ImageDataGenerator
import os

print("TensorFlow load ho raha hai... (Thoda time lag sakta hai)")

# 1. Dataset ki location aur settings
BASE_DIR = 'dataset'
IMG_SIZE = (64, 64)
BATCH_SIZE = 16

# 2. Photos ko AI ko samjhane ke liye ImageGenerator (Data Augmentation)
datagen = ImageDataGenerator(rescale=1./255, validation_split=0.2)

train_data = datagen.flow_from_directory(
    BASE_DIR,
    target_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    class_mode='categorical',
    subset='training'
)

val_data = datagen.flow_from_directory(
    BASE_DIR,
    target_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    class_mode='categorical',
    subset='validation'
)

# 3. CNN Architecture (Neural Network Banana)
model = Sequential([
    # Pehli Aankh (Conv Layer)
    Conv2D(32, (3, 3), activation='relu', input_shape=(64, 64, 3)),
    MaxPooling2D(2, 2),
    
    # Dusri Aankh
    Conv2D(64, (3, 3), activation='relu'),
    MaxPooling2D(2, 2),
    
    # Flatten karke dimaag (Dense layers) mein bhejna
    Flatten(),
    Dense(128, activation='relu'),
    Dropout(0.5), # Overfitting rokne ke liye
    Dense(3, activation='softmax') # 3 classes: Healthy, Rust, Blight
])

model.compile(optimizer='adam', loss='categorical_crossentropy', metrics=['accuracy'])

print("🚀 Model Training shuru ho rahi hai...")
# 4. Model ko photos dikha kar padhana (Training)
model.fit(train_data, validation_data=val_data, epochs=10)

# 5. Dimaag ko save karna
model.save('disease_model.h5')

# Categories (Classes) ko save karna taaki API ko pata rahe kaunsa output kya hai
import json
class_names = {v: k for k, v in train_data.class_indices.items()}
with open('disease_classes.json', 'w') as f:
    json.dump(class_names, f)

print("\n✅ Model 'disease_model.h5' aur classes save ho gayi hain!")