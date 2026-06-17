import pickle
import numpy as np

from flask import Flask, request, jsonify, render_template


app = Flask(__name__)

# --- the filename of the saved model ---
filename = "diabetes.sav"

# --- load the saved model ---
loaded_model = pickle.load(open(filename, "rb"))


def make_prediction(bmi, age, glucose):
    """
    Make diabetes prediction using the trained model.

    Important:
    The feature order must match Train_Diabetes_Model.py:
    BMI, Age, Glucose
    """

    features_list = [bmi, age, glucose]

    # --- get the prediction class ---
    prediction = loaded_model.predict([features_list])

    # --- get the prediction probabilities ---
    confidence = loaded_model.predict_proba([features_list])

    result = {
        "prediction": int(prediction[0]),
        "confidence": str(round(np.amax(confidence[0]) * 100, 2))
    }

    return result


@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    confidence = None

    if request.method == "POST":
        bmi = float(request.form["BMI"])
        age = float(request.form["Age"])
        glucose = float(request.form["Glucose"])

        prediction_result = make_prediction(bmi, age, glucose)

        if prediction_result["prediction"] == 1:
            result = "Diabetic"
        else:
            result = "Not Diabetic"

        confidence = prediction_result["confidence"]

    return render_template(
        "index.html",
        result=result,
        confidence=confidence
    )


@app.route("/diabetes/v1/predict", methods=["POST"])
def predict():
    # --- get the features to predict ---
    features = request.json

    bmi = float(features["BMI"])
    age = float(features["Age"])
    glucose = float(features["Glucose"])

    prediction_result = make_prediction(bmi, age, glucose)

    return jsonify(prediction_result)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
    