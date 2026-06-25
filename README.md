# Diabetes Prediction Flask API

A simple machine learning prediction project that uses a Flask REST API to predict whether a person may be diabetic based on selected input features.

This project uses a trained scikit-learn machine learning model and exposes the prediction through a local Flask API endpoint.

The model currently uses the following input features:

* BMI
* Age
* Glucose

## Disclaimer

This project is for learning and educational purposes only.

It is not medical advice, diagnosis, treatment, or professional healthcare guidance.

The prediction result should not be relied on for any medical decision.

Users should consult a qualified healthcare professional for proper medical advice, diagnosis, and treatment.

Please do not enter real patient information, confidential information, or sensitive personal data into this project.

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

## Important Files

`REST_API.py` starts the Flask REST API.

`Predict_Diabetes.py` is a simple client script for sending prediction requests to the API.

`Train_Diabetes_Model.py` trains the machine learning model.

`diabetes.csv` is the dataset used for training.

`diabetes.sav` is the saved trained model file used by the API.

`requirements.txt` contains the Python packages needed to run the project.

## Download the Project

You can download this project from GitHub by clicking:

```text
Code > Download ZIP
```

Then unzip the folder and open it in Terminal, Command Prompt, PowerShell, VS Code Terminal, or Anaconda Prompt.

Alternatively, if you use Git, you may clone the repository:

```bash
git clone <your-repository-url>
cd Diabetes_prediction_flask_api
```

## Requirements

* Python 3.12 recommended
* Required Python packages listed in `requirements.txt`
* `diabetes.csv` included in the project folder
* `diabetes.sav` included in the project folder, or recreated by running `Train_Diabetes_Model.py`

## Apple / macOS Setup

Open Terminal and go into the project folder.

Example:

```bash
cd /path/to/Diabetes_prediction_flask_api
```

### Option A: Using normal Python virtual environment on macOS

Create a virtual environment:

```bash
python3 -m venv diabetes-env
```

Activate the virtual environment:

```bash
source diabetes-env/bin/activate
```

Install the required packages:

```bash
python3 -m pip install -r requirements.txt
```

If you want to recreate the saved model file, run:

```bash
python3 Train_Diabetes_Model.py
```

Start the Flask API:

```bash
python3 REST_API.py
```

If successful, the API should run locally at:

```text
http://127.0.0.1:5001
```

### Option B: Using Anaconda on macOS

Create a conda environment:

```bash
conda create -n diabetes-api python=3.12
```

Activate the conda environment:

```bash
conda activate diabetes-api
```

Install the required packages:

```bash
pip install -r requirements.txt
```

If you want to recreate the saved model file, run:

```bash
python Train_Diabetes_Model.py
```

Start the Flask API:

```bash
python REST_API.py
```

If successful, the API should run locally at:

```text
http://127.0.0.1:5001
```

## Windows Setup

Windows users may use Command Prompt, PowerShell, VS Code Terminal, or Anaconda Prompt.

If you are new to Python, Anaconda Prompt may be easier because it helps manage Python environments more clearly.

Open your chosen terminal and go into the project folder.

Example:

```bash
cd "C:\path\to\Diabetes_prediction_flask_api"
```

Quotation marks are recommended if the folder path contains spaces.

### Option A: Using normal Python virtual environment on Windows

Create a virtual environment:

```bash
python -m venv diabetes-env
```

Activate the virtual environment:

```bash
diabetes-env\Scripts\activate
```

If the above command does not work in Command Prompt, try:

```bash
diabetes-env\Scripts\activate.bat
```

Install the required packages:

```bash
pip install -r requirements.txt
```

If you want to recreate the saved model file, run:

```bash
python Train_Diabetes_Model.py
```

Start the Flask API:

```bash
python REST_API.py
```

If successful, the API should run locally at:

```text
http://127.0.0.1:5001
```

### Option B: Using Anaconda on Windows

Open Anaconda Prompt and go into the project folder.

Example:

```bash
cd "C:\path\to\Diabetes_prediction_flask_api"
```

Create a conda environment:

```bash
conda create -n diabetes-api python=3.12
```

Activate the conda environment:

```bash
conda activate diabetes-api
```

Install the required packages:

```bash
pip install -r requirements.txt
```

If you want to recreate the saved model file, run:

```bash
python Train_Diabetes_Model.py
```

Start the Flask API:

```bash
python REST_API.py
```

If successful, the API should run locally at:

```text
http://127.0.0.1:5001
```

## Train or Recreate the Model

The saved model file is:

```text
diabetes.sav
```

If `diabetes.sav` is missing, or if you want to recreate the model, run:

```bash
python Train_Diabetes_Model.py
```

On macOS, you may need to use:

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

On macOS, you may need to use:

```bash
python3 REST_API.py
```

If successful, the API should run locally at:

```text
http://127.0.0.1:5001
```

Keep this terminal window open while testing the API.

## API Endpoint

The prediction endpoint is:

```text
POST /diabetes/v1/predict
```

Full local URL:

```text
http://127.0.0.1:5001/diabetes/v1/predict
```

The API expects JSON input with these fields:

```json
{
  "BMI": 30,
  "Age": 29,
  "Glucose": 100
}
```

## Test the API Using curl

Before testing with `curl`, make sure `REST_API.py` is already running.

Open a second Terminal, Command Prompt, PowerShell, or Anaconda Prompt window.

### macOS / Linux curl example

```bash
curl -H "Content-Type: application/json" \
-X POST http://127.0.0.1:5001/diabetes/v1/predict \
-d '{"BMI":30, "Age":29, "Glucose":100}'
```

### Windows Command Prompt curl example

```bash
curl -H "Content-Type: application/json" -X POST http://127.0.0.1:5001/diabetes/v1/predict -d "{\"BMI\":30, \"Age\":29, \"Glucose\":100}"
```

### Windows PowerShell curl example

In PowerShell, `curl` may behave differently because it can be an alias for `Invoke-WebRequest`.

You can try:

```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:5001/diabetes/v1/predict" -Method POST -ContentType "application/json" -Body '{"BMI":30, "Age":29, "Glucose":100}'
```

Example response:

```json
{
  "confidence": "66.67",
  "prediction": 1
}
```

## Understanding the Result

The prediction result uses:

```text
0 = Not Diabetic
1 = Diabetic
```

Example:

```json
{
  "confidence": "66.67",
  "prediction": 1
}
```

This means the model predicted diabetic with a confidence score of 66.67%.

This result is only for machine learning practice and should not be used for medical decision-making.

## Run the Client Script

You can also test the API using the client script:

```bash
python Predict_Diabetes.py
```

On macOS, you may need to use:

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

## Running the Project Again Later

The environment only needs to be created once.

After the first setup, you do not need to create the environment again.

### If using Anaconda

Open Terminal or Anaconda Prompt, go into the project folder, then run:

```bash
conda activate diabetes-api
python REST_API.py
```

If your macOS setup uses `python3`, run:

```bash
conda activate diabetes-api
python3 REST_API.py
```

### If using normal Python virtual environment on macOS

Open Terminal, go into the project folder, then run:

```bash
source diabetes-env/bin/activate
python3 REST_API.py
```

### If using normal Python virtual environment on Windows

Open Command Prompt, PowerShell, or VS Code Terminal, go into the project folder, then run:

```bash
diabetes-env\Scripts\activate
python REST_API.py
```

Then test the API at:

```text
http://127.0.0.1:5001/diabetes/v1/predict
```

## Quick Test Checklist

Before testing the API, check the following:

1. The project folder has been downloaded or cloned.
2. The Python environment has been created and activated.
3. Python packages have been installed using `pip install -r requirements.txt`.
4. `diabetes.csv` is inside the project folder.
5. `diabetes.sav` is inside the project folder, or has been recreated using `Train_Diabetes_Model.py`.
6. `python REST_API.py` starts the Flask API successfully.
7. The API runs at `http://127.0.0.1:5001`.
8. A `curl`, PowerShell, or client script request returns a JSON response.
9. The prediction result is understood as a learning output only, not medical advice.

## Troubleshooting

### 1. `pip install -r requirements.txt` does not work

Make sure your Python environment is activated first.

For Anaconda users:

```bash
conda activate diabetes-api
```

For macOS virtual environment users:

```bash
source diabetes-env/bin/activate
```

For Windows virtual environment users:

```bash
diabetes-env\Scripts\activate
```

Then try again:

```bash
pip install -r requirements.txt
```

### 2. `diabetes.sav` not found

The API needs the saved model file:

```text
diabetes.sav
```

If it is missing, recreate it by running:

```bash
python Train_Diabetes_Model.py
```

On macOS, you may need to use:

```bash
python3 Train_Diabetes_Model.py
```

### 3. `diabetes.csv` not found

The training script needs:

```text
diabetes.csv
```

Make sure `diabetes.csv` is inside the project folder.

### 4. API does not start

Check that the environment is activated and the packages are installed.

Then run:

```bash
python REST_API.py
```

On macOS, try:

```bash
python3 REST_API.py
```

### 5. Port 5001 is already in use

Another app may already be using port `5001`.

Close the other app, or change the port number inside `REST_API.py`.

For example:

```python
app.run(host="0.0.0.0", port=5002)
```

Then test using:

```text
http://127.0.0.1:5002/diabetes/v1/predict
```

### 6. `curl` does not work on Windows

Try the Windows Command Prompt version:

```bash
curl -H "Content-Type: application/json" -X POST http://127.0.0.1:5001/diabetes/v1/predict -d "{\"BMI\":30, \"Age\":29, \"Glucose\":100}"
```

Or use PowerShell:

```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:5001/diabetes/v1/predict" -Method POST -ContentType "application/json" -Body '{"BMI":30, "Age":29, "Glucose":100}'
```

### 7. Client script cannot connect to the API

Make sure `REST_API.py` is already running before running:

```bash
python Predict_Diabetes.py
```

The API must remain running in a separate terminal window.

### 8. `python` command does not work

On macOS, try:

```bash
python3 --version
```

Then use `python3` instead of `python`.

On Windows, make sure Python has been installed and added to PATH, or use Anaconda Prompt.

### 9. `conda` command does not work

If `conda` is not recognised, Anaconda or Miniconda may not be installed or may not be added to PATH.

You may use the normal Python virtual environment method instead, or open Anaconda Prompt if Anaconda is installed.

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

* Add or improve a simple Flask web interface
* Add Curious Bear mascot to the user interface
* Improve form design using HTML and CSS
* Add input validation
* Add clearer prediction explanation for users
* Test deployment on a cloud platform
* Improve the machine learning model with more features and model comparison
* Add automated tests for the API endpoint
* Add example screenshots of the API or web interface

## Credits

The original Python machine learning example code was adapted from the book *Python Machine Learning* written by my teacher, Mr. Wei-Meng Lee.

This project was further modified and extended for my own learning, including retraining the model, creating a Flask REST API, testing the API locally, and preparing the project for GitHub sharing.

## Author

Created by Michelle / Curious Bear.

## Special Thanks

* My human teacher, Mr. Go Figure Out, for his encouragement.
* My AI teacher, ChatGPT, for guidance.
