# Diabetes Prediction Flask API

A simple machine learning prediction app that uses a Flask REST API to predict whether a person may be diabetic based on selected input features.

This project uses a trained scikit-learn machine learning model and exposes the prediction through a local Flask API endpoint.

The model currently uses the following input features:

* BMI
* Age
* Glucose

## Disclaimer

This project is for learning and educational purposes only.

It is not medical advice, diagnosis, treatment, or professional healthcare guidance. The prediction result should not be relied on for any medical decision. Users should consult a qualified healthcare professional for proper medical advice and diagnosis.

## Features

* Diabetes prediction using a trained machine learning model
* Flask-based REST API
* Local API testing using `curl`
* Model training script included
* Saved machine learning model using `pickle`
* Simple client script for sending prediction requests
* Reproducible model training using `diabetes.csv`
* Curious Bear mascot web interface planned for a friendly learning experience

## Project Structure

```text
Diabetes_prediction_flask_api/
├── REST_API.py
├── Predict_Diabetes.py
├── Train_Diabetes_Model.py
├── diabetes.csv
├── diabetes.sav
├── requirements.txt
├── README.md
└── .gitignore
```

If a web interface is added later, the project may also include:

```text
Diabetes_prediction_flask_api/
├── templates/
│   └── index.html
└── static/
    ├── style.css
    └── curious_bear.png
```

## Requirements

* Python 3.x
* Required Python packages listed in `requirements.txt`

## Install Python Dependencies

In the project folder, run:

```bash
pip install -r requirements.txt
```

If you are using Python 3 on macOS, you may also use:

```bash
python3 -m pip install -r requirements.txt
```

## Train the Model

Before running the API, you can recreate the model file by running:

```bash
python Train_Diabetes_Model.py
```

or:

```bash
python3 Train_Diabetes_Model.py
```

This will train the model using `diabetes.csv` and save the trained model as:

```text
diabetes.sav
```

## Run the Flask API

Start the Flask REST API by running:

```bash
python REST_API.py
```

or:

```bash
python3 REST_API.py
```

If successful, the API should run locally at:

```text
http://127.0.0.1:5001
```

## API Endpoint

The prediction endpoint is:

```text
POST /diabetes/v1/predict
```

Full local URL:

```text
http://127.0.0.1:5001/diabetes/v1/predict
```

## Test the API Using curl

Open another Terminal window or tab and run:

```bash
curl -H "Content-type: application/json" -X POST http://127.0.0.1:5001/diabetes/v1/predict -d '{"BMI":30, "Age":29, "Glucose":100}'
```

Example response:

```json
{"confidence":"66.67","prediction":1}
```

## Understanding the Result

The prediction result uses:

```text
0 = Not Diabetic
1 = Diabetic
```

Example:

```json
{"confidence":"66.67","prediction":1}
```

This means the model predicted diabetic with a confidence score of 66.67%.

## Run the Client Script

You can also test the API using the client script:

```bash
python Predict_Diabetes.py
```

or:

```bash
python3 Predict_Diabetes.py
```

The script will ask for:

```text
BMI
Age
Glucose
```

It will then send the data to the Flask API and print the prediction result.

Please make sure `REST_API.py` is already running before using `Predict_Diabetes.py`.

## Notes

* This project is a learning project for deploying a machine learning model using Flask.
* The model is trained using selected features only: BMI, Age, and Glucose.
* The saved model file is `diabetes.sav`.
* The model can be recreated by running `Train_Diabetes_Model.py`.
* The API has been tested locally using `curl`.
* Deployment has not been tested yet.
* A Curious Bear web interface has been added and tested locally.
* This project should not be used for real medical decision-making.

## Future Improvements

* Add a simple Flask web interface
* Add Curious Bear mascot to the user interface
* Improve form design using HTML and CSS
* Add input validation
* Add clearer prediction explanation for users
* Test deployment on a cloud platform
* Improve the machine learning model with more features and model comparison

## Credits

The original Python machine learning example code was adapted from the book *Python Machine Learning* written by my teacher, Mr. Wei-Meng Lee.

This project was further modified and extended for my own learning, including retraining the model, creating a Flask REST API, testing the API locally, and preparing the project for GitHub sharing.

## Author

Created by Michelle / Curious Bear

## Special Thanks

My human teacher, Mr. Go Figure Out, for his encouragement.

My AI teacher, ChatGPT, for guidance.
