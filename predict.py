import os
import joblib

# Current folder
BASE_DIR = os.path.dirname(os.path.abspath(__file__))


model = joblib.load(os.path.join(BASE_DIR, "model.pkl"))
vectorizer = joblib.load(os.path.join(BASE_DIR, "vectorizer.pkl"))

def predict_stress(message):
    message_vector = vectorizer.transform([message])

    prediction = model.predict(message_vector)
    probabilities = model.predict_proba(message_vector)

    print("Prediction:", prediction[0])
    print("Probabilities:", probabilities)

    return prediction[0]