import os
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

# Get project root
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Dataset path
dataset_path = os.path.join(BASE_DIR, "..", "dataset", "stress_dataset.csv")

# Load dataset
df = pd.read_csv(dataset_path)

# Input (Employee Message)
X = df["Message"]

# Output (Stress Level)
y = df["Stress_Level"]

# Convert text into numerical vectors
vectorizer = TfidfVectorizer()

X_vector = vectorizer.fit_transform(X)

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X_vector,
    y,
    test_size=0.2,
    random_state=42
)

# Train model
model = LogisticRegression(max_iter=1000)
model.fit(X_train, y_train)

# Save model inside model folder
joblib.dump(model, os.path.join(BASE_DIR, "model.pkl"))

# Save vectorizer inside model folder
joblib.dump(vectorizer, os.path.join(BASE_DIR, "vectorizer.pkl"))

print("Model trained successfully!")
print("model.pkl created")
print("vectorizer.pkl created")
from sklearn.metrics import accuracy_score

y_pred = model.predict(X_test)

print("Accuracy:", accuracy_score(y_test, y_pred))

print("Classes:", model.classes_)
print(df["Stress_Level"].value_counts())