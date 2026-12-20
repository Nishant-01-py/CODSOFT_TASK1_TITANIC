
import joblib
import pandas as pd

# Load the trained model
model = joblib.load("models/titanic_model.pkl")

# Get passenger details
print("TITANIC SURVIVAL PREDICTION")
print("---------------------------")

pclass = int(input("Passenger class (1, 2, or 3): "))
sex = input("Gender (male/female): ").lower()
age = float(input("Age: "))
sibsp = int(input("Number of siblings/spouses aboard: "))
parch = int(input("Number of parents/children aboard: "))
fare = float(input("Ticket fare: "))
embarked = input("Embarked (C, Q, or S): ").upper()

# Prepare input data
passenger = pd.DataFrame([{
    "Pclass": pclass,
    "Age": age,
    "SibSp": sibsp,
    "Parch": parch,
    "Fare": fare,
    "Sex_male": 1 if sex == "male" else 0,
    "Embarked_Q": 1 if embarked == "Q" else 0,
    "Embarked_S": 1 if embarked == "S" else 0
}])

# Ensure correct feature order
passenger = passenger[model.feature_names_in_]

# Predict survival
prediction = model.predict(passenger)[0]

print("\nPrediction Result:")
if prediction == 1:
    print("The passenger is predicted to SURVIVE.")
else:
    print("The passenger is predicted NOT TO SURVIVE.")

