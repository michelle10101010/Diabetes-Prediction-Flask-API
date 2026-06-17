import pickle
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score


# Load the diabetes dataset
df = pd.read_csv("diabetes.csv")

# Select the features used by the API
X = df[["BMI", "Age", "Glucose"]]

# Target column
y = df["Outcome"]

# Split the dataset into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Create and train the model
model = KNeighborsClassifier(n_neighbors=3)
model.fit(X_train, y_train)

# Test the model
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)

print("Model accuracy:", accuracy)

# Save the trained model
with open("diabetes.sav", "wb") as file:
    pickle.dump(model, file)

print("Model saved as diabetes.sav")
    

