import pickle
import os
import pandas as pd 

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "credit_risk.pkl")
 
with open(MODEL_PATH, "rb") as f:
    model = pickle.load(f)

version = "1.0.0"
class_label = model.classes_.tolist()

def predict_output(input_df):
    df = pd.DataFrame([input_df])

    pred = model.predict(df)[0]
    prob = model.predict_proba(df)[0]

    # Convert numeric class → string
    predicted_class = str(pred)

    # Convert keys to string & values to float
    class_probabilities = {
        str(model.classes_[i]): float(prob[i])
        for i in range(len(model.classes_))
    }

    confidence = float(max(prob))

    return {
        "predicted_class": predicted_class,
        "confidence": confidence,
        "class_probabilities": class_probabilities
    }


