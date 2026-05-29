import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import joblib

print("Data load ho raha hai...")
# 1. Data Load Karein
df = pd.read_csv('large_crop_data.csv')

# 2. Input (X) aur Output (Y) alag karein
X = df[['soil_type', 'ph_level', 'temperature', 'rainfall']] # Inputs
y = df['crop'] # Output jo hume predict karna hai

# 3. Data ko Train aur Test mein baantein
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

print("Model Training shuru ho rahi hai...")
# 4. Random Forest Model Banayein aur Train Karein
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# 5. Model ko Check Karein (Accuracy)
accuracy = model.score(X_test, y_test)
print(f"Model Training Pura Hua! Accuracy: {accuracy * 100}%")

# 6. Model ko Save Karein taaki baar-baar train na karna pade
joblib.dump(model, 'crop_model.pkl')
print("Model 'crop_model.pkl' ke naam se save ho gaya hai. 🔥")