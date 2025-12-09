from fastapi import FastAPI
from fastapi.responses import JSONResponse
from schema.predict_response import prediction_response
from schema.user_input import items
from model.predict import model, version, predict_output

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome to the Credit risk FastAPI application!"}

@app.get("/health")
def health_check():
    return {"status": "OK", "model": model is not None, "version": version}

@app.post("/predict", response_model=prediction_response)
def predict_insurance(data: items):

    input_df = {
        "person_age": data.person_age,
        "person_income": data.person_income,
        "person_home_ownership": data.person_home_ownership,
        "loan_intent": data.loan_intent,
        "loan_grade": data.loan_grade,
        "loan_amnt": data.loan_amnt,
        "loan_percent_income": data.loan_percent_income,
        "cb_person_default_on_file": data.cb_person_default_on_file
    }

    try:
        result = predict_output(input_df)

        return {
            "predicted_class": result["predicted_class"],
            "confidence": result["confidence"],
            "class_probabilities": result["class_probabilities"]
        }

    except Exception as e:
        return JSONResponse(status_code=500, content={"error": str(e)})
